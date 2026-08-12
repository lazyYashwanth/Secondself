import datetime
import json
import os
import subprocess
import sys
import tempfile
import uuid

import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv

from ask import ask as ask_brain
from build_graph import build_graph
from capture import capture_url, ensure_directories

load_dotenv()

RAW_DIR = os.getenv("RAW_DIR", "raw")
WIKI_DIR = os.getenv("WIKI_DIR", "wiki")
GRAPH_FILE = os.getenv("GRAPH_FILE", "graph.json")
LINK_THRESHOLD = float(os.getenv("LINK_THRESHOLD", "0.45"))
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")
TOP_K = int(os.getenv("TOP_K", "3"))


def save_capture(source_type, source_origin, title, raw_content):
    ensure_directories()
    capture_id = str(uuid.uuid4())
    timestamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    payload = {
        "id": capture_id,
        "timestamp": timestamp,
        "source_type": source_type,
        "source_origin": source_origin,
        "title": title,
        "raw_content": raw_content,
    }
    output_path = os.path.join(RAW_DIR, f"{capture_id}.json")
    with open(output_path, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)
    return capture_id, output_path


def run_pipeline_step(script_name):
    result = subprocess.run(
        [sys.executable, script_name],
        capture_output=True,
        text=True,
        cwd=os.path.dirname(os.path.abspath(__file__)) or ".",
    )
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "Unknown error"
        raise RuntimeError(f"{script_name} failed: {detail}")
    return result.stdout.strip()


def refresh_graph():
    graph = build_graph()
    with open(GRAPH_FILE, "w", encoding="utf-8") as handle:
        json.dump(graph, handle, ensure_ascii=False, indent=2)
    return graph


def render_graph_component(graph):
    graph_json = json.dumps(graph)
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
      <script src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
      <style>
        html, body, #network {{
          margin: 0;
          padding: 0;
          width: 100%;
          height: 100%;
          background: #0f1419;
        }}
      </style>
    </head>
    <body>
      <div id="network"></div>
      <script>
        const CATEGORY_COLORS = {{
          Projects:  {{ background: "#3b82f6", border: "#2563eb", highlight: {{ background: "#60a5fa", border: "#3b82f6" }} }},
          Areas:     {{ background: "#22c55e", border: "#16a34a", highlight: {{ background: "#4ade80", border: "#22c55e" }} }},
          Resources: {{ background: "#f59e0b", border: "#d97706", highlight: {{ background: "#fbbf24", border: "#f59e0b" }} }},
          Archives:  {{ background: "#94a3b8", border: "#64748b", highlight: {{ background: "#cbd5e1", border: "#94a3b8" }} }},
        }};

        const graph = {graph_json};
        const nodes = new vis.DataSet(
          graph.nodes.map((node) => {{
            const colors = CATEGORY_COLORS[node.category] || CATEGORY_COLORS.Resources;
            const tags = Array.isArray(node.tags) && node.tags.length ? node.tags.join(", ") : "none";
            const summary = node.summary || "No summary available.";
            return {{
              id: node.id,
              label: node.label,
              title: `<b>${{node.label}}</b><br><br>${{summary}}<br><br><b>Tags:</b> ${{tags}}`,
              color: colors,
              font: {{ color: "#f8fafc", size: 14 }},
            }};
          }})
        );

        const edges = new vis.DataSet(
          graph.edges.map((edge, index) => ({{
            id: index,
            from: edge.from,
            to: edge.to,
            color: {{ color: "#475569", highlight: "#94a3b8" }},
            width: 1.5,
            smooth: {{ type: "continuous" }},
          }}))
        );

        const network = new vis.Network(
          document.getElementById("network"),
          {{ nodes, edges }},
          {{
            physics: {{
              stabilization: {{ iterations: 120 }},
              barnesHut: {{
                gravitationalConstant: -8000,
                springLength: 140,
                springConstant: 0.04,
              }},
            }},
            interaction: {{
              hover: true,
              tooltipDelay: 120,
              navigationButtons: true,
            }},
            nodes: {{
              shape: "dot",
              size: 18,
              borderWidth: 2,
            }},
          }}
        );

        network.once("stabilizationIterationsDone", () => {{
          network.setOptions({{ physics: {{ enabled: false }} }});
        }});
      </script>
    </body>
    </html>
    """
    components.html(html, height=620, scrolling=False)


def page_capture():
    st.subheader("Capture")
    st.caption("Add a note, URL, or file to your second brain.")

    tab_note, tab_url, tab_file = st.tabs(["Note", "URL", "File"])

    with tab_note:
        note_text = st.text_area("Note content", height=160, placeholder="Write anything you want to remember...")
        if st.button("Save note", key="save_note"):
            if not note_text.strip():
                st.warning("Enter some note content first.")
            else:
                try:
                    capture_id, path = save_capture("text", "streamlit", None, note_text.strip())
                    st.success(f"Captured to `{path}`")
                    if st.session_state.get("auto_process", True):
                        with st.spinner("Classifying and linking..."):
                            run_pipeline_step("classify.py")
                            run_pipeline_step("link.py")
                            st.session_state.graph = refresh_graph()
                        st.success("Pipeline complete. Wiki and graph updated.")
                except Exception as exc:
                    st.error(str(exc))

    with tab_url:
        url = st.text_input("URL", placeholder="https://example.com/article")
        if st.button("Capture URL", key="capture_url"):
            if not url.strip():
                st.warning("Enter a URL first.")
            else:
                try:
                    title, content = capture_url(url.strip())
                    capture_id, path = save_capture("url", url.strip(), title, content)
                    st.success(f"Captured `{title}` to `{path}`")
                    if st.session_state.get("auto_process", True):
                        with st.spinner("Classifying and linking..."):
                            run_pipeline_step("classify.py")
                            run_pipeline_step("link.py")
                            st.session_state.graph = refresh_graph()
                        st.success("Pipeline complete. Wiki and graph updated.")
                except SystemExit:
                    st.error("Could not fetch that URL.")
                except Exception as exc:
                    st.error(str(exc))

    with tab_file:
        uploaded = st.file_uploader("Upload a PDF or text file", type=["pdf", "txt", "md"])
        if st.button("Capture file", key="capture_file"):
            if uploaded is None:
                st.warning("Choose a file first.")
            else:
                try:
                    suffix = os.path.splitext(uploaded.name)[1].lower()
                    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                        tmp.write(uploaded.getbuffer())
                        temp_path = tmp.name

                    if suffix == ".pdf":
                        from pypdf import PdfReader

                        reader = PdfReader(temp_path)
                        content = "\n".join(
                            page.extract_text()
                            for page in reader.pages
                            if page.extract_text()
                        )
                    else:
                        content = uploaded.getvalue().decode("utf-8", errors="ignore")

                    capture_id, path = save_capture("file", uploaded.name, uploaded.name, content)
                    os.unlink(temp_path)
                    st.success(f"Captured `{uploaded.name}` to `{path}`")
                    if st.session_state.get("auto_process", True):
                        with st.spinner("Classifying and linking..."):
                            run_pipeline_step("classify.py")
                            run_pipeline_step("link.py")
                            st.session_state.graph = refresh_graph()
                        st.success("Pipeline complete. Wiki and graph updated.")
                except Exception as exc:
                    st.error(str(exc))


def page_oracle():
    st.subheader("Oracle")
    st.caption("Ask questions in plain English. Answers are synthesized from your wiki notes.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("sources"):
                st.caption("Sources: " + ", ".join(f"`{src}`" for src in message["sources"]))

    prompt = st.chat_input("What would you like to know?")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Searching your notes..."):
                try:
                    result = ask_brain(prompt, top_k=TOP_K)
                    st.markdown(result["answer"])
                    if result["sources"]:
                        st.caption("Sources: " + ", ".join(f"`{src}`" for src in result["sources"]))
                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": result["answer"],
                            "sources": result["sources"],
                        }
                    )
                except RuntimeError as exc:
                    st.error(str(exc))


def page_graph():
    st.subheader("Knowledge Graph")
    st.caption("Interactive map of your notes and their links.")

    col1, col2 = st.columns([1, 3])
    with col1:
        if st.button("Refresh graph"):
            st.session_state.graph = refresh_graph()
            st.success("Graph refreshed.")

    graph = st.session_state.get("graph")
    if not graph or not graph.get("nodes"):
        st.info("No graph data yet. Capture and classify notes first, or click Refresh graph.")
        return

    st.markdown(
        "**Legend:** "
        "<span style='color:#3b82f6'>Projects</span> · "
        "<span style='color:#22c55e'>Areas</span> · "
        "<span style='color:#f59e0b'>Resources</span> · "
        "<span style='color:#94a3b8'>Archives</span>",
        unsafe_allow_html=True,
    )
    render_graph_component(graph)


def main():
    st.set_page_config(page_title="SecondSelf", page_icon="🧠", layout="wide")
    st.title("SecondSelf")
    st.caption("Your personal AI second brain — capture, organize, link, and ask.")

    with st.sidebar:
        st.header("Settings")
        st.session_state.auto_process = st.toggle(
            "Auto-classify after capture",
            value=st.session_state.get("auto_process", True),
        )
        st.divider()
        st.markdown(f"**Wiki:** `{WIKI_DIR}/`")
        st.markdown(f"**Model:** `{OLLAMA_MODEL}`")
        st.markdown(f"**Top K:** `{TOP_K}`")
        st.markdown(f"**Link threshold:** `{LINK_THRESHOLD}`")

        if st.button("Rebuild graph"):
            st.session_state.graph = refresh_graph()
            st.success("Graph rebuilt.")

    if "graph" not in st.session_state:
        if os.path.exists(GRAPH_FILE):
            with open(GRAPH_FILE, "r", encoding="utf-8") as handle:
                st.session_state.graph = json.load(handle)
        else:
            st.session_state.graph = refresh_graph()

    tab_capture, tab_oracle, tab_graph = st.tabs(["Capture", "Oracle", "Graph"])
    with tab_capture:
        page_capture()
    with tab_oracle:
        page_oracle()
    with tab_graph:
        page_graph()


if __name__ == "__main__":
    main()
