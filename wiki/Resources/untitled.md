---
id: 2d15e5cd-99fd-4114-b5a6-64ff87ac36b2
captured_at: '2026-08-12T13:36:48Z'
processed_at: '2026-08-12T13:38:29Z'
category: Resources
tags: []
summary: No summary available.
original_source: Coding Interview Patterns Nail Your Next Coding Interview (Alex Xu,
  Shaun Gunawardane) (z-library.sk, 1lib.sk, z-lib.sk).pdf
---

# Coding Interview Patterns Nail Your Next Coding Interview (Alex Xu, Shaun Gunawardane) (z-library.sk, 1lib.sk, z-lib.sk).pdf

coDI G 
1NTERVI 
~5-\1J1f§~ ~ 
Nail Your Next Coding 1ntervieW 
Dl•ml{Ill Ol{Dl•[I)l·ITll 
DI 01•[]1 
Coding Interview Patterns 
Alex Xu I Shaun Gunawardane 
fi, ByteByteGo 
Codirng Interview Patterns 
Copyright ©2024 ByteByteGo. All rights reserved. Published by ByteByteGo Inc. 
All rights reserved. This book or any portion thereof may not be reproduced or used in any man~er 
whatsoever without the express written permission of the publisher except for the use of brief 
quotations in a book review. 
Technical Editor: Daryl Lannon, Dennis Sell, Raymond Guo, Cristian Dugacicu 
Copy Editor: Dominic Gover 
Graphic Design: Guanxu Chen, Mengqiao Zhao 
Join the community 
We created a members-only Discord group. It is designed for community discussions on the fol­
lowing topics: 
• Finding mock interview buddies. 
• General chat with community members. 
Come join us and introduce yourself to the community today! Use the link below or scan the 
barcode: 
I bit.ly/coding-patterns-discord 
Other Books By ByteByteGo 
The following books are available in paperback on Amazon: 
SYSTEM 
DESIGN 
INTERVIEW 
~ BytoBytoGo Alex Xu 
MACHINE 
LEARNING 
SYSTEM DESIGN 
INTERVIEW 
,O.N INS:O(R'; Gu:r,r 
~ Dylt0ylt0o 
7 
13 
To Julia. 
Alex Xu 
To my mother, Ravi, and Destiny. 
Shaun Gunawardane 
Acknowledgment 
For HackerRank: 
A special thanks to HackerRank: Some of the problems in this book are from HackerRank, included 
with the approval of CEO Vivek Ravisankar. 
You can check out HackerRank here: https://www.hackerrank.com 
For the reviewers: 
This book has been written with significant input and reviews from over 100 engineers and man­
agers. Thank you all, so much: Chandrasekhar A, Aadesh Aachaliya, Samin Ahsan, Mayank Ahuja, 
Rupen Anjaria, Hassan Sadeed Ali, Bhagawan Das Armani, Sauman Arshad, ,Guruprasad Bagade, 
Anton Balaniuc, Gaurav Bhardwaj, Pranav Bhasker, Andrii Bui, David Cattarin, Vinay Chandra­
giri, Farid Chowdhury, Chuluunsuren Damdinsuren, Ridip De, Cristian Dugacicu, Anil Kivilcim Eray, 
Sathish Reddy Gathpa, Alexander Golubkov, Yan Gou, Sunil Gudivada, Gabriel Guerra, Raymond 
Guo, Niwesh Gupta, Abhaar Gupta, Saurabh Gupta, Girish H Kiran, Siarhei Helis , Sally lskho­
dzhanova, Vrishab Jain, Parveen Jain, Ankur Jain, Mainak Jana, Zyaad Jaunnoo, Satyam Jha, Tau Jin, 
Ravindra Kadiyala, Gregoire Karydes, Nilesh Khonde, Vikram Krishnamurthy, Yeun-Yuan (Jessie) 
Kuo, Boris Lawa, Yifan Li, Yiwei Li. Xue Cong Li, Terry Lim, Sadri LM, Daryl Lannon, Nikola Lu­
kic, Naidu M, Raj Kumar Mahto, Sidharth Malhotra, Ayush Malviya, Aastha Mehta, Maximiliano 
Micciullo, Jitendra Mohanty, Massimo Monticelli, Mahidhar Mullapudi, Priyanka Nagpal, Tyron 
Naidoo, Prathamesh Naik, Aditya Narayan, Mu Niu, Vivek Natani, Rajesh Pandey, Feng Peng, Kar­
tik Perisetla, Bibhu Prasad Panigrahi, Adeel Qayyum, Satyen Rai , Sankar Ramanathan. Manoel 
Ramon, George V. Reilly, Swarup Sahoo, Sumanth Sathyanarayana , Dennis Sell, Raj Shah, Sarthak 
Sharma, Vaibhav Sharma, Aishwarya Singh, Manu Sinha, Manish Sonal, Shivendra Srivastava, Janet 
Sung, Andres Gutierrez Ramirez, Abdus Sayef Reyadh, Jim Tang, Vaibhavi Tiwari, Daniel Tseng, 
Mehmet $evki Otebay, Ritikesh Vali, Siddharth Verma, Horatiu Eugen Vlad, Krishnakanth Vuppala­
pati, Haoyu Wang, Xinwei Wang , Larbi Wiran, Yan Wu, Angela Xiang, Lingqian Xie, Hunter Xu, 
Chang You, Jiashen (Jason) Zhang, Kaiying Zhang, Tao Zhang, Yuheng Zhao, and Xiao Zhu. 
I s 
I I 
Contents 
Preface v 
Introduction 1 
Coding Interviews : What to Expect . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 
What do Interviewers Look For? • . . . . . . . . . . . . . . • . . . . . . . . . . . . . . . . 2 
How to Approach a Problem in an Interview • • • • • • • • • • . . . . . . . . . . . . . . , 3 
Effective Communication in Interviews . . . . . . . . . . . . . . . . . . . . . . . . . . • . 4 
Chapter 1 Two Pointers 7 
Introduction to Two Pointers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7 
Pair Sum - Sorted . . . . . . . . . . . . . . . . . . . . . . . .. . . . . . . . . . . . . . . . . 10 
Triplet Sum • . • . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . • . 14 
Is Palindrome Valid . . . . . . • . . . . • . . . . . . . . . . . . . . . . • . . . . . . . . . • . 20 
Largest Container . . . . . . . . . . . • . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24 
Chapter 2 Hash Maps and Sets 29 
Introduction to Hash Maps and Sets . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29 
Pair Sum - Unsorted . . . . . • . . . . • . . . . . . . . . . . . . . . . . . . . . . . . . . . . 32 
Verify Sudoku Board . . . . . . . . . . • . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35 
Zero Striping . . . . . . . . . . . . . . • . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40 
Chapter 3 Linked Lists 47 
Introduction to Linked Lists . . . . . . • . . . . . . . . . . . . . . . . . . . • . . . . . . . . 47 
Linked List Reversal • . . . . . . . . . • . . . . . . . . . . . . . . . . . . . . . . . . . . . . 50 
Remove the Kth Last Node From a Linked List . . . . . . . . . . . . . . . • . . . . . . . . 56 
Linked List Intersection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 60 
LRU Cache . . . . . • . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 63 
Chapter 4 Fast and Slow Pointers 71 
Introduction to Fast and Slow Pointers . . . • . . . . . . . . . • . . . . . . . . . . . . . . . 71 
Linked List Loop . . . . . . . . . . . . . . . • . . . . . . . . . . . . . . . . . . . . . . . . . 73 
Linked List Midpoint • • . • • • • . • • , . . • • • • • . . . . . . . . . . . . . . . . . . . . . 77 
Happy Number . . . . . . . . . . . . . . . . • . . . . . . . . . . . . . . . . . . . • . . . . • 80 
Chapter 5 Sliding Windows 83 
Introduction to Sliding Windows . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . • 83 
Substring Anagrams . . . • . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 86 
Longest Substring W ith Unique Characters . . . . . . . . .. . . . . . . . . . . . • . . . . . 90 
Longest Uniform Substring After Replacements. . . . . . • . . . . . . . . . . . . . . . . . 95 
Chapter 6 Binary Search 101 
Introduction to Binary Search . • . . . . . . . . . . . . . . • . . . . . . . . . . . . . . • . . 101 
Find the Insertion Index . . . . • . . . . . . . . . • . . . . • . . . . • . . . . . . . . . • . . 105 
11 
I 
First and Last Occurrences ofa Numb er . • . • • • • • • • • · · · • • • • • . • • . • • • • 110 
Cutting Wood .... . • . • . • • • • • • • • • • · · · · • · • · • • · • · • · · • · · • · 116 
Find the Target in a Rotated Sorted Array • , , • , , , , , • • • • • • • • , • • , , • • , • , 122 
Chapter 7 Stacks 
Introduction to Stacks . . . • . . • • • . • • • • • • • · • · • • • · • 
Valid Parenthesis Expression . • . . . . • • • • • • • • • · • • • · 
Next largest Number to the Right . . . • . • • . . • . • • • • • 
Evaluate Expression . . . . . . • . . . . • • • • • • • • • • 
Chapter 8 Heaps 
Introduction to Heaps . . . . . • . • . . • • • • • • • • • · 
K Most Frequent Strings • . . . • • . • . . . • . . . . . • • 
Combine Sorted linked lists . • . . • • . . . . • • • • • • 
Media.n of an Integer Stream . • . . . • . . . . . • • • • . • • 
Chapter 9 Intervals 
Introduction to Intervals . • . . • . . . . . . • • • • . • . . 
Merge Overlapping Intervals • • • . . • . . . . . • . . . • 
Identify All lnter:val Overlaps . • • . • • • . . . • • . . • 
largest Overlap of Intervals . . . • • . • . . • • • • . • . • • • 
Chapter 10 Prefix Sums 
Introduction to Prefix Sums . • • • • • • . • . • • • . • • , 
Sum Between Range . . . . . . . . . . . . • . . . . . . • 
K-Sum Subarrays . . . . . . . . . : . . . . • • • • • • • · 
Product Array Without Current Element . • . . . . . . . 
Chapter 11 Trees 
Introduction to Trees . . . . . . • . . • . . . . . • . . . 
Invert Binary Tree . . . . . . . . . . . . . . . . . • . . • 
Balanced Binary Tree Validation . . . . . . . . . • • . . 
Rightmost Nodes of a Binary Tree . . . . . . . . • . . . 
Widest Binary Tree level . . . . . . . . . . . . . • . . . 
Binary Search Tree Validation . . . . . . . . . . . • . . . 
lowest Common Ancestor . . . • . • . • . • . . • . . . • 
Build a Binary Tree From Preorder and lnorder Traversal·s 
Maximum Sum of a Continuous Path in a Binary Tree 
Chapter 12 Tries 
Introduction to Tries . . . . . . . . . . . • . • . • . . . . . . • . . . 
Design a Trie • . . . . . . . . . . . . . . . • • • . . . . . . . . • . . 
Insert and Search Words with Wildcards . . . . . . . . . . • . . . . 
127 
127 
130 
133 
137 
143 
. .. . . . . 143 
.... . . 145 
. .. . .. 151 
. . . 155 
159 
1S9 
. . ... . . . 161 
. . . 166 
... . .... 170 
175 
. ... 175 
. . . 177 
. .. 180 
. .. 184 
189 
189 
. ... ... 193 
. .. . 197 
. . . . 200 
. ... 204 
. . . . 207 
. .. . 212 
. . .. 216 
. .. . 221 
Find All Words on a Board . . . . . . • • • • . . • • . • . • . • • . . • • • • • 
227 
. ... 227 
. . . . 230 
. . .. 235 
. ... ... 239 
Chapter 13 Graphs 
Introduction to Graphs . . . . . . . . . . . . . . . . . . . • . 
Graph Deep Copy . . • . • . . . . . . . . . . . . • . . . . • . 
Count Islands . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Matrix Infection . . . . . . . . . . . . . . . . . . . . . . . . . 
Bipartite Graph Validation . . . . . . . . . . . . . . . . . . . . . . . . . . 
longest Increasing Paith . . . . . . . . . . . . . . . . . . . . . . . . . . . 
Shortest Transformation Sequence . . . . . . . . . . . . . . 
Merging Communities . . . . . . . . . . . . . . . . . . . . . . . . . . . . 
247 
. .... . . 247 
. • . . 250 
. ...... 253 
. . . . . .. 258 
· , . . . .. 264 
. ... 268 
. . .. 272 
· ... 280 
Prerequisites . . . . . . . . . . . . . . . . . . . . . . . . • . . . . • . • . . • . . • . . . . . 287 
Chapter 14 Backtracking 293 
Introduction to Backtracking . . . . . . . . . . . . . . . • . . . . . . . . . • . . . . . . . . 293 
Find All Permutations . . . . . . . . . . . . . . . . . . . • . . . . . . . . . . . . . . • . . . 298 
Find All Subsets . . . ... . .. ... ... . .. ....... . . .... . . . ... ... . 302 
N Queens . . . . . . . . . • . . . . . . . . . . . . . . . . . . . . . . . . . . • . . . . . . . . 305 
Chapter 15 Dynamic Programming 309 
Introduction to Dynamic Programming . . . . . . . . . • . . . . . . . • . • . . . . . . . . 309 
Climbing Stairs ......•..........................•........ 311 
Minimum Coin Combination .... . . .. ... .... .. ........•. . . .. .. . 316 
Matrix Pathways ..... .. ... . ....• . ... . ..... ..... .•.... .... 321 
Neighborhood Burglary ...........•............... . •........ 325 
Longest Common Subsequence . . . . . . . . . . . . . • . . . . . . . . . • . . . . . . . . 329 
Longest Palindrome in a String . . . . . . . • . . . . . . . . . . . . . . . . • . . . . . . . . 334 
Maximum Subarray Sum . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 339 
0/1 Knapsack .. .....• .. .... ...•. .. .. .. .. . . ... .. • ..... .. . 345 
Chapter, 16 Greedy 351 
Introduction to Greedy Algorithms . ...... ... .....•... .... ... ..... 351 
Jump to the End . . . . . • . . . . . . . . . • . . . . . . . . . • . . . . . . . . . . . . . . . 354 
Gas Stations . . . . . . . • . . . . . . . . . • . . . . . . . . . . . . . . . . . . . . . . . . . 358 
Candies . . . . . . . . . . • . . . . . . . . . • . . . . . . . . . . . . . . . . . . . . . . . . • 364 
Chapter 17 Sort and Search 371 
Introduction to Sort and Search . . . . . . • . . . . . . . . . . . . . . . . . . . • . . . . • 371 
Sort Linked List . . . . . . . . . . . . . . . . . . . . . . . . . • . . . . . . . . . . . . . . • 373 
Sort Array . . . . . . . . . • . . . . . . . . . . . . . . . . . . . • . . . . . . . . . • . . . . • 379 
i<th Largest Integer . . . . • . . . . . . . . . . . . . . . . . . . • . . . . . . . . . • . . . . • 386 
Chapter 18 Bit Manipulation 393 
Introduction to Bit Manipu lation . . . . . . • . . . . . . . . . • . . . . . . . . . • . . . . • 393 
Hamming Weights of Integers . . . . . . . • . . . . . . . . . . . . . . . . . . . • . . . . • 396 
Lonely Integer . . . . . . • . . . . . . . . . • . . . . . . . . . • . . . . . . . . . . . . . . • 399 
Swap Odd and Even Bits • • . . . . . . . . • . . . . . . . . . . . . . . . . . . . • . . . . . 401 
Chapter 19 Math and Geometry 405 
Introduction to Math and Geometry .... •... . ..... •............... 405 
Spiral Traversal . . . . . . . . . . . . . . . . . . . . . . . . . . . . • . . . . . • . • . . . . . 406 
Reverse 32-Bit Integer .. •..... . .•. •....•.. . . •.. ...... ......• 411 
Maximum Collinear Points ...•.....•.. .. .... .•.... .. ...• . . ... 415 
Afterword 421 
Preface 
Have you ever felt the crushing disappointment of being in a coding interview and realizing you 
have no idea how to find a cycle in a graph? Or maybe you've found yourself second-guessing 
whether to use < or s in a binary search algorithm? Don't worry, you're not alone . 
The sheer volume of coding problems available online can be overwhelming, making it difficult to 
know where to start, what to focus on, and how to tackle complex subjects . This barrier is faced 
by both novices and seasoned engin€@rs. 
Enter -coding Interview Patterns.• This book is designed to be your comprehensive guide to mas­
tering coding Interviews. We cut through the noise to bring you a curated collection of essential 
data structures and algorithms, all presented in a way that's quick to learn and easy to understand . 
Our goal is to help you not only solve the problems at hand, but also to recognize and apply the 
underlying patterns to new challenges with confidence . 
Each chapter guides you through relevant problems step-by -step, in the way you would approach 
them in high-pressure interviews . We break down each problem, provide illustrations, and dive 
deep into the reasoning and intuition behind each solution. 
Prerequisites 
Before diving into the 101 coding interview problems in this book , it's important to ensure you 
have a solid foundation in a few key areas: 
• Be comfortable with at least one coding language. 
• Understand programming essentials: syntax, control structures, basic object-oriented pro-
gramming , etc. 
• Know about simple data structures like arrays and lists. 
• Be familiar with algebra, including logarithms and exponents . 
• Understand the basics of recursion. 
• Understand how Big O notation and complexity analysis work. 
How to Use This Book 
To ensure a structured learning experience and address dependencies between chapters, we've 
put considerable effort into develop ing a suggested order for tackling each chapter . Of course, if 
you prefer to approach the problems in a different order, that's perfectly fine, as dependencies are 
generally minimal. 
Iv 
[ ByteByteGo's 181 Coding Inter.view Probl.ems j 
( Two Pointers ) 
• i 
~ 
( Hash flaps and Sets ) 
f 
:- .. ·····-··· .. -· .. ············•·"'·· : .• : ,i 
~ * * * 
~ ------~-:-"t:?..,. .. ~-=-~i-) ( Prefix ~ 
~ i ~ 
( Fast and stow Pointers ) l ( St~ks ) 
: ............................................. ; 
: ,:, 
( He;ps) 
... ...... . .,,.,..,_,.,_,. .,.,.,,. .,.,-••••-•·,., ........... .. .,., .,.,,.., ., ., ., .• ,..,., _., ,.,.., .,..,.,.,., .,.,., ,.I 
. . . . . . 
~ * * 
( Tr:es ) ( Intervals ) ( Sort and Search ) 
................. _ .......................... '! -··--···-··· ............ _ ........... . . . . i ~ * 
( Backtracking ) 
! 
. 
,:, 
( Dynaic Prograaing ) 
! .............................................................. +---···--................................ ' . . . 
~ ~ ~ 
( Bit llanipu'Lation ) (Greedy) ( f1atih and Geometry) 
Bonus Learning Material 
Due to the space limitations of this book, we aren't able to feature every problem and solution. 
Therefore; we've compiled a PDF with bonus problems and their solutions as a supplementary 
resource. 
To receive the bonus PDF, sign up for our Coding Interview Patterns newsletter by usJng the link 
below or scanning the QR code. 
I bit.ly/coding-patterns-pdf 
Practice, Practice, Practice 
The only way to truly excel in coding interviews is with consistent practice . We highly recommend 
visiting our website to practice all 101 problems. Engaging with these problems on our platform is 
going to reinforce your learning, and better prepare yo,u for high-stakes coding interviews: 
f bit.ly/run-code 
Solutions Repository 
You slhould invest ample time attempting to solve the problems on your own. However , if you get 
stuck or want to review the code in your favorite code editor, we've created a GitHub repository 
for easy access: 
f bit.ly/coding-patterns-code 
\ 
Introduction 
The tech industry's eternal need for talent has led to evolving hiring practices . Initially, major tech 
companies like Microsoft relied on brain teasers to evaluate candidates' problem-solving abilities . 
However, these puzzles often fell short in assessing a candidate's true competency , experience, 
and programming skills. 
Recognizing these limitations , the industry pivoted towards coding interviews. This shift acknowl­
edged the diverse nature of software engineering, where pfOfessionals poss~ss vari~d and distinct 
knowledge bases. Even t hough coding interviews aren't perfect. they provide a more inclusive 
approach, allowing a wider range of candidates to showcase their programming prowess, while 
effectively evaluating thei r problem-solving skills. 
Codi'ng Interviews: What to Expect 
During a coding interview, you are presented with various pro,gramming challenges designed to test 
your knowledge of data structures and algorithms, as well a,s your ability to write clean, efficient 
code. Interviewers aren't just looking for the correct solution, they're interested in under standing 
how you approach the problem, think through different solutions, and communicate your reasoning 
clearly, 
It's important to avoid bugs, but don't stress too much about minor mistakes. In fact, identifying 
and fixing bugs on the fly can be a positive sign. showing your debugging skills and attention to 
detail. 
Additionally, interviewers want to hear your thought process as you work through the problem . 
Make sure to explain your decisions. discuss any trade-offs , and provide a narrative of your ap­
proach as you code. The coding language you use in an interview may vary depending on the role, 
so be sure to confirm your language preference with your recruiter beforehand . 
Types of Coding Interviews 
Coding assessments, come in various formats, each with its own set of ex1Pectations and challenges. 
Understanding these formats will help you prepare more effectively. 
I 1 
Online assessment 
Phone screen 
This is a timed, remote test to evaluate your skills and 
knowledge via various coding challenges or multiple-choice 
questions. 
A phone screen interview is typically a brief initial 
assessment, usually lasting 30-60 minutes. This step in the 
hiring process serves multiple purposes: 
• The interviewer can eval.uate your understanding of the 
company and the role. 
• The interviewer may assess how well you flt the team's 
culture. 
• Depending on the position. it can include technical 
questions, or even coding challenges .. 
--------
This is a coding task or project to be completed in your own 
time. It allows you to work at your own pace and 
Take-home assignment demonstrate your problem-solving skills. These assignments 
usually require a well-structured cod:ing style, thorough 
testing, and clear documentation . 
These interviews consist of a series of technical and 
sometimes behavioral interviews conducted at the 
company's location, or virtually. The coding interview portion 
on-site/final day interviews of these interviews involves solving coding problems on a 
whiteboard, or using an online coding tool. The emphasis is 
on both the correctness and efficiency of your solutions, and 
your communication skills during the interview . 
What do Interviewers Look For? 
Positive Signals 
• Strong problem-solviAg skills: Demonstrate a so.lid grasp of data structures and algorithms. 
It's essential to know when and how to use them to solve complex problems efficiently • 
• Effective communication: Clearly explain your reasoning, discuss trade •offs, and ensure the 
interviewer understands your approach and thought process . 
• Interaction and collaboration: Engage with the interviewer, ask clarifying questions, and col· 
laborate to refine your solution. This shows your ability to work well in a team. 
• Clean, efficient code: Writing code that's not only correct, but is als,o clean, readable, and 
efficient is a big plus. 
• Ability to optimize: Identify opportunities to optimize your solution's time and space com­
plexity. 
• Adaptability and flexibility: Be open to feedback and willing to consider alternative solutions. 
Interviewers value candidates who can pivot and adapt their approach when necessary. 
• Testing and debugging skills: Proactively test your code and effectively debug errors. Commit 
to delivering a high-quality solution. 
2 I Introduction 
Negative Signals 
• Weak fundamentals: A poor understanding of basic data structures , algorithms, and program­
ming fundamentals can hinder your ability to solve problems efficiently . 
• Lack of clarity: Struggling to articulate your thought process, or explain your approach cain be 
a red flag. Interviewers need to understand your reasoning in order to assess your problem­
solving skills accurately. 
• Overconfidence: Displaying arrogance or overconfidence can be off-putting to interviewers . 
It's important to show humility and a willingness to learn. 
• Rigidity: Being inflexible and resistant to feedback, or refusing to consider allternative ap­
proaches can be a red flag. Interviewers value candidates who can adapt and think critically . 
• Ignoring constraints : Failing to consider problem constraints or edge cases can indicate a lack 
of thoroughness. 
• Poor time management: Spending too long on one aspect of the problem, or not completing 
the solution within the allotted time can be a significant drawback . 
How to Approach a Problem in an Interview 
Having a framework for answering coding interview problems is more important than many may 
realize. An unstructured answer makes your solution difficult to follow. Here is our recommended 
guide for tackling coding problems. 
0 
Problem 
Clarif ication 
J, 
ft Algorithm. 
U Design · 
J, 
A Approximate 
~ Complexity Analysis 
J, 
~ C·odlng) 
J, 
A Restate 
~ Complexity 
~Testing) 
1. Clarify the problem and collect constraints. 
0 Restate the problem in your own words. This ensures you and your interviewer are on 
the same page. 
o Ask clarifying questions to gather all necessary constraints and edge cases. 
2. Desfgn your algorithm . 
o It's useful to start with a brute force or naive solution. A simple solution is better than 
no solution . More optimal solutions can sometimes be built up from the brute force or 
How to Approach a Problem in an Interview I 3 
naive solution. If it's straightforward, describing it verbally without coding it up might be 
sufficient 
o Consider and discuss multiple po,ssible solutions . Talk thl'ough these options, decide 
which one will work best. and explain your choice. 
o If the algorithm is complex, consider using pseudocode. This makes your strategy clear 
ahd can serve as a high-level guide when writing the actual code. 
3. Provide approximate time and space complexity estimates. 
o Provide an initial complexity analysis of your approach to demonstrate its effectiv ,eness 
and discuss it with the interviewer. 
o At this stage, an approximation is usually acceptable for more complicated algorithms. A 
more thorough analysis can be done once the code is written . 
4. Write clean, readable code. 
0 Use meaningful variable names when possible. 
0 Making use of helper functions can help structure your code and avoid repetition. 
0 Designing custom classes for specific objects can improve readability (e.g., representing 
intervals with an Interval class with start and end attributes) . 
5. Restate the complexity. 
o Clearly state the time and space complexity of your code . 
0 Highlight any differences between this and the initially stated complexity. Explain why 
these differences exist 
6. Test your code. 
° Consider using a reasonable number of test cases to ensure your code is correct. 
0 Test simple cases: start with simple test cases to ensure the basic functionality of the code 
works. 
0 Test edge cases: think about unusual or ,extreme inputs that might break your code. 
0 Test boundary values: ensure the code correctly handles values at the lower and upper 
limits of your input tange (e.g., if an integer input can be between O and 2 31 - 1, test both 
0 and 231 ~ 1) . 
.. Use testing as an opportunity to identify and fix any bugs in your code. 
Effective Communication in Interviews 
Communication is a crucial element in coding interviews. Are you asking for requirements and 
clarification when necessary, or do you just dive into the code? Remember, the coding interview 
should be a conversation, so don't hesitate to as.k questions. Here are some tips on how effective 
communication can boost your chances of success: 
• Think out loud. Run through your thought processes with the interviewer . It's often better 
for them to see how you leverage observations and tackle the problem from various angles, 
rather than to arrive at the optimal solution without any discussion. 
• Ensure the interviewer is following along. This is crucial because it allows you to clarify any 
confusion they might have about your approach, correct misunderstandings, and highlight any 
flaws in your approa·ch, if you're on the wrong track. 
• Discuss alternative approaches. When faced with multiple ways to approach a problem -
4 I Introduction 
such as choosing between different data structures - let the interviewer know your options . 
Discuss pros and cons of each, and explain your final choke. 
• Getting unstuck. If you find yourself stuck, explain where you are in your thought process , 
what options you've considered, and why you think there's a dead end . This allows the inter­
viewer to understand your situation and possibly provide guidance. 
• Thinking time. Sometimes , it's useful to take a moment to think about a problem in a period of 
silence . Always let the interviewer know if you need a minute to think about it. This clarifies 
that you're processing and tackling the problem , and are not just stuck and lost for words. 
In addition to the interview tips in this int,roduction, you will find many more in the upcoming 
chapters. With all that said, let's dive straight in and master the coding interview patterns that will 
take your interview performance to the next level! 
Effective Communication in Interviews I 5 
6 / c;hapter 
II 
Two Pointers 
Introduction to Two Pointers 
As the name implies, a two-pointer pattern refers to an algorithm that utilizes two pointers. But 
what is a pointer? It's a variable that represents an index or position within a data structure, like 
an array or linked list. Many algorithms just use a single pointer to attain or keep track of a single 
element: 
cp 
[. . . 14 5 5 20 ... ] 
Introducing a second pointer opens a new world of possibilities. Most importantly , we can now 
make comparisons. With pointers at two different positions, we can compare the elements at 
those positions and make decisions based on the comparison: 
qi cp 
[.. . 14 S 5 20 ... ] 
,- -- - - - - - - -- - - -- -- -
, compare(nums[i], nums(j]) : 
: ---+ make decision ' 
--- -------- ---------
In many cases, such comparisons are made using two nested for-loops, which takes O{n2) time, 
where n denotes the length of the data structure. In the code snippet below, i and j are two 
pointers used to compare every two elements of an array: 
for i in range(n): 
for j in range(i + 1, n): 
compare(nums[i], nums[j]) 
Often, this approach does not take advantage of predictable dynamics that might exist in a data 
structure. An e)(ample of a data structure with predictable dynamics is a sorted array: when we 
move a pointer in a sorted array, we can predict whether the value being moved to is greater or 
smaller. For example, moving a pointer to the right in an ascending array guarantees we're moving 
to a value greater than or equal to the current one: 
~ 
[1 2 3 4] 
sorted array 
.·------- ' 
, predi,tion: if nums[i] == 2, then nums[i + l] ~ 2 , 
I 
I 
-- ------------------ --- -- ---- ----- ---
17 
I 
I 
l 
As you can see, data structures with predictable dynamics let us move pointers in a logical way. Taking advantage of this predictability can lead to improved time and space complexity, which we11 
Illustrate with real interview problems in this chapter. 
Two-pointer Strategies 
Two-pointer algorithms usually take only O(n) time by eliminating the need for nested for-loops. 
There are three main strategies for using two pointe1rs. 
Inward traversal 
This approach has pointers starting at opposite ends of the data structure and moving inward to­
ward each other. 
The pointers move toward the center, adjusting their positions based on comparisons, until a cer­
tain condition is met, or they meet/cross each other. This is ideal for problems where we need to 
compare elements from different ernds of a data structure. 
Unidirectional traversal 
In th.is approach, both pointers start at the same end of the data structure (usually the beginning) 
and move in the same direction: 
These pointers generally serve two different but supplementary purposes. A common application 
of this is when we want one pointer to find information (usually the right pointer) and another to 
keep track of information (usually the left pointer). 
Staged traversal 
In this approach, we traverse with one pointer, and when it lands on an element that meets a certain 
condition, we traverse with the second pointer: 
Similar to unidirectional traversal, both pointers serve different purposes. Here, the first pointer 
is used to search for something, and once found, a second pointer finds additional information 
concerning the value at the first pointer. 
We discuss all of these techniques in detail throughout the problems in this chapter , 
When To Use Two Pointers? 
A two-pointer algorithm usually requires a linear data structure, such as an array or linked list. 
Otherwise, an indication that a problem can be .solved using the two-pointer algorithm, is when 
the input follows a predictable dynamic, such as a sorted array. 
Predictable dynamics can take many forms. Take, for instance, a palindromic string. Its symmetrical 
pattern allows us to logically move two pointers toward the center. As you work through the 
8 I Chapter 1. Two Pointers 
problems in this chapter, you'll learn to recognize these predictable dynamics more easily. 
Another potential indicator that a problem can be solved using two pointers is if the problem asks 
for a pair of values or a result that can be generated from two values. 
Real-world Example 
Garbage collection algorithms: In memory compaction - which is a key part of garbage collection 
- the goal is to free up contiguous memory s.pace by eliminating gaps left by deallocated (aka dead) 
objects. A two-pointer technique helps achieve this efficiently: a 'scan' pointer traverses the heap 
to identify live objects, while a 'free' pointer keeps track of the next available space to where live 
objects should be relocated. As the 'scan' pointer moves, it skips over dead objects and shifts live 
objects to the position indicated by the 'free' pointer, compacting the memory by grouping all live 
objects together and freeing up continuous blocks of memory. 
Chapter Outline 
( Two P,ointers ) 
f 
. . ... -........ -.... ---------·--------·--...... -------. ---.. -------------. : : : 
~ i ~ 
, ', : ,' --- ---- -,. 
Inward Traversal. • : 1 Unidirectional. Traversal. • 
- Pair Sum - Sorted : : - Shift Zeros to the End (BONUS PDF) : 
: I I - Triplet Sum • , ____________________________ • 
1 - Largest Container 
- Is Palindrome Valid 
I I , __________________ ; 
,------------ ----------------------, I I 
1 Staged Traversa'l , 
: - Next Lexicographicat Sequence (BONUS PDF) : 
I , ___________________ _______________ , 
</> 
I 
Practice these problems on our online code editor 
'. ~ bit.ly/run-code . . . .. . . .. -: . 
• ••.-..•:,<-L • • ... ... - .J 
To receive the bonus PDF, sign up for our Coding Interview Patterns newsletter by using the link 
below: 
I bit.ly/coding-patterns-pdf 
The two-pointer pattern is very versa ti le and, consequently, quite broad. As such, we want to cover 
more specialized variants of this algorithm in separate chapters, such as Fast and Slow Pointers and 
Sliding Windows. 
Introduction to Two Pointers I 9 
Pair Sum - Sorted 
Given an array of integers sorted in ascending order aAd a target value , return the index~s 
of any pair of numbers in the array that sum to the tar-get. The order of the indexes In the 
result doesn't matter. If no pair is found , return an empty array. 
E>cample 1: 
! Input nums e ( -5, -2, 3, 4, 6]., target = 7 
I 
Output t2, 3) 
Explanation: nums[2] + nums[3] = 3 + 4 = 7 
Example 2: 
Input nums = [1, 1, 1], target = 2 
Output: (0, 1J 
Explanation: c:>ther valid outputs could be [ 1, 0] • [ e., 2] , [ 2, 0] , [ 1, 2] or 
I [2, 11 . 
Intuition 
The brute force solution to this problem involves checking all possible pairs. This is done using two 
nested loops: an outer loop that traverses the array for the first element of the pair, ·and an inner 
loop that traverses the rest of the array to find the second element. Below is the code snippet for 
this appr:oach: 
def pair_sum_sorted_brute_force(nums: List[int], 
target : int) -> List[int]: 
n = len(nums) 
for i in range,(n): 
for j in range{i + 1, n): 
if nums[i] + nums[j] -- target: 
return [i, j] 
return [] 
This approach has a time complexity of O(n2), where n denotes the length of the array . Here, we 
do not take into account that the input array is sorted . Could we use this fact to come up with a 
more efficient solution? 
A two-pointer approach is worth considering here because a sorted array allows us to move the 
pointers in a logical way. Let's see how this works in the example below: 
[-5 -2 3 4 6]. 
0 1 2 3 4 
target= 7 
A good place to start is by looking at the smallest and largest values : the first and last elements 
res~ctively. The sum of these two values is 1. ' 
( lrt} 
8fJ ----------I I 
[-5 -2 3 4 6] I sum= 1 I 
I I 
0 1 2 3 4 ------ ----
10 I Chapter 1. Two J)qinters 
Since 1 is less than the target, we need to move one of the pointers to find a new pair with a larger 
sum. 
• Left pointer: The left pointer will always point to a value less than or equal to the value at the 
right pointer because the array is sorted . Incrementing it would result in a sum greater than 
or equal to the current sum of 1. 
• Right pointer: Decrementing the right pointer would result in a sum that's less t han or e.qual 
to 1. 
Therefore, we should increment the le.ft pointer to find a larger sum: 
[1r) [rifht) , - - - ---- -----, 
(-5 -2 3 4 6] :_~u~_=_:_<_~-~ --1:::~':.:_: 
9 1 2 3 4 
... -~rt J 
[-5 -2 3 
0 1 2 
f rirt] 
4 6] 
3 4 
Again, the sum of the values at those two pointers (4) is too small. So, let's increment the left 
pointer: 
I 1ef l 
[-5 -2 3 
0 1 2 
[rirt) 
4 6] 
3 4 
.•··'-:Jt 1 t r1f t l 
[-5 -2 3 4 6] 
0 1 2 3 4 
I I 
, sum = 4 < 7 ~ left += 1 , 
1_ - - - - - - - - - - - - - - - - - - - - - _, 
Now, the sum (9) is too large. So, we should decrement the right pointer to find a pair of values 
with a smaller sum: · 
r lrt ) [ rirt I I - - - - - - - - - - - - - - - - - - - - - - - - I 
[-5 -2 3 4 6] , sum = 9 > 7 ~ right -= 1 , 
0 1 2 3 4 '- - -- -- --- ---- --------- --' 
~[rl~-~~--
t-s -2 3 4 6 l 
0 1 2 3 4 
Finally, we found two numbers that yield a sum equal to the target. Let's return their indexes: 
~(1~-~~-. 
[-5 -2 3 4 6] 
0 1 2 3 4 
,- -- - - - - -- --- ---- - --------- ---~, 
, sum = 7 == 7 ---+ return [left, right] 1 
I I 
------ ------------------------
Pair Sum • Sorted I 11 
Above. we've demonstrated a two-pointer algorithm using inward traversal. Let's summarize this 
logic. For any pair of values at left and right: 
• If their SUf1'! is less than the tlrge~. increment left, aiming to increase the sum toward the 
target value. 
• If their sum is greater than the target, decrement right , aiming to decrease the sum toward 
the target value. 
• If their sum is equal to the targ!,?t value. return [left, right]. 
We can stop moving the left and right pointerrs when they meet. as this indicates no pair sum­
ming to the target was found. 
Implementation 
def pa.tr_sum_sorted(nums: List[int], target : int) - > List[int]: 
left. right '" 0 • l@n ( nums) - 1 
while left< right: 
sum= num~[left] + oums[right] 
# If tl'le svm is smaller , incre ment the left pointer, aiming 
I; tQ increase the sum toward the target val ue. 
if sum< target: 
left +== 1 
II If the sum is larger , decr ,ement the right pointer, aiming 
# to decrease the sum toward the target value. 
elif sum> target: 
right -==· 1 
# If the target pair is fo und, re·tu r n it' s inde xes. 
else; 
return [left• right] 
return [] 
Complexity Analysis 
T:ime complexity: The time complexity of pair _sum_sorted is O(n) because we perform approxi­
mately n iterations using the two-pointer technique in the worst case. 
Space complexity: We only allocated a constant number of varfables, so the space complexity is 
0(1). 
Test Cases 
In addition to the examples already discussed, here are some other test cases you can use. Thes 
extra test case.s cover different contexts to ensure the code works well across a range of input: 
Testing is important because it helps identify mistakes in your code, ensures the solution works fo · 
uncommon inputs; and brings attention to cases you might have overlooked. r 
12 I Chapter 1. Two Pointers 
nums ,. [l 
target = 
1
0 
nums ,. (1] 
ta1rget = 1 
nums = (2, 3] 
target = 5 
nums = (2., 4] 
target = 5 
nums = [2, 2, 3] 
target = 5 
nums = [-1, 2, 3] 
target = 2 
nums = [ - 3, -2, -1 I 
target = -5 
Interview Tip 
[] 
[] 
[0, 1] 
[] 
[0, 2] or [1, 
[0, 2] 
[0, 1] 
Tests an empty array. 
Tests an array with just one element. 
Tests a two-element array that contains a pair 
that sums to the target. 
Tests a two-element array that doesn't contain 
a pair that sums to the target. 
2] Testing an array with duplicate values. 
Tests if the algorithm works with a negative 
humber in the target pair. 
Tests if the algorithm works with both 
numbers of the target pair being negative. 
-------- ---- ------ -------- ------ -- ---- ------------ ---------- ------
I 
: Tip: Consider all information provided. 
-H-·v· 
I 
: When interviewers pose a problem, they sometimes provide only the minimum amount of 
: information required for you to start solving it Consequently, it's crucial to thoroughly evaluate 
: all that information to determine which details aire essential for solving the problem efficiently. 
: In this problem, the key to arriving atthe optimal solution is recognizing that the input is sorted. 
I 
'··- ---------------------------------------------------------------
Pair Sum • Sorted I 13 
Triplet Sum 
Given an array of integers, return all triplets (a, b, c] such that a + b + c = 0. The 
solution must not contain duplicate triplets (e.g., [ 1, 2, 3] and [ 2, 3, 1] are £onsidered 
duplicate triplets), If no sud! triptets are found, return an empty array. 
Each triplet can be arranged in any order:, and the output can be returned in any order . 
.Example: 
' Input nuin.s = (0, -1" 2, -3, 1) 
I Output [(-3, 1, 2], [-1, 0, ll] 
Intuition 
A orute force solution involves cheC:ki ng every possible tripf et in the array to see if they sum to zero. 
This c;an be done using three nestec! loops, iterating through each combination of three elements. 
Duplicate triplets can be avoided by sorting .each triplet, which ensures identical triplets with differ­
ent representations (e.g., [1, 3, 2) and [3, 2, 1]) are ordered consistently ([1 , 2, 3]). Once 
sorted, we can add these triplets to a hash set This way, if the same triplet is encountered again, 
the hash set will only keep one instance. Below is the code snippet for this approach : 
def triplet_sum_brute_force ( nums: List [ int J) - > List [ List [ int J] : 
n = len(nums) 
# Use a hash set to ensure we don't add duplicate triplets . 
triplets = set() 
# Iterate through the indexes of all triplets . 
for i in range(n): 
for j in range(i + 1, n): 
fork in range(j + 1, n): 
if nums[i] + nums[j] + nums[k] == 0: 
II S('rt the triplet before incl.vding it in the 
# hash set. 
triplet= tuple( 
sorted([nums[iL nums[j]., nums[k)]) 
) 
triplets.add(triplet) 
return [list(trip1et) for triplet in triplets] 
This solution is quite inefficient with a time complexity of O(n3 ) , where n denotes the length of the 
input array. How can we do better? 
Let's see if we can find at least one triplet that sums to 0. Notice that if we fix one of the num­
bers in a triplet, the problem can be reduced to finding the other two. This leads to the following 
observation: 
I 
For any triplet ( a, b, c ],, If we 6x 
1
a
1
, we can focus on fmding a pair [ b, c J that sums to' -a' 
(a + b + c = 0 ➔ t> + c = -a). 
1'4 I Chapter 1', Two Pointers 
sound familiar? That's because the problem of finding a pair of numbers that sum to a target has 
already been addressed by Pair Sum· Sorted. However, we can only use that algorithm on a sorted 
array. So, the first thing we should do is sort the input. Consider the following example: 
[-1 2 -2 1 -1 2] sort) [-2 -1 -1 1 2 2] 
Now, starting at the first element, -2 (i.e., 'a'), we'll use the pair _sum_sorted method on the rest 
of the array to find a pair whose sum equals 2 (i.e., '-a'): 
cp 
(-2 -1 -1 1 2 2] 
a 
pair _sum_sorted( [-1 -1 1 2 2], target = 2): 
Of1 
[-1 -1 1 2 
[ -1 
[1r1 
-1 1 2 
[-1 Of1 
-1 1 2 
~ 
2] 
[rirt) 
2] 
[ rT t I 
2 ] 
Iler l(rt t) 
[-1 -1 1 2 2] 
~~ght) 
[-1 -1 1 2 2] 
no pairs found 
• ---------------------- I 
" sum = 1 < • 2 ~ left += 1 
----------------------
I 
I 
I ---- ---------- -------- I 
I sum .. 1 < 2 ~ left += 1 I 
' ----------------------
I 
----------------------
:_s_u~_=_ ~ !_ ~ -~ _ ~i~~~ :~: _; 
I ---------, 
1 sum " 3 > 2 ~ right -= 1 , 
t .. - - - - - - - - - - - - - - - - - - - - -' 
:· left ~= -ri;ht -~ -b;e~k --·: ~--------------------~ 
l+ no triplet exists that starts with -2 
As you can see, when we called pair _sum_sorte-d, we did not find a pair with a sum of 2. This 
indicates there are no triplets starting with -2 that add up to 0. 
So, let's increment our main pointer, i, and try again. 
Triplet Sum I 15 
cp 
[-2 -1 -1 1 2 2] 
a 
p_air _sum_sorted( l-1 1 2 2]., target = 1): 
GyD (r,r] ---------- ------ ------ --------- - -~ : sum • 1 == 1 --+ pair found : [-1 2] ; 
: b C I 
[-1 1 2 2] 
( lr t ) Gfill 
(-1 1 2 2] 
[ ler)[~ 
[-1 l 2 2] 
( lei2:?gM) 
[-1 1 2 2 l 
pairs found: [-1 2] 
4 add[-~ -~ 
a b 
, --+ left +a 1 { to find more pairs) , 
·---- ----- - -- --- ----- ----- - - - ---- -- - -- ____ , 
~---------------- - - - - ' , sum .. 3 > 1 _,. right -• 1 : , ___ -- ---- ----- - --- - --- --- ~- --- -----.... --
I ,. - ' 
, sum .. 3 > 1 --+ right -• 1 I ,_ -- -- -- - - - - -- - -- -- - - - -- -- -- -- -- -- ----
------- -._ ------- - - - - - -- - -- - - - - --- - - ----, 
: left .,.. right --+ break : ,_ ---- - --- ~ - -- - ----- - ---- - - - - - - - ------ -----
2] to the result array 
C 
This time, we found one pair that resulted in a valid triplet. 
If we continue this process for the rest of the array, we find that [ -1, -1, 2] is the only triplet 
whose sum is 0. 
There's an important difference between the pair _sum_sorted implementation in Pair Sum· Sorted 
and the one in this problem_: for this problem, we don't stop when we find one pair, we keep going 
until ·all target pairs are found. 
Handling duplicate triplets 
Something we previously glos$ed over is how to avoid adding duplicate triplets. There are two 
cases in which this happens. Consider the example below : 
[ -4 ·4 · 2 0 0 1 2 3 ] 
Case 1: duplicate 'a' values 
The first instance where duplicates may occur is when seeking pairs for triplets that start with the 
same 'a' value: 
a 
[[] -4 -2 
a 
[-4 (] -2 
0 
0 
b 
0 (!] 2 
b 
0 IT) 2 
triplet [-4 
triplet [-4 
1 
1 
3] 
3] 
Since pair _sum_sorted would look for pairs that sum to '-a' in both instances, we'd naturally end 
16 I Chapter 1. Two Pointers 
up with the same pairs and, hence, the same triplets . 
To avoid picking the same 'a' value, we keep increasing i (where nums [ i] represents the value 'a') 
until it reaches a different number from the previous one. We do this before we start looking for 
pairs using the pair _sum_sorted method . This logic works because the array is sorted , meaning 
equal numbers are next to each other. The code snippet for checking duplicate 'a' values looks like 
this: 
# To pre vent duplicat e triple~s , ensure 'a ' is not a rep eat of the 
# previ ous el ement in the sorted array. 
if i > 0 and nums[i] == nums[i - 1]: 
continue 
. . . find triplets , • , 
ease 2: duplicate 'b' values 
As tor the second case, consider what happens during pair _sum_sorted when we encounter a 
similar issue. For a fixed target value ('-a'), pairs that start with the same number 'b' will always be 
the same: 
a b C 
[-4 -4 ~[!] 0 1 [I] 3 ] ~ triplet [-2 0 2] 
a b C 
[-4 -4 ~ 0 [fil 1 ~ 3 J ~ triplet [-2 0 2) 
The remedy for this is the same as before: ensure the current 'b' value isn't the same as the previous 
value. 
It's importa,nt to note that we don't need to explicitly handle duplicate 'c' values. The adjustments 
made to avoid duplicate 'a' and 'b' values ensure each pair [ a, b] is unique. Since 'c' is determined 
by the equation c = -(a + b ), each unique [a, b] pair will result in a unique 'c' value. Therefore, 
by just avoiding duplicates in 'a' and 'b', we automatically avoid duplicates in the ( a, b, c] triplets. 
Optimization 
An interesting observa,tion is that triplets that sum to 0 cannot be formed using positive numbers 
alone. Therefore, we can stop trying to find triplets once we reach a positive 'a' value since this 
implies that 'b' and 'c' would also be po-sitive. 
Implementation 
from the above intuition, we know we need to slightly modify the pair _sum_sorted function to 
avoid duplicate triplets. We also need to pass in a start value to indicate the beginning of the 
subarray on which we want to perform the pair-sum algorithm. Otherwise, the two-pointer logic 
remains nearly identical to that of Pair Sum - Sorted. 
def triplet_sum(nums: List[int]) -> List[List[int]] : 
triplets = [] 
nums .. sort ( ) 
for i in range (len(nums)) : 
# Optimizat i on: t rip let s consi stin g of only positive numbers 
# wi ll never sum t o 0. 
Triplet Sum I 17 
if nums(i] > 0: 
break 
II To avoid duplicate tf'iplets, skip •a' if it's the same as 
# the previous number. 
if i > 0 and nums [ i] .,. nums [ 1 - l] : 
continue 
II Find all pairs that s.um to a target of '-a ' ( - nums [ i 1) • 
pairs "' pair _su111_sorted_all_pairs ( nums.. i + l, - nums [i]) 
for pair in pairs: 
triplets.append(tnums[i]] + pair) 
return triplets 
def pair _sum_sorted_all_pairs (nums: List [int], 
start: int, target: int) -> List[int]: 
pairs=[] 
left, right 2 start, len(nums) - 1 
while left< right: 
sum= nums[left] + nums[right] 
if sum a:: target: 
pairs.append([nums[left], nums[right]]) 
left += l 
fl To avoid duplicate '[b, c]• pairs, s kip 'b' if it •s the 
# same as the previous number. 
while left< rigflt and nums[left] == nums[left - 1]: 
left+= 1 
elif sum< target: 
left+= 1 
else; 
right-= 1 
return pairs 
Complexity Analysis 
Time complexity: The ti.me complexity of triplet_sum is O(n2). Here's why: 
• We first sort the array, which takes O(n log(n)) time. 
• Then, for each of then elements in the array, we call pair _sum_sorted_all_pairs at most 
once. which runs in O(n) time. 
Therefore. the overall time complexity is O(n log(n)) + O(n2) = O(n2). 
Space complexity: The space complexity jsO(n) due to the space taken up by Python's sorting al· 
gorithm. It's important to note that this complexity does not include the output array triplets be· 
cause we're only concerned with the additiona'I space used by the algorithm, not the space needed 
for the output itself. 
If the interviewer asks what the space complexity would be if we included the output array, it would 
be O(n2). This is because the pa,ir _sum_sorted_all_pairs function , in the worst case, can add 
approximatelyn pair.s to the output Since this function is called approximately n times, the overall 
space complexity would be O(n2). 
18 I Chapter, 1. Two Pointers 
J 
-
Test Cases 
In addition to the exampl es already covered in this explanation, below are some others to consider 
when testi ing your code. 
nums • [] [] Tests an empty array. 
nu11s • [0] (] Tests a single-elem ent array. 
nums • [ 1, -1] [] Tests a two-element array. 
(0, 0, 0) (0, 0, 0] Tests an array where all three of its values 
nums • are the same. 
nums • (1, 0, l] [] Tests an array with no triplets that sum to 0. 
nums • (0, 0, 1, -1, 1~ -1] [ -1, 0, 1] Tests an array with duplicate trip,lets. 
Triplet Sum I 19 
Is Palindrome Valid 
A palindrome Is a sequence of characters that reads the same forward and backward. 
Given a strin,g. determine if it's a palindrome after removing all non-alphanumeric charac· 
ters. A character is alphanumeric if it's either a letter or a number. 
Example 1: 
i Inputs = •~ dog I a panic in a pagoda ... 
I Output True 
Example 2: 
, Input s = 
0
.abci23• 
1 Output False 
Constraints: 
The string may include a combination of lowercase English letters, numbers, spaces, and 
punctuations. 
Intuition 
Identifying palindromes 
A string is a palindrome if it remains identical when read from left to right or right to left. In other 
words, if we reverse the string. it should still read the same, disregarding spaces and punctuation: 
"racecar" reverse "racecar" 
An important observation is that if a string is a palindrome, the first character would be the same 
as the last, the second character would be the same as the second-to-last. etc: 
byteetyb 
I I I .__, I I I 
A palindrome of odd length is different because it has a middle character. In this case, the middle 
character can be ignored since it has no •mirror" character elsewhere in the string. 
r a c e c a r 
I I L._J I I 
Palindromes provides an ideal scenario for using two pointers (left and right). By initially set­
ting the pointers at the beginning arnd end of the string, we can compare the characters at these 
positions. Ignoring non-alphanumeric characters for the moment, the logic can be summarized as 
follows: 
• If the alphanumeric characters at left and right are the same; move both pointers inward to 
process the next pair of characters. 
• If not, the string is not a palindrome: return false. 
If we successfully compare all character pairs without returning false, the string is a palindrome, 
and we should return true. 
20 / Chapter 1. Two Pointers 
-
Processing non-alphanumell'lc characters 
Now, let's explore how to find palindromes that include non-alphanumeric characters. 
Since non-alphanumeric characters don't affect whether a string is a palindrome , we should skip 
them. This can be achieved with the following approach, which ensures the left and right pointers 
are adjusted to focus only on alphanumeric characters: 
• Increment left until the character it points to is alphanumeric . 
• Decrement right until the character it points to is alphanumeric. 
With this in mind , let's check if the string below is a palindrome using all the information we know 
so far: 
~ rr1rt) 
a+2cl2a 
C!f fr11@ 
a + 2 C I 2 a 
(1ru c,ht] 
a + 2 C I 2 a 
f lefi]4ightj 
a+2c!2a 
Qef~~ ght] 
a+2c!2a 
I - -- - -, 
• s[left] ,.,. s[right] --+ left +• 1, right -= 1 , 
t • 
----- ------- --- --------- -- --- ----
--------- ----- ------- -------- ----' , s[left) is not alphanumeric ~ left += 1 
I 
------ ---------- ----- ------------
I ---- - -. 
, s[left] == s[right] --+ left +a 1, right -= 1 , 
c_ - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - _, 
,- - -------, 
• s[right) is not alphanumeric ~ right -• 1 , 
I I 
---- --- ----- ------ ----------- -
------- -- ---- -- ------------------' , left == right ~ break 
I 
------------"--------------------
As shown above. when the left and right pointers meet, it signals our exit condition. When these 
pointers meet, we've reached the middle character of the palindrome, at which point we can exit 
the loop since the middle character doesn't need to be evaluated. However, we need to keep in 
mind that exiting when left equals right won't always be sufficient as an exit condition. For example, 
if the number of alphanumeric characters is even, the pointers won't meet. This can be observed 
below: 
~(fght] 
a b b a 
--------------------------------' , s[left] == s[right] ~ left += 1 right -=1 I I 
--------------------------------
[righl]lfD 
a b b a 
Therefore, we need to ensure we exit the loop when left equals right , or when left passes 
right. In other words, the algorithm continues while left is less than right: 
Is Palindrome Valid I 21 
-
while left< right: 
Implementation 
In Python, we ean use the'ihbuilt isalnum method to check if a character is alphanumeric. 
def is_palind 'rome_valid(s: str) -> bool: 
left. right= e. len(s) - 1 
while left < right : 
fl Skip non-alphanumeri .c characters from the left. 
while left < right and not s [left]. isalnum (): 
left +-=- 1 
# Skip noo-alphanum .eric characters frorrr the right. 
while left < right and not s[right] .isalnum(): 
right •= 1 
# If the characters at the left and right pointers don 't 
# match, the string is not a palindrome. 
H s[left] I= s[right]: 
return False 
left += 1 
right -= 1 
return True 
Complexity Analysis 
Time complexity: The time comple·xity of is_palindrome_valid is O(n), where n denotes the 
length of the string. This is because we perform approximately n iterations using the two-pointer 
technique. 
Space complexity: We only allocated a constant number of variables, so the space complexity is 
0(1). 
Test Cases 
In addition to the examples discussed, below are more examples to consider when testing your 
code. 
22 I Chapter 1. Two Pointers 
~ 
s • "" 
s = "au 
s = "aa" 
s s "ab" 
s = " I 
. ' (?)" 
s • "12.02.2021" 
s = "21.02.2021" 
s • "hello, world I" 
Interview Tips 
True 
True 
True 
False 
True 
True 
Fal se 
False 
Tests an empty string. 
Tests a single-character string. 
Tests a palindrome with two characters. 
Tests a non-palindrome with two characters. 
Tests a stri ng with no alphanumeric characters. 
Tests a palindrome with punctuation and 
numbers. 
Tests a non-palindrome with punctuation and 
numbers. 
Tests a non-palindrome with punctu ation. 
,---- -- ------ -- -- ---- ---
Tip 1: Clarify problem constraints . 
Q•, - . , . 
It's common to not receive all the details of a problem from an interviewer . For example, you 
might only be asked to •check if a string is a palindrome ." But before diving into a solution , it's ' 
important to clarify details with the interviewer, such as the presence of non-alphanumeric , 
characters, their treatment , the role of numbers, the case sensitivity of letters. and other rele-
' vant details. 
'------------ ------ --- ----- -- ---- --------- ----------- ------ -------~ 
\ 
,------------ ---- -------- ----------- ----- ----- ----- ----- --- -------~ 
Tip 2: Confirm before using significant in-built functions. 
-r1-'V' 
This problem is made easier by using in-built functions such as • i salnum (or equivalent). ' 
Before using an in-built function that simplifies the implementation, ask the interviewer if it's 
okay to use it, or if they would prefer you implement it yourself . 
The interviewer will most likely allow the use of an in-built function, or ask you to implement 
it as an exercise for later in the interview . If you use an in-built function, make sure you 
understand its time and space comple xity. 
Remember that interviewers are looking for team players, and this shows them you're consid­
erate of their preferences and can adapt your approach based on the requirements. 
~~ --------------- -- -------------- ------- --- --- ----- ---- --- ---- ----
Is Palindrome Valid I 23 
L ___ _ 
Largest Container 
You are given an array of numbers, each representing the height of a vertical line on a graph, 
A container can be ~rmed with any pair of these lines, along with the x-axis o'f the graph, 
Return the amount of water which the largest container can hold. 
Example: 
8 
7 
6 
5 
4 
3 
2 
l e _______ .__.,__.___._➔ 
e 1 2 3 4 s 
1 Input heights = (2, 7, 8, 3, 7~ 6] 
I Output: 24 
Intuition 
-
If we have two vertical lines, heights[i] and heights[j J, the amount of water that can be con• 
tained between these two lines ismin(heights[i], heights[j]) * (j - i), where j - i rep­
resents t/'le width of the container. We take the minimum height because filling water above this 
height would result in overflow. 
4 
3 
2 
1 
water 
(. 
0 1 2 
= min(4, 3)·(2 - 0) 
= 3 • 2 
= 6 
In other words, the area of the container depends on two things : 
• The width of the rectangle. 
• The height of the rectangle, as dictated by the shorter of the two lines. 
The brute force approach to this problem involves checking all pairs of lines, and returning the 
largest area found lietween each pair: 
def largest_container _brute_force (heights: List [ int J) -> int: 
n = len(heights) 
max_water = 0 
# Find the maximum amount of water stor ed between al 'I. pairs of 
# lines. 
for i in rang.e(n): 
for j in range(i + 1, n) : 
24 I Chapter 1. Two Pointers 
water= min(heights[i], heights[j]) * (j - i) 
max_water = max(max_water, water) 
return max_water 
Searching through all possible pairs of values takes O(n2) time, w here n denotes the length of the 
array. Let's look for a more efficient solution. 
We would like both the height and width to be as large as possible to have the largest container . 
It's not immediately obvious how to find the container with the largest height, as the heights of 
the lines iin the .array don't follow a clear pattern. However , we do know the container with the 
maximum width : the one starting at index O and ending at index n - 1. 
So, we could start by maximizing the width by setting a pointer at each end of the array. Then, we 
can gradually reduce t he width by moving these two pointers inward, hoping to find a container 
with a larger height that potentially yields a larger area. This suggests we can use the two-pointe r 
pattern to solve the problem. 
I 
Moving a pointer inward means shifting either the left pointer to the right, or the right pointer 
to the left, effectively narrowing the gap between them . 
Consider the following example: 
heights = [ 2 7 8 J 7 6 ] : 
8 
7 
6 
s 
4 
3 
2 
l 
8 
8 1 2 
The widest container can store an area of water equal to 10. Since this is the largest container 
we've found so far, let's set max_water to 10. 
8 
7 
6 
s ----·-------------------------
4 
! 
: water = min(2, 6) • (5 - 0) ,. 10 
3 : max_water = 10 
2 
1 
8 
0 1 2 3 4 5 
~ lri!h t ] 
How should we proceed? Moving either pointer inward yields a container with a shorter width. 
Largest Container I 25 
• 
This leaves height as the determining factor. In this _ case. the left line is shorter than the ~ight line, 
which means that the left line limits the water's height Therefore , ·to find a larger container, let's 
move the left pointer inward: 
8 
7 
6 
5 . 4 
3 
2 
: heights(left] < heights[right) 
: --+ left +• 1 
' ----- -------- ------ - - ---- ---- -
1 
e e 1 2 3 4 5 
ffi1D (rlh t) 
The ourrent container c.an hold 24 units of water. the largest amount so far. So,. let's update 
max_water to 24. Here, the right line is shorter, limiting the water's height. To find a larger con­
tainer, move the right pointerinward: 
8 
7 
6 
5 
4 
3 
.z 
1 
e 
8 1 
11!t 1 
2 3 4 5 
[rl1t) 
water= min(7~ 6)-(S - 1) = 24 
111ax_water = 24 
heights[left] > heights-[right] 
-+ right -= 1 
'--------- -- -----·- --- - --- - -----
After this, we encounter a situation where the height of the left and right lines are equal. In this 
situation, which pointer should we move inward? WeU, regardless of which one, the next container 
is guaranteed to store less water than the current one. let's try to understand why. 
Moving either pointer inward yields a container of shorter width , leaving height as the determining 
factor. However, regardless of which pointer we move inward, the other pointer remains at the 
same line. So, even if a pointer is moved to a taller line, the other pointer will restrict the height of 
the water, as we take the minimum of the two lines. 
Therefore, since we can't increase height by moving just one pointer , we can just move both point· 
ers inward: 
26 I Chapter 1. Two J>ointers 
--------------- ------ ---------
water= min{7, 7) -(4 - 1) = 21 
max_water = 24 
I 
8 
7 
6 
s 
4 
3 
2 
1 
0 
' heights[left] == heights[right] : 
~ left += 1 and right -= 1 
---------- ---- ----------------
0 1 2 3 4 S 
r }ft l [ri~t] 
Now, the right line is limiting the height of the water. So. we move the right pointer inward: 
8 ... 
7 ,-
6 ... 
5 ... 
4 ... 
3 ... 
l i-
2 ... I 
0 L-..l---'--L--.L....-L-..-----1.-i" 
1 2 3 4 5 0 
~[r!ht) 
water= min(8, 3) · (3 - 2) = 3 
max_water .. 24 
heights[left] > heights[right] 
-.+ right -= 1 
Finally, the left and right pointers meet. We can conclude our search here and return max_water: 
8 ... 
7 ... 
6 ... 
s ... 
4 ... 
3 
I 
: left == right ~ break : 
I I 
2 
~ I 1 
0 0 
, 
1 2 3 4 5 
~~ght) 
Based on the decisions taken in the example, we can summarize the logic: 
1. If the left line is smaller. move the left pointer inward. 
2. If the right line is smaller, move the right pointer inward. 
3. If both lines have the same height, move both pointers inward. 
Implementation 
Largest Container I 27 
def largest_container(heights: List[int]) -> int: 
max water• 0 
left, right• 0, len(heights) - 1 
while (left< right): 
# Calculate the water contained between the current pair of 
II lines. 
water. min(heights[left], heights[right]) • (right - left) 
max_water • max(max_water, water) 
# Move the pointers inward, always moving the pointer at the 
II shorter line. If both lines have the same height, move both 
# pointers inward. 
if (heights[left] < heights[right]): 
left+• 1 
elif (heights[left] > heights[right]): 
right -• 1 
else: 
left +2 1 
right -2 1 
return max_water 
Complexity Analysis 
Time complexlty: The time complexity of largest_container is O(n) because we perform ap­
proximately n iterations using the two-pointer technique. 
Space complexity: We only allocated a constant number of variables, so the space complexity is 
0(1). 
Test Cases 
In addition to the examples discussed throughout this explanation, below are some other examples 
to consider when testing your code. 
heights = [) 0 Tests an empty array. 
heights• [1] 0 Tests an array with just one element. 
heights: (0, 1, 0) 0 
Tests an array with no containers that can 
contain water. 
heights "' [3, 3, 3, 3) 9 Tests an array where all heights are the same. 
heights: (1, 2, 3) 2 Tests an array with strictly increasing heights. 
heights= (3, 2, 1) 2 Tests an array with strictly decreasing heights. 
28 I Chapter 1. Two Pointers 
II 
Hash Maps and Sets 
Introduction to Hash Maps and Sets 
Picture working in a grocery store. A customer asks for the price of a fruit If you just have a 
paper list of all the fruits, you would need to look through it to find the specific fruit, which can be 
time-consuming. However, by memorizing the list, you can know the prices of all fruits instantly, 
enabling you to promptly give the correct price to the customer. This is similar to how hashlnaps 
work, enabling quick access to information. 
Hash maps 
A hash map - also known as a hash table or dictionary, depending on the language - is a data 
structure that pairs keys with values. Let's illustrate this using the example of fruits and their prices: 
Fruit Price 
apple-------5,00 
bananas 4.50 
carrot 2.75 
Having a mental map of fruit prices is conceptually similar to being able to instantly access fruit 
prices using a hash map, where the fruit name is the key, and its price is the value. When we look 
up a price using the fruit's name as the key, the hash map will immediately return its price: 
hashmao 
apple 5.00 
bananas 4.50 
carrot 2.75 
key value 
Hash maps are incredibly efficient for lookups, insertions, and deletions, as they typically perform 
these operations in constant time: 0(1). They're one of the most versatile, widely-used data struc· 
tu res in computer science, used for tasks such as counting the frequency of elements, caching data, 
and more. 
Properties of hash maps 
• Data is stored in the form of key-value pairs. 
, Hash maps don't store duplicates. Every key in a hash map is unique, ensuring each value can 
I 29 
be distinctly identified and accessed. 
• Hash maps are unordered data structures, meaning keys are not stored in any specific order. 
Time complexity breakdown 
Below. n denotes the number of entries in the hash map. 
Operation Average case I Worst case i Description 
Insert , 0(1) I O(n) 
1 
Add a key-value pair to the hash map. 
Access I 0(1) O(n) Find or retrieve an element. 
Delete I 0(1) / O(n) Delete a key-value pair. 
In coding interviews, we generally consider hash map operations to have a fast average time corn­
plexlty of 0(1), as opposed to their worst-case complexities. This is based on the assumption that 
an efficient hash function minimizes collisions [1]. However, in the worst-case scenario where a 
poorly optimized hash function results in frequent collisions, the time complexity can deteriorate 
to O(n), necessitating a linear search through all entries. 
Hash sets 
Hash sets are a simpler form of hash maps. Instead of storing key-value pairs, tt,ey store only the 
keys. Using the grocery store analogy. a hash set is like having a mental checklist of fruits without 
their prices. It's useful for quickly checking the presence or absence of an item. like checking 
whether a particular fruit is in stock. 
When to use hash maps or sets 
Common use cases of hash maps include implementing dictionaries, counting frequencies, storing 
key-value pairs, and handling scenarios requiring quick lookups. 
Common use cases of hash sets include storing unique elements, marking elements as used or 
visited, and checking for duplicates. 
In the description of a problem, pay attention to keywords like "frequency", "unique•, "map•, "dic­
tionary•, or "fast lookup•, because these often indicate that hash maps or sets could be useful. 
Essential concepts for mastering hash maps and sets 
This chapter discusses the practical uses of hash maps and sets. For a more complete understand­
ing of how they work and why they're so efficient, please explore topics that go beyond the scope 
of this chapter, such as: 
• Hash functions: explore the intricacies of how keys are mapped to specific values in a hash 
table [2). 
• Collision and collision-handling techniques: understand methods like chaining, or open ad­
dressing for resolving hash collisions [1]. 
• Load factors and rehashing: these make it easier to understand how hash tables grow and 
change size [3). 
Real-world Example 
Web browser cache: Hash maps and sets are used everywhere in real-world systems. A classic 
example of hash maps in action is in caching systems within web browsers. When you visit a 
website, your browser stores data such as images, HTML, and CSS files in a cache so it can load 
30 I Chapter 2. Hash Maps and Sets 
much faster on future visits. 
Chapter Outline 
( Hash ttaps and Sets ) 
f 
' ·---- -------- ............................................................................... . 
' ' ' ' ~ * ,------- -------------- ... 
: Hash •ps : 
: - Pair Sum - Unsorted 
,------------------------, I I 
I Hash sets I 
: - Verify Sudoku Board : 
: - Geometric Sequence Triplets (BONUS PDF) - Zero Striping 
I I 
, ________________________________ , 
- Longest Chain of Consecutive 
Numbers (BONUS PDF) 
' I 
________________________ , 
</> 
I 
Practice t~ese -probl~;-on. o~r ~n~ine -code edit;r ·, 
~ bit.ly/run-code • • • > • • a • • • i • - - •• b • • • • • .. ,, -• 
To receive the bonus PDF, sign up for our Coding Interview Patterns newsletter by using the link 
below: 
I bitly/coding-patterns·pdf 
References 
(1) Hash collisions: https://en.wikipedia.org/wiki/Hash_collision 
[2] Hash functions: https://en.wikipedia.org/wiki/Hash_function 
[3] Load factor and rehashing: https://www.scaler.com/topics/data-structures/load-factor-and 
-rehashing/ 
Introduction to Hash Maps and Sets I 31 
-
Pair Sum - Unsorted 
Given an array of integers, return the indexes of any two numbers that add up to a target 
The order of the indexes in the result doesn't matter. If no pair is found, return an empty 
array. 
Example: 
I lnputnums = [-1, 3, 4, 2], target• 3 
) Output: [0, 2] 
Explanation: nums[0] + nums[2] ,. -1 + 4 • 3 
Constraints: 
• The same index cannot be used twice in the result 
Intuition 
A brute force approach is to iterate through every possible pair in the array to see if their sum is 
equal to the target. This is the same as the brute force solution described in the Pair Sum • Sorted 
problem, which has a time complexity of 0(11 2 ), where n is the length of the array. We could also 
sort the array and then perform the two-pointer algorithm used in Pair Sum - Sorted, which would 
take O(n log(n)) time due to sorting. Let's see if we can find an even faster solution. 
Complement 
We're asked to find a pair (x, y) such that x + y == target. In this equation, there are two 
unknowns: x and y. An important observation is that if we know one of these numbers, we can 
easily calculate what the other number should be. 
I 
For each number x in nums, we need to find another number y such that x + y = target, or in 
other words, y = target - x. We can call this number the complement of x. 
Keep in mind, we need to return the indexes of the pair of numbers, not the pair itself. So, we'll 
need a way to find a number's complement as well as its index. 
One way we could do this is to loop through the array to find each number's complement and 
corresponding index. But this takes O(n 2) time since we'd need to do a linear traversal to search 
for each number's complement Instead, we'd like an efficient way to determine the index of any 
number in the array without needing to search the array. Is there a data structure that can help 
with this? 
Hash map 
A hash map works great because we can store and look up values in 0(1) time. Each number and 
its index can be stored in the hash map as key-value pairs: 
hashmap 
-1 0 
[-1 3 4 2 ] 3 1 
~ 
4 2 0 1 2 3 
2 3 
num 1naex 
32 I Chapter 2. Hash Maps and Sets 
This allows us to retrieve the index of any number's complement efficiently. Notice that duplicate 
numbers don't need to be considered here since only one valid pair needs to be found. 
The most intuitive way to incorporate a hash map is to: 
1. In the first pass, populate the hash map with each number and its corresponding index. 
2. In the second pass, scan through the array to check if each number's complement exists in the 
hash map. If it does, we can return the indexes of that number and its complement. 
Below is the code snippet for this two-pass approach: 
def pair_sum_unsorted_two_pass(nums: List[int], 
target: int)-> List[int]: 
num_map = {} 
# First pass: Populate the hash map with each number and its 
# index. 
for i, num in enumerate(nums): 
num_map[num] = i 
# Second pass: Check for each number's complement in the hash map. 
for i, num in enumerate(nums): 
complement= target - num 
if complement in num_map and num_map[complement] I= i: 
return [i, num_map[complement]] 
return [) 
This algorithm requires two passes. Is it possible to do this in only one? A one-pass solution implies 
that we would need to populate the hash map while searching for complements. Is this possible? 
Consider the example below: 
[-1 
0 
3 
1 
4 
2 
2 ], target = 3 
3 
Start at index 0. Its complement would be 3 - (-1) = 4. Does our hash map have 4 in it? No, it's 
empty at the moment. So, let's add -1 and its index to the hash map: 
X 
t 
(-1 
0 
3 
1 
4 
2 
2 ] ----+ 
3 
hashmap 
num index 
- hashmap doesn't contain 
complement (4) 
1 - add (-1, 0) to hashmap 
I 
-l's , 
Next, let's look at index 1. Its complement (0) does not exist in the hash map. So, just add 3 and 
its index to the hash map: 
-----------------------X 
t 
hashmap - hashmap doesn't contain 3's I 
(-1 3 4 2 ] ----+ -1 0 complement (0) 
0 1 2 3 num index add (3, 1) to hashmap 
-----------------------
At index 2, we notice 4's complement (-1) exists in the hash map. This means we found a pair that 
sums to the target: 
Pair Sum • Unsorted I 33 
X hashmae 
) 
,- - - - - - - - - - - - - . 
[-1 J. ] -1 0 : - hashmap contains 4•5 : 
3 4 2 ~ 
3 1 , complement (-1) • e 1 2 3 ·- - - - - - - - - - - - - - - - - -· nu11 index 
Now. we can return the indexes of the two values. Fetch the index of 4 from the input array and 
the index of its complement from the hash map: 
)( hashma 
[-1 
J, 
] -1 3 4 2 ~ 
3 0 1 2 3 
nulll 
-- ·--- ·--
return 
Implementation 
def pair_sum_unsorted(nums: List[int], target: int) -> List[int]: 
hashmap .. {} 
for i, x in enumerate{nums): 
if target - x in hashmap: 
return [hashmap[target - x], i] 
hashmap[x]; i 
return[] 
Complexity Analysis 
Time complexity: The time complexity of pair _sum_unsorted is O(n) because we iterate through 
each element in the nums array once and perform constant-time hash map operations during each 
iteration. 
Space complexity: The space complexity is O(n) since the hash map can grow up ton in size. 
Interview Tip 
,------------------------------------------------------------------
Tip: Iterate through solutions. 
Don't always jump straight to the most optimal or clever solution, as this won't give the inter• 
viewer much insight into your problem-solving process. Consider multiple approaches, start• 
ing with the more straightforward ones, and gradually refine them. This way, you demonstrate 
your thought process and how you arrive at a more optimal solution. 
------------------------------------------------------------------' 
34 I Chapter 2. Hash Maps and Sets 
Verify Sudoku Board 
Given a partially completed 9x9 Sudoku board, determine if the current state of the board 
adheres to the rules of the game: 
• Each row and column must contain unique numbers between 1 and 9, or be empty 
(represented as 0). 
• Each of the nine 3x3 subgrids that compose the grid must contain unique numbers 
between 1 and 9, or be empty. 
Note: You are asked to determine whether the current state of the board is valid given 
these rules, not whether the board is solvable. 
Example: 
i 5 i 8 4 
: 1 : I 
-j·--;_.- _ _J_r_ 
: 5 2, ; 6 
\ Output: False 
Constraints: 
- -j •- l - ,. 
'. 
17:4 
-,---r·-
' ' 
• Assume each integer on the board falls in the range of (0, 9]. 
Intuition 
Our primary objective is to check every row, column, and each of the nine 3x3 subgrids, for any 
duplicate numbers. Let's first discuss the mechanism for finding duplicate elements, then look into 
how we can apply this to rows, columns, and subgrids. 
Checking for duplicates 
Let's start by figuring out how to check for duplicates on a single row of the board: 
Verify Sudoku Board I 35 
~~: 
is I s 
-~tt --·1-r-
--j ,- I 3 I 1 
1' ,2 SI ' 3 2 
i ... I - ' -
9-1 L 
¥of-
I I s 
ls1 61 i I 
--+ LI _1 ___ 2 __ s _, _ _;__-'i'--3---'-l _2_1 __, 
ft 
_ _l-¥ 
* 
1 
I - ' 
4 
I I s 2 ! ! 6 I 
A naive way to do this is to take each number in the row and search the row to see if that number 
appears again. Performing a linear search for each number would result in a time complexity of 
O(n2) to check all numbers in one row, which is quite time consuming. 
We can use a hash set to improve the time complexity. By using a hash set, we can keep track of 
which numbers were previously visited as we iterate through the row. When we encounter a new 
number, we can check if it's already in the set in 0(1) time. If it is, then it's a duplicate: 
(fl 
I 1 2 s i 3 I 2' -----------------. 
• hashset • {} 
,_ - - - - - - - - - - - - - - - -
lp 
I 1 2 s 3 2' : hashset • {1} 
·- - - - - - - - - - - - - - - - -
(fl 
1 2 5 ,3 2 
.~ - -- - - -
, hashset • {1, 2} 
'- -- - - - - - - - - - - - - - -
tp 
1 2 5 3 • 2 
,- - - - - - - - - - -- - - - - -, 
' hashset .. {1, 2, 5} 
·- - - - - - - - - - - - - - - - -
' --------
1 2 5 ' hashset • {1, 2, 5, 3} 1 
: --+ 2 already in hash set: duplicate : 
---------------------------
If we had a hash set for each of the 9 rows, we could keep track of duplicates in each row separately. 
We can do this for columns and subgrids as well, with one hash set for each column, and one hash 
set for each subgrid. The challenge here is determining which hash sets correspond to each cell's 
row, column, and subgrid, so we know which hash sets to reference: 
36 I Chapter 2. Hash Maps and Sets 
le-+ -....,,......---t-- ➔ which row/column/subgrid 
I I • is this cell 1n1 
i I -,-
· ---- --- --1-- -1---
- -- ·--•-•I--' - -!---
1 I 
' I ! 
So, let's discuss how we can identify a cell's row, column, or subgrid. 
Identifying rows and columns 
Identifying rows is straightforward because each row has an index. The same applies to columns. 
Therefore, we can create an array of 9 hash sets for each row, allowing us to access a row's hash 
set directly by its index. Similarly, we can set up an array of hash sets for each column. 
row_sets = [hashset(), hashset(), ... , hashset()J 
0 1 8 
col_sets = [hashset(), hashset(), 
0 1 
... , hashset()] 
8 
Identifying subgrids 
Subgrids pose an interesting challenge because we can't immediately identify which subgrid a cell 
belongs to, unlike the straightforward index-based identification for rows and columns. 
That said, as with rows and columns, there are still only 9 subgrids. If we visualize the subgrids, we 
can see them displayed in a 3x3 grid: 
0 1 2 3 4 5 6 7 8 
0 
' -- . -- . ----~ 
I 
1 
----- --.- - --,------
2 I 
4 
5 
6 
7 
8 
i 
-1 
- -- ; -·-- '. --
What we'd like is a way to index each of these subgrids as if indexing a 3x3 matrix. To do this, we 
require a method to convert the indexes ranging from Oto 8 to the corresponding adjusted indexes 
from Oto 2, as illustrated below: 
Verify Sudoku Board I 37 
• 
1 2 
/i"-.. 
e 1 2 
/j'\__ 
3 4 5 
./i"-. 
6 7 8 
e 
~1 
·~ 2 
Since we got these adjusted indexes from shrinking a 9x9 grid to a 3x3 grid - which is effectively 
dividing the number of rows and columns by 3 - we can get the new subgrid row and column 
indexes by dividing by 3 (using integer division), as well: 
0 1 2 
~lf 
+3 
=8 
3 4 S 
~lf 
+3 
•1 
6 7 8 
"\..l ✓ -
+3 
=2 
With these modified indexes. we can organize nine hash sets within a 3x3 table, one for each 
subgrid. Each cell in this table represents the corresponding subgrid in the above 3x3 represen· 
tation. So, we can access the hash set of a subgrid at any cell by using our adjusted indexes (i.e., 
subgrid_sets [ r / / 3] [ c / / 3]) (the / / operator performs integer division). 
One-pass Sudoku verification 
We now have everything needed for a one-pass solution. We can start by initializing hash sets, 9 
for each row, 9 for each column. and 9 for each subgrid, using a 3x3 array. 
As we iterate through each cell in the grid. we check if a previously encountered number already 
exists in the current row, column, or subgrid, by querying the appropriate hash sets: 
• If the number is in any of these hash sets, return false. 
• Otherwise, add it to the corresponding row, column, and subgrid hash sets. 
This process helps us keep track of numbers in each row, column, and subgrid. If we successfully 
iterate through the board without encountering any duplicates, it indicates the Sudoku board is 
valid. Therefore. we can return true. 
Implementation 
def verify_sudoku_board(board: List[List[int]]) -> bool: 
# Create hash sets for each row, column, and subgrid to keep 
# track of numbers previously seen on any given row, column, or 
# subgrid. 
row_sets = [set() for_ in range(9)] 
column_sets = [set() for in range(9)] 
38 I Chapter 2. Hash Maps and Sets 
► 
subgrid_sets = [[set() for in range{3)] for_ in range{3)] 
for r in range(9): 
for c in range(9): 
num • board[r][c) 
if num == 0: 
continue 
# Check if 'num' has been seen in the current row, 
# column, or subgrid. 
if num in row_sets[r]: 
return False 
if num in column_sets[c): 
return False 
if num in subgrid_sets[r // 3)[c // 3]: 
return False 
# If we passed the above checks, mark this value as seen 
# by adding it to its corresponding hash sets. 
row_sets[r].add(num) 
column_sets[c].add(num) 
subgrid_sets[r // 3][c // 3).add{num) 
return True 
Complexity Analysis 
In this problem, the length of the board is fixed at 9, effectively reducing all approaches to a time 
and space complexity of 0(1). However, to better understand the efficiency of our algorithm in a 
broader context, let's use n to denote the board's length, allowing us to evaluate the algorithm's 
performance against arbitrary board sizes. 
Time complexity: The time complexity of verify_sudoku_board is O(n2) because we iterate 
through each cell in the board once, and perform constant-time hash set operations. 
Space complexity: The space complexity is O(n2) due to the row_sets, column_sets, and 
subgrid_sets arrays. Each array contains n hash sets, and each hash set is capable of growing to 
a size of n. 
Verify Sudoku Board I 39 
Zero Striping 
For each zero in an m x n matrix. set its entire row and column to zero in place. 
Example: 
e 
e 1 2 
6 e 
2 11 12 
3 16 17 
4 
3 4 5 
8 9 10 
13 14 15 
18 19 e 
Intuition - Hash Sets 
► 
9 1 2 3 4 
9 1 0 3 4 e 
1 e 0 0 0 e 
2 11 0 13 14 0 
3 0 0 0 0 0 
A brute-force solution involves recording the positions of all Os initially in the matrix and, for each 
of these Os, iterating over their row and column to set them to zero. However, imagine an input 
array that's filled with many zeros. In the worst case, iterating over every row and column for each 
zero will take O(m • n • (m + n)), where m • n denotes the number of Os, and (m + n) represents the 
total number of cells in a row and column combined. This approach is quite inefficient, so let's look 
for a better solution. 
Imagine any cell in the matrix. After the matrix is transformed. this cell will either retain its original 
value, or become zero. Is there a way to tell if a cell is going to become zero? 
I 
The key observation is that If a cell is in a row or column containing a zero, that cell will become 
zero. 
We could search a cell's row and column to check if they contain a zero. meaning each search would 
take O(_m + n) time. But it would be more efficient if we had a way to check this in constant time 
and this is where hash sets would be useful. If we create two hash sets - one to track all the ro~ 
containing a zero and another to track all the columns containing a zero - we can determine if a 
specific cell's row or column contains a zero in 0(1) time. 
With these hash sets created, the next step is to populate them. As we iterate through the matrix, 
when encountering a cell containing zero, we: 
• Add its row index to the row hash set (zero_rows). 
• Add its column index to the column hash set (zero_cols). 
40 I Chapter 2. Hash Maps and Sets 
~ 'i 
0 1 2 3 4 
0 1 2 3 4 5 
o-+t 6 0 8 9 10 ' - - - -, , O zero_rows • {1, 3} , 
11 12 13 14 15 :_a zero_cols • {1, 4}_: 
0-+3 16 17 18 19 0 
Next, we identify the cells whose row or column indexes are present in the respective hash sets, 
and change their values to zero. Let's look at how this works with a few examples: 
e 2 3 4 
e 1 2 3 4 5 
6 0 8 9 10 
11 12 13 14 15 
16 17 18 19 0 
0 2 4 
e 1 2 3 4 5 
1 6 0 8 9 10 
2 11 12 13 14 15 
3 16 17 18 19 0 
9 2 3 4 
e 1 2 3 4 5 
6 0 8 9 10 
11 12 13 14 15 
16 17 18 19 0 
zero_rows = {1, 3} 
zero_cols = {1, 4} 
' ' ---+ : cell(l, 2): : 
1 row 1 is in zero_rows , 
1 --+set toe 
~----------------
zero_rows = {1, 3} 
zero_cols = {1, 4} 
----------------- ' -+ : cell(2, 4}: : 
, col 4 is in zero_cols , 
, --+set to 0 ' 
zero_rows = {1, 3} 
zero_cols = {1, 4} 
e 
2 
e 
2 
0 
1 
6 
11 
16 
0 
.1 
6 
11 
16 
1 2 
2 3 
0 0 
12 13 
17 18 
2 
2 3 
0 8 
12 13 
17 18 
---------------------------------' , cell(2, 2}: 
: neither row 2 or col 2 are in the hash sets : 
, ---+ don't set to 0 
·---------------------------------
This provides a general strategy: 
3 4 
4 5 
9 10 
14 15 
19 0 
4 
4 5 
9 10 
14 0 
19 0 
1. In one pass of the matrix, identify each cell containing a zero and add its row and column 
indexes to the zero_rows and zero_cols hash sets, respectively. 
2. In a second pass, set any cell to zero if its row index is in zero_rows or its column index is in 
zero_cols. 
Implementation - Hash Sets 
Zero Striping I 41 
def zero_striping_hash_sets(matrix: List[List[int])) -> None: 
if not matrix or not matrix[0]: 
return 
m, n • len(matrix), len(matrix[0)} 
zero_rows, zero_cols s set(), set() 
# Pass 1: Traverse through the matrix to identify the rows and 
# columns containing zeros and store their indexes in the 
# appropriate hash sets. 
for r in range(m): 
for c in range(n): 
if matrix[r][c] ss 0: 
zero_rows.add(r) 
zero_cols.add(c} 
# Pass 2: Set any cell in the matrix to zero if its row index is 
# in 'zero_rows' or its column index is in 'zero_cols '. 
for r in range(m): 
for c in range(n): 
if r in zero_rows or c in zero_cols: 
matrix[r][c] s 0 
Complexity Analysis 
Time complexity: The time complexity of zero_striping_hash_sets is O(m • n) because we per• 
form two passes over the matrix and perform constant-time operations in each pass. 
Space complexity: The space complexity is O(m + n) due to the growth of the hash sets used to 
track zeros: one hash set scales with the number of rows, and the other scales with the number of 
columns. In the worst case, every row and column has a zero. 
Intuition - In-place Zero Tracking 
The previous solution was time efficient mainly due to the use of hash sets. However, this came at 
the cost of extra space used to store the hash set values. Is there an alternate way to keep track 
of which rows and columns contain a zero? 
A key observation is that if a row or column contains a zero, all the cells in that row or column will 
be eventually replaced by zero. Therefore, there's no need to preserve the values in these rows or 
columns. 
A strategy we can try is to use the first row and column (row O and column 0) as markers to track 
which rows and columns contain zeros. 
To understand how this would work, consider the example below. For rows, we can use the first 
column to mark the rows that contain a zero. Specifically, this means if any cell in a row is zero, 
we set the corresponding cell in the first column to zero. This zero in the first column serves as a 
marker to indicate the entire row should eventually be set to zeros. 
42 I Chapter 2. Hash Maps and Sets 
• 1 
1 2 3 
6 0 8 
11 12 13 
16 17 18 
4 
9 
14 
19 
4 
5 
10 
15 
0 
use the first column to mark 
rows that have zeros 
e 
1 
e 4 
1 2 3 4 5 
0+ ..,.9 8 9 10 
11 12 13 14 15 
0 . - . - - - 0 -- --
Similarly to how we marked rows, we can mark columns containing zeros using the first row: 
0 1 2 
• 1 2 3 
6 0 8 
11 12 13 
16 17 18 
4 
9 
14 
19 
4 
5 
10 
15 
0 
use the first row to mark 
columns that have zeros 
e 
e 1 4 
1 ! 
3 4 0 
I 
6 0 8 9 Ja 
11 12 13 14 1'.:> 
16 17 18 19 0 
To set markers for the first row and first column, we can begin searching the rest of the matrix, 
excluding the first row and first column, for any zero-valued cells_ Let's refer to this part of the 
matrix as the 'submatrix: When we find a zero, we set the corresponding cell in the first row and 
column to zero. Scanning every cell in the submatrix for zeros allows us to set markers in the first 
row and first column: 
e 1 2 3 4 
e 1 ! 3 4 0 
1 
I 
0+ ...,,0 8 9 J~ 
2 11 12 13 14 J~ 
3 0~ ·- . - . - 0 .. ~~ 
--· 
Now, we should start converting cells in the submatrix to zeros based on their corresponding mark· 
ers. We can assess any cell in the submatrix by checking: 
• Whether its corresponding marker in the first column is zero. 
• Whether its corresponding marker in the first row is zero. 
If either of these conditions are met, we should set that cell's value to zero, as shown below: 
Zero Striping I 43 
------------------~ 
8 
e 1 e 3 
e .. 
I 
t-.'?_.l.s 
2 11 12 13 
e 17 18 
I 
j 
4 
9 
14 
19 
4 
/e 
10 
15 
0 
--------------- I 
cell(l, 2): 
, The corresponding marker , 
: at the first column is e : 
, --+ set to e , 
·-------------------, 
0 4 
0 1 e 3 4 
• 
I 
l e 0 I 0 9 18 
2 11 12 13 14 15 ,-
-
3 e 17 18 19 e 
-
To update this submatrix, we can iterate from the second row and column and update cell values 
based on the logic we just mentioned: 
0 0 1 2 3 4 
e 1 0 0 1 0 3 4 0 
1 e e 
! 
l 0 e e e e 
2 11 12 - 2 11 e 13 14 0 
3 e 17 r 
I 
3 0 0 e 0 0 
Handling zeros in the first row and column 
After completing the previous step, there's just one issue to address. What if the first row or column 
originally had a zero, like in the example below? 
e 1 2 ] 4 
e 1 3 3 0 5 
6 0 8 9 10 
2 11 12 13 14 15 
16 17 18 19 0 
Here, we can't distinguish which zero in the first row was originally present, or resulted from being 
used as a marker. This means we won't know if the first row should be zeroed: 
e 2 4 
e 1 ! 3 0 0 
"' I 
can't tell which zero is a 
_. marker or was originally there 
l 6 0 8 9 ]~ 
11 12 13 14 l t> 
16 17 18 19 0 
The remedy for this is to flag whether a zero exists In the first row or first column before using 
them as markers. 
44 I Chapter 2. Hash Maps and Sets 
0 1 
0 1 0 3 0 
1 6 0 8 9 
2 11 12 13 14 
16 17 18 19 
4 
-
10 
15 
0 
-
I --------------- . 
I first_row_has_zero • 
I 
I 
I 
first_col_has_zero • 
True 
I 
False , 
I 
-----------------
once we've filled the first row and column with markers, as shown in matrix X below, and set the 
appropriate cell values in the submatrix to zero, as shown in matrix Y, we then evaluate the first 
row and column separately. The first row was initially marked as containing a zero, so we convert 
all cells in the fl rst row to zero (matrix Z). The first column was not flagged for having a zero initially, 
so it remains unaltered at this step: 
• 
4 0 4 4 
'•"~ 
e l e . 3 ® e 1 e 3 @ e ~;.JL •T•- "...!J 
I 
9 13 1 e• f.-0 8 e e e e e e 0 0 0 0 
2 11 12 13 14 1~ 11 e 13 e e 11 0 13 0 0 
.- -- I 
e " - . e e e e e e 0 0 0 0 
X y z 
In-place zero-marking strategy 
Let's summarize the above approach into the following steps: 
1. Use a flag to indicate if the first row initially contains any zero. 
2. Use a flag to indicate if the ftrst column initially contains any zero. 
3. Traverse the submatrix, setting zeros in the first row and column to serve as markers for rows 
and columns that contain zeros. 
4. Apply zeros based on markers: iterate through the submatrix that starts from the second row 
and second column. For each cell, check if its corresponding marker in the first row or column 
is marked with a zero. If so, set that element to zero. 
s. If the first row was initially marked as containing a zero, set all elements in the first row to zero. 
6. If the first column was initially marked as having a zero, set all elements in the first column to 
zero. 
Implementation - In-place Zero Tracking 
def zero_striping(matrix: List[List[int]]) -> None: 
if not matrix or not matrix[0]: 
return 
m, n = len(matrix), len(matrix[0]) 
# Check if the first row initially contains a zero. 
first_row_has_zero = False 
for c in range(n): 
if matrix[0][c] == 0: 
first_row_has_zero = True 
break 
Zero Striping I 45 
# Check if the first column initially contains a zero. 
first_col_has_zero • False 
for r in range(m): 
if matrix[r][0] •• 0: 
first_col_has_zero • True 
break 
# Use the first row and column as markers. If an element in the 
II submatrix is zero, mark its corresponding row and column in the 
# first row and column as 0. 
for r in range(l, m): 
for c in range(l, n): 
if matrix[r][c] == 0: 
matrix[0)[c] = 0 
matrix[r)[0] = 0 
# Update the submatrix using the markers in the first row and 
# column. 
for r in range(l, m): 
for c in range(l, n): 
if matrix[0][c] == 0 or matrix[r][0] •= 0: 
matrix[r][c] • 0 
# If the first row had a zero initially, set all elements in the 
# first row to zero. 
if first_row_has_zero: 
for c in range(n): 
matrix[0)[c] = 0 
fl If the first column had a zero initially, set all elements in 
fl the first column to zero. 
if first_col_has_zero: 
for r in range(m): 
matrix[r](0) = 0 
Complexity Analysis 
Time complexity: The time complexity of zero_striping is O(m · n). Here's why: 
• Checking the first row for zeros takes O(m) time, and checking the first column takes O(n) 
time. 
• Then, we perform two passes of the entire matrix. one to mark Os and another to update the 
matrix based on those markers. Each pass takes O(m · n) time. 
• Finally, we iterate through the first row and first column up to once each, which takes 0(111) 
and O(n) time, respectively. 
Therefore, the overall time complexity is O(m) + O(n) + O(m · n) = O(m · n). 
Space complexity: The space complexity is 0(1) because we use the first row and column as mark­
ers to track which rows and columns contain zeros, instead of using auxiliary data structures. 
46 I Chapter 2. Hash Maps and Sets 
II 
Linked Lists 
Introduction to Linked Lists 
A linked list is a data structure consisting of a sequence of nodes, where each node is linked to the 
next. A node in a linked list has two main components: the data it stores (val) and a reference to 
the next node (next) in the sequence: 
We define a node using the ListNode class, as below: 
class ListNode: 
def _init_(self, val: int, next: ListNode): 
self.val= val 
self.next= next 
Singly linked list 
The simplest form of a linked list is a singly linked list, where each node points to the next node 
in the linked list, and the last node points to nothing (null), indicating the end of the linked list 
The start of the linked list is called the 'head; which is generally the only node we initially have 
immediate access to: 
~ 
~~~~© 
To access the other nodes in a linked list, we would need to traverse it starting at the head. 
---- ---- ---- ---- ~ ., 'J , 'J .,. ... J ,,, 'J 
~(~)next)~© 
Singly linked lists can be used to store a collection of data. One of their main benefits lies in their 
dynamic sizing capability, since they can grow or shrink in size flexibly, unlike arrays which are 
fixed in size. Additionally, singly linked lists excel in scenarios requiring frequent insertions and 
deletions, as these operations can be performed more efficiently than in arrays, which need to 
shift elements to perform insertion or deletion. 
I 47 
example - insert node 3 between nodes 2 and 4: 
0 
~~~© 
t 
The efficiency of these operations comes at the cost of the Inability to perform random access, as 
nodes can't be accessed by indexes like in an array. This trade-off may be acceptable in many use 
cases where the benefits of dynamic sizing and the efficiency of insertion/deletion outweigh the 
main performance benefits of random access. 
Doubly linked list 
A doubly linked list is an extended version of the linked list where each node contains two refer· 
ences: one to the next node (next), and one to the previous node (prev). In most implementations, 
doubly linked lists have immediate access to both the head node and the tail node. 
[hr) ~ 
next next next next 
~~l"i"~~~Is' 
\:,/~~~~ 
A big advantage of doubly linked list is that it allows for bidirectional traversal. Additionally, delet­
ing nodes in a doubly linked list is generally more straightforward because we have references to 
both the next and previous nodes: 
[hr) ~ 
next next next next 
r.:\~fi'i~/j'\~/4'~'5' 
\:,/~~~~ 
.t ~ 
XY. ©¢0 /-X prev 
prev 
Pointer Manipulation 
Many l!nked list interview problems require traversing or restructuring a linked list Understanding 
and being proficient at pointer manipulation is essential to solving these problems. A useful tip is 
to visualize pointers as arrows that point from one node to another, and observe how these arrows 
should be moved to reflect the structural change. For example, this is how we would visualize a 
node insertion: 
48 I Chapter 3. Linked Lists 
► 
insert new node: 
(newfde) 
0 
add a\row 0) add_.. arrow 
····:, , •.•• • 
~0-')$-/~0 
·····•remove this arrow 
Real-world Example 
Music Playlist Music player applications often use linked lists to implement playlists, particularly 
doubly linked lists, where each song node links to the next and previous songs. This structure 
enables efficient addition, removal, and reordering of songs because only the pointers between 
nodes need to be updated, rather than moving the song data in memory. 
Chapter Outline 
( Linked Lists) 
' .................................................................... . ' ' I : I 
V : ~ 
,------- ' ,----------------, 
I I I I 
, Traversa'\. : , : Doub\.y Linked List : 
: - Linked List Intersection , , , - LR\J Cache , 
: - Palindrome Linked List (BONUS PDF) : : ', ________________ ,' 
I I , _____________________________ , : 
' -:, 
,-------------------------------------, I I 
Restructuring 
- Linked List Reversal 
- Remove the Kth Last Node From a Linked List 
- Ftatten a 11ulti-Level Linked List (BONUS PDF) 
I I , _____________________________________ , 
</> 
I 
·;ractice thes~ p~~b;~s ~n o~; --~nl~n~ ~~e ·e;~~or ~; 
--+ bit .ly/run-code I 
. '. - .... ·- .. -. . ...~.!..~-_!..~ 
To receive the bonus PDF, sign up for our Coding Interview Patterns newsletter by using the link 
below: 
I bit.ly/coding-patterns·pdf 
Introduction to linked Lists I 49 
Linked List Reversal 
Reverse a singly linked list 
Example: 
Intuition - Iterative 
A naive strategy is to store the values of the linked list in an array and reconstruct the linked list 
by traversing the array in reverse order. However, this solution does not reverse the original linked 
list; it just creates a new one. Could we try performing the reversal in place? 
Let's think about the problem in terms of pointer manipulation. The key observation here is that if 
we "flip" the direction of the pointers, we're effectively reversing the linked list 
reversed: -~~ 
~1- -- 0 
Now, we just need to figure out how to perform this pointer manipulation. Consider the example 
below: 
~ 
To reverse the direction of all pointers, we iterate through the nodes one by one. In this process, 
we need access to the current node (curr _node) and the previous node (prev_node) to adjust the 
current node's next pointer to the previous node. Note that prev _node will initially point at nul 
since the first node has no previous node: 
-------------------, I 
: curr_node.next • prev_node ; 
-------------------
[ prevtode] [ curyode) 
null~ X 0-----+G) 
To reverse the next pointer, we'll need a way to shift the curr _node and prev _node pointers one 
50 f Chapter 3. Linked Lists 
node over. To shift prev_node, we can set it to the position of curr node. However, we can't 
move curr _node to node 2 because we lost our reference to node 2: -
,,-- --'..J ,,-- ---..J 
(i>r~v!@ J I curyod• J x 
null+-@~@ 
no reference to node 2 
This suggests we should have preserved a reference to node 2 before reversing the curr _node. 
This can be done by creating a variable next_node and setting it to curr _node. next. Let's assume 
we did this. Now, we can advance prev_node and curr _node forward by one: 
null 0 
I I 
, prev_node • curr_node , 
1 curr node • next node 1 
. ___ - _______ - ___ , 
Note, we don't need to shift next_node, as it can be set by curr _node. next in the next iteration. 
We can summarize this logic in three steps. At each node in the linked list: 
1) Save a reference to the next node (next_node = curr _node. next). 
2) Change the current node's next pointer to link to the previous node (curr _node. next = 
prev _node). 
3) Move both prev _node and curr _node forward by one (prev _node = curr _node, curr _node 
= next_node). 
Let's repeat these steps for the rest of the linked list: 
I I 
0 
1 1) next_node • curr_node.next 1 
:_2) _curr_node.next = prev_node_: 
(P'"t'•) " de (,1
3
_node) 
null 1 
null 
I 
, 3) prev_node • curr_node 
curr_node • next_node 
Linked List Reversal I 51 
curr- _node 
-,J 
null 3 
-
T
urrnode 
I -- - -l 
, 1) next node • curr node. next , 
nul 1 3 : 2) curr :node. next • -prev _node : 
---------------------
p,ev _node curr node I nert!noc1" 1 
null 1 2 null 
prev_node e ( nextlnode) 
null 1 2 null 
[ curr _ node ) 
. -"-J J. 
null~ null 
,-------- ' 
1 3) prev_node • curr _node , 
1 curr _node • next_node : 
~-----------------
We can stop the reversal when curr _node becomes null, indicating there are no more nodes to 
reverse. 
The final step is to return the head of the reversed linked list, which is pointed to by prev_node 
once curr _node becomes null. 
Implementation - Iterative 
def linked_list_reversal(head: ListNode) -> ListNode: 
curr_node, prev_node = head, None 
# Reverse the direction of each node's pointer until 'curr_node' 
# is null. 
while curr_node: 
next_node = curr_node.next 
curr_node.next = prev_node 
prev_node = curr_node 
curr_node = next_node 
# 'prev_node' will be pointing at the head of the reversed linked 
# list. 
return prev_node 
Complexity Analysis 
Time complexity: The time complexity of linked_list_reversal is O(n), where n denotes the 
length of the linked list This is because we perform constant-time pointer manipulation at each 
node of the linked list. 
Space complexity: The space complexity is 0(1). 
52 I Chapter 3. Linked Lists 
Intuition - Recursive 
sometimes, the interviewer may want the problem solved using recursion. Let's see what a recur­
sive solution to this problem would look like. 
In a recursive solution, the problem is solved by solving smaller Instances of the same prob­
lem. To solve these smaller subproblems, we would need to use the linked list reversal function 
(linked_list_reversal) in its own implementation. The process of solving smaller problems us­
ing recursive calls continues until the smallest version of the problem is solved. 
The smallest version of this problem involves reversing a linked list of size O or 1. These are linked 
lists which are inherently the same as their reverse. So, these can be our base cases. 
With this in mind, let's try crafting the logic of the recursive function using the example below: 
Think about which subproblem we should solve. To reverse the entire linked list, we can use our 
linked_list_reversal function to reverse the sublist after the current node. This way, we only 
need to focus on reversing the pointer of the current node. Let's see how this works. 
As mentioned, let's first recursively call linked_list_reversal on the sublist starting at head.next. 
Let's assume this recursive call reverses this sublist and returns its head as intended. 
I 
When designing a recursiv: functi~n, assume a_ny recursive call to that function will behave as 
intended, even if the function hasn t been f
1
ully implemented. 
*(D-->0--© I 
- - -. - - - - - - - - - - - - - - - - - - - - - - - - -, 
; new head • linked list ·reversal(head.next) , . ___ -:_ ________ - -- - _____________ , 
Next, the tail of the reversed sublist (node 2) needs to point to node 1. We can reference node 2 
using head, next. So, all we need to do is set head. next. next to head as illustrated below: 
Linked List Reversal I 53 
r~~-------------------
---------------' ' , head. next. next • head • 
I I 
---------------
The linked list is almost fully reversed now. but we still have node 1 pointing to node 2. To remove 
this link, just set head. next to null. Then, we can return new_head, which is the head of the 
reversed list: 
f I 
, head.next • null • 
,_ - - - - - - - - - - -. 
,- I 
, return new head 1 
I - I 
Implementation - Recursive 
def linked_list_reversal_recursive(head: ListNode} -> ListNode: 
# Base cases. 
if (not head) or (not head.next): 
return head 
# Recursively reverse the sublist starting from the next node. 
new_head = linked_list_reversal_recursive(head.next) 
# Connect the reversed linked list to the head node to fully 
# reverse the entire linked list. 
head.next.next= head 
head.next= None 
return new_head 
Complexity Analysis 
Time complexity: The time complexity of the recursive approach is O{n) because it involves a single 
recursive traversal through the linked list. visiting each node exactly once. 
Space complexity: The space complexity is O(n) due to the stack space taken up by the recursive 
call stack, which can grown levels deep because n recursive calls are made. 
54 I Chapter 3. Linked Lists 
Interview Tip 
------------------------------------------------------------------, 
Tip: Visualize pointer manipulations. 
I 
¢: 
Often, it can be tricky to figure out exactly what to do when dealing with linked list manipula· 
tion. Drawing pointers as arrows between nodes can be quite helpful. By observing how these 
arrows should be reoriented to represent changes in the linked list's structure, we can deduce 
the necessary pointer manipulation logic. This approach also helps identify which nodes we : 
need references to when making these changes. : 
'------------------------------------------------------------------
, 
Linked List Reversal I 55 
Remove the Kth Last Node From a Linked List 
Return the head of a singly linked list after removing the kth node from the end of it. 
Example: 
k • 2 
k"' last 
-----~3 
Constraints: 
• The linked list contains at least one node. 
Intuition 
We can divide this problem into two objectives: 
1. Find the position of the kth last node. 
2. Remove this node. 
let's first understand how node removal works. Consider the example below, where we need to 
remove node b. To do this, we need access to the node preceding it (node a), so we can redirect the 
pointer of node a to skip over node b. This ensures node b is no longer reachable through linked 
list traversal: 
-------------------
' I 
, prev.next • prev.next.next, 
'------------------ -· 
This indicates we need to find the node directly before the kth last node in order to remove it. 
A naive solution to this problem is to first obtain the length of the linked list (n) by traversing it 
Then, use this length to determine the number of steps required to arrive at the node before the 
kth last node, which is just n - k - 1 steps. This solution involves two for-loops, but is there a 
cleaner way to approach this problem? 
The challenge with navigating a singly linked list in a single for-loop is that as we traverse, it's hard 
to tell how far we are from the final node. The only way we'd know this is when we reach the final 
node itself, since its next node is null. How can we make use of this information? 
Consider using two pointers instead of one. Could we create a scenario where, by the time one 
pointer reaches the end of the linked list, another pointer is positioned before the kth last node? 
Let's explore this logic using the following example: 
56 I Chapter 3. Linked Lists 
We denote the first pointer as leader and the pointer that follows it as trailer. When the leader 
pointer reaches the last node of the linked list, we want the trailer pointer to end up at node 4 
(the node right before the kth last node) to prepare for deletion. In other words, the leader should 
be k nodes in front of the trailer when the leader reaches the last node. 
To achieve this, we can start by advancing the leader pointer through the linked list for k steps. 
When the leader pointer is k nodes ahead of the trailer, we can advance both pointers together 
until the leader reaches the last node. This process will be explained in more detail soon. 
However, there's an important edge case to consider first what if the head itself is the node we 
need to remove? In this case, there's no node before the head, so we cannot perform the removal, 
as mentioned earlier. To circumvent this, we can create a dummy node, place it before the head 
node, and start our traversal from there. 
Let's now try incorporating our strategy into the example. 
First, advance the leader pointer k (2) times so it's k nodes ahead of the trailer pointer: 
,,, -, 
1 
head 
k = 2 
With the leader k nodes ahead, we can move both the trailer and leader pointers until the leader 
reaches the last node: 
Remove the Kth last Node From a Linked List I 57 
With the trailer pointer at the ideal position, we can remove node 7: 
I I 
, trailer. next • trailer. next. next , 
'----------------------~' 
After this removal, we just return dunmy. next, which points at the head of the modified linked lisl 
Implementation 
def remove_kth_last_node(head: ListNode, k: int) -> ListNode: 
# A dummy node to ensure there's a node before 'head' in case we 
# need to remove the head node. 
dummy= ListNode(-1) 
dummy.next= head 
trailer= leader= dummy 
# Advance 'leader' k steps ahead. 
for_ in range(k): 
leader= leader.next 
# If k is larger than the length of the linked list, no node 
# needs to be removed. 
if not leader: 
return head 
# Move 'leader' to the end of the linked list, keeping 'trailer' 
# k nodes behind. 
while leader.next: 
leader= leader.next 
trailer= trailer.next 
# Remove the kth node from the end. 
trailer.next= trailer.next.next 
return dummy.next 
58 I Chapter 3. Linked lists 
-
Complexity Analysis 
Time complexity: The time complexity of remove_kth_last_node is O(n). This is because the 
algorithm first traverses at most n nodes of the linked list, and then two pointers traverse the 
linked list at most once each. 
Space complexity: The space complexity is 0(1). 
Remove the Kth Last Node From a Linked List I 59 
Linked List Intersection 
Return the node where two singly linked lists intersect If the linked lists don't intersect, 
return null. 
Example: 
0 
I Output: Node 8 
Intuition 
Let's first understand what an intersection between two linked lists is. 
I 
An intersection occurs when two linked lists converge at a shared node and, from that point 
onwards, share all subsequent nodes. 
Note, this intersection has nothing to do with the values of the nodes. 
A naive approach is to use a hash set We can traverse the first linked list once and store each 
node in a hash set Next. we traverse the second linked list until we find the first node that exists 
in the hash set, signifying the intersection point since it's the first node shared between the two 
linked lists. This approach solves the problem linearly, but can we find a solution that uses constant 
space? 
Consider the following example: 
Treating these as two separate linked lists can get confusing with the above visualization. Instead, 
let's visualize the input as two linked lists to help us think about the problem more clearly. Note that 
the tail nodes are still shared between the two linked lists, we're just visualizing them separately: 
same tail nodes 
60 I Chapter 3. Linked Lists 
1 
Notice that this problem is easier to solve if the two linked lists are of equal length. This is because 
the intersection node can be found at the same position from the heads of both linked lists. So, 
we're guaranteed to reach the intersection node at the same time. 
~-. 
head_A ~ 
~--- ,.-, ,.-, II y,... ..J,- .. , "..J., .... , -..,,,-.. ,-... ,- .. 
{ :~ ~ :~ • ~: . :----➔• . ) 
he'a-cf _B ... _... ..._... ..._, ... _... ... .... 
Could we somehow replicate this behavior when dealing with linked lists of varying lengths? The 
key observation is that, while two linked lists 'list A' and 'list B' may have different lengths, 'list A 
➔ list B' has the same length as 'list B ➔ list A' (where' ➔' represents the connection of two linked 
lists). Conveniently, these combined linked lists also share the same tail nodes: 
A 8 
... -... ...-.. ...-.. : . i---+: . :-----+: . ) .. _.. ..._, ... _ ... 
8 A 
We've now set up a scenario where we have two combined linked lists of the same length, which 
share the same tail nodes. By traversing these combined linked lists, we'll eventually reach the 
intersection node simultaneously on both linked lists (if one exists). 
To do this, we can traverse both combined linked lists with two pointers, and stop once the nodes 
at both pointers are the same. This node would be the intersection node: 
~-, 
~4 
head_A 
, , - '...t.- ... ,.,,. - '.J,,- ... ,,,, - '~ .. -... ..-... ,- .. 
: r-+: }-~: . }----+{ • ~ • ) 
hea-d_B --- __ , __ , ---
11 ~ retum ptr A : 
'------- - _, 
If no intersection exists, both pointers will end up stopping at null nodes: 
Linked List Intersection I 61 
---, 
Traversing combined linked lists 
An important observation is that to traverse through 'list A ➔ list B', we don't actually need to 
connect these two linked lists together. Instead, we can traverse 'list A' and, upon reaching its end. 
continue by traversing 'list B': 
traverse list A ~ list a: 
1. traverse list A 
2. traverse list B 
.... -.... ,-, .... -, .... - .... 
,- .. , .,J,- .... , "-J,- ... , '..J,- ... , ~,- .. 
( }-+{ ~ . )--+: . )--~-: . ) 
he~-d_B •-• •-• •-• •-• 
This technique allows us to traverse the entire sequence of both linked lists as if they were con• 
nected. 
Implementation 
def linked_list_intersection(head_A: ListNode, 
head_B: ListNode) -> ListNode: 
ptr_A, ptr_B = head_A, head_B 
# Traverse through list A with 'ptr_A' and list B with 'ptr_B' 
# until they meet. 
while ptr_A I= ptr_B: 
# Traverse list A -> list B by first traversing 'ptr_A' and 
# then, upon reaching the end of list A, continue the 
# traversal from the head of list B. 
ptr_A = ptr_A.next if ptr_A else head_B 
# Simultaneously, traverse list B -> list A. 
ptr_B • ptr_B.next if ptr_B else head_A 
# At this point, 'ptr_A' and 'ptr_B' either point to the 
# intersection node or both are null if the lists do not 
# intersect. Return either pointer. 
return ptr_A 
Complexity Analysis 
Time complexity: The time complexity of linked_list_intersection is O(n + m), where n and 
m denote the lengths of list A and B, respectively. This is because pointers linearly traverse both 
linked lists sequentially. 
Space complexity: The space complexity is 0(1). 
62 I Chapter 3. Linked Lists 
LRU Cache 
Design and implement a data structure for the Least Recently Used (LRU) cache that 
supports the following operations: 
• LRUCache( capacity: int): Initialize an LRU cache with the specified capacity. 
• get(key: int) -> int: Return the value associated with a key. Return -1 if the key 
doesn't exist. 
• put(key: int, value: int) -> None: Addakeyanditsvaluetothecache. lfadding 
the key would result in the cache exceeding its size capacity, evict the least recently used 
element If the key already exists in the cache, update its value. 
Example: 
I Input: [put(l, 100), put(2, 250), get{2), put(4, 300), put{3, 200), 
I 
get{4), get{l)], capacity = 3 
Output: [250, 300, -1] 
Explanation: 
# cache is [1: 100] 
# cache is [1:100, 2:250) 
# return 250 
# cache is [1: 100, 2: 250, 4: 300] 
# cache is [2:250, 4:300, 3:200] 
# return 300 
I put(l, 100) 
put(2, 250) 
get(2) 
put(4, 300) 
put(3, 200) 
get(4) 
get(l) # key 1 was evicted when adding key 3 due to the capacity: return -1 
Constraints: 
• All keys and values are positive integers. 
• The cache capacity is positive. 
Intuition 
When presented with a design problem, the first steps usually involve understanding the problem 
and deciding which data structures to use. let's start by understanding how an LRU cache works 
at a high level. 
Consider the LRU cache described below. It currently holds 3 elements and has reached full ca­
pacity. Assume that in this representation, the key-value pairs are ordered from the least recently 
used (left) to the most recently used (right): 
capacity= 3 
[[111~0~ [212se] ~J 
least recently 
used 
Let's try putting a new key-value pair into the cache: 
most recently 
used 
LRU Cache I 63 
capacity• 3 
put{[3:2eel)--[ ~ ~ ~] 
This new pair would effectively be the most recent in the cache, so we know it should be added 
at the most-recently-used end of the cache. Since the cache is currently at maximum capacity, we 
need to make room for the new pair by first evicting the least recently used pair. 
1. evict the least 
recently used pair 2. add new pair 
\._~ [§)-§!) ~] 
From this high-level overview, we can summarize operations we need to implement the put func­
tion: 
Operation 1: Remove a key-value pair from the least recently used end of the cache. 
Operation 2: Add a key-value pair to the most recently used end of the cache. 
Now, let's try retrieving a value from this example cache. If we perform get ( 2), we expect it to 
return 250. Accessing this pair would effectively make it the most recently used pair. So, we should 
move it to the most recently used end of the cache: 
110ve to 110st recently used end 
get(2) -- [ ~ ~ l 
: return 259 : 
·---------' 
From this example, we identified two key operations for the get function: 
Operation 3: Move a key-value pair to the most recent end of the cache. 
Operation 4: Access a value using its key. 
We've now narrowed the design down to the four main operations listed above. These will help 
us identify which data structures we can employ to design the LRU cache. 
Choosing data structures 
Operations 1 and 2 
The first two operations involve adding and removing key-value pairs. Specifically, we need the 
ability to remove a key-value pair from one end of a data structure (representing the least recently 
used end) and add a key-value pair to the other. 
Which data structure allows us to efficiently add or remove an element from it? A suitable data 
structure for these operations is a linked list, particularly because we can add and remove a node 
64 I Chapter 3. Linked Lists 
► 
in constant time if we have a reference to that node. But should we use a singly or doubly linked 
list? 
Singly vs. doubly linked list 
Adding or removing a node from the head of a linked list takes 0(1) time,.whether it's a singly or 
doubly linked list. However, removing the tail node from a singly linked list takes O(n) time, even 
with a reference to the tail, because we need to traverse the list to access the node before the tail. 
In contrast. a doubly linked list allows an 0(1) time removal of the tail because each node has a 
reference to its previous node, enabling direct access without traversal. So, let's choose the doubly 
linked list. 
An important feature we need is the ability to access both ends of the doubly linked list when 
adding or removing nodes. With this in mind, let's establish some definitions: 
• The tail of the linked list signifies the most frequently used node. 
• The head of the linked list signifies the least recently used node. 
To reference the ends of the linked list, we can establish head and tail nodes, where head points 
to the least recently used node, and tail points to the most recently used node: 
capacity 3 
.~-----.. 
head 11100 21250 41300 
Operations 3 and 4 
Operation 3 indicates that we'll need to be able to move a node to the most recently-used end of 
the cache, and that this node doesn't necessarily need to be at the head or tail of the linked list. If 
this node was somewhere in the middle, we'd need to traverse the linked list to find it Is there a 
way we could access this node in 0(1) time? Since this node is associated with a key, we could use 
a hash map to store key-node pairs. This allows us to access a node by its key in constant time. 
The diagram below illustrates how the hash map's values are references to nodes in the linked list: 
tail 
, 
-----------
' hashmap: {(key: 4, value: ), ( ey 1, value. ), (key: 2, value:•)} 
Using a hash map also addresses operation 4 regarding efficient access to values from their keys. 
Now we've decided on using a doubly linked list and a hash map to represent the LRU cache, let's 
examine how the put and get functions would be implemented. 
put(key: int, val: int) -> None: 
Below is the flow for adding a new key-value pair to the cache. This involves correctly updating 
the linked list and the hash map, while ensuring the cache does not exceed its capacity: 
LRU Cache I 65 
Is the key already in the cache? 
Check by querying the hash map. 
Would adding a new node result 
in overflow (capacity exceeded)? 
Reaove this key's node from the 
1. Remove the least recently used node frGIII 
the linked list. 
linked list. 
2. Remove it from the hash map too. 
1.Add the node as the nost recently used 
node of the linked list. 
2.Add it to the hash map too. 
To better understand how to add a new node to a doubly linked list that's at maximum capacity, 
check out the following example: 
put{(3· 200)): 
( cache is full - remove 
remove_node(head.next) least recently used node) 
~>i~ 2'250 ====::. tail 
add_to_taila3:t00]) 
,----..1.:.···· 
41300 tail 
41300 tail 
As you can see, we'll need a function to remove a node (remove_node), as well as a function to add 
a node to the tail of the linked list (add_to_tail). We discuss these functions in more detail in the 
implementation section. 
get(key: int)-> int: 
66 I Chapter 3. Linked Lists 
► 
Below is the process for retrieving a key's value from the cache: 
Is the key in the cache? 
Check by querying the hash •ap. 
Make the node at this key the most recently 
used through the following steps: 
1. Remove the node. 
2.Add the node as the most recently used 
node of the linked list. 
Return -1 
Return the value associated with this node. 
Now let's take a look at an example of how the doubly linked list is updated during a get function 
call: 
get(2}: 
remove_node(hashmap[2]} 
~.;······ 
41300 31200 tail 
(~) 
(add the node back as 
add_to_tail 2 i __ .2s0 the most recent node) 
41300 
---1.:. .. •· 
3!200 
41300 31200 tail 
c:.:; return 250 
Now that we understand how the doubly linked list and hash map are used to design the LRU cache, 
let's dive into its implementation details, including the details of the helper methods remove_node 
and add_to_tail. 
Implementation 
We can use the custom class below to represent a node in a doubly linked list: 
class DoublyLinkedListNode: 
def _init_(self, key: int, val: int): 
LRU Cache I 67 
self. key • key 
self.val • val 
self.next ■ self.prev • None 
add_to_tail(node: DoublylinkedlistNode) ·> None: 
The example below illustrates how to add a node to the tail of the linked list. Let's refer to the node 
before the tail as prev_node. 
add_to_ta11(13~.jee0 
prev_node 
The new node should appear after prev_node and before the tail node. Let's set the new node's 
prev and next pointers to reflect this: 
prev_node 
Now connect prev_no<le and tail to the new node: 
Below is the implementation of this function: 
def add_to_tail(self, node: DoublyLinkedlistNode) ·> None: 
prev_node = self.tail.prev 
node.prev = prev_node 
node.next= self.tail 
prev_node.next • node 
self.tail.prev = node 
remove_node(DoublyLinkedlistNode node)•> None: 
The example below illustrates how to remove a node from the doubly linked list: 
remove_node~4!~00J) 
... •·· 
.., 
To remove a node, we make its two adjacent nodes point at each other, effectively excluding the 
node to be removed from the linked list: 
68 I Chapter 3. Linked Lists 
Below is the Implementation of this function: 
def remove_node(self, node: DoublylinkedlistNode) -> None: 
node.prev.next • node.next 
node.next.prev a node.prev 
With the help of the above two functions, we can complete the full implementation of the LRU 
cache. 
LRU Cache 
class LRUCache: 
def _init_(self, capacity: int): 
self.capacity• capacity 
# A hash map that maps keys to nodes. 
self.hashmap = {} 
# Initialize the head and tail dummy nodes and connect them to 
# each other to establish a basic two-node doubly linked list. 
self.head a DoublylinkedlistNode(-1, -1) 
self.tail• DoublylinkedlistNode(-1, -1) 
self.head.next self.tail 
self.tail.prev = self.head 
def get(self, key: int) -> int: 
if key not in self.hashmap: 
return -1 
# To make this key the most recently used, remove its node and 
# re-add it to the tail of the linked list. 
self.remove_node(self.hashmap[key]) 
self.add_to_tail(self.hashmap[key]) 
return self.hashmap[key].val 
def put(self, key: int, value: int) -> None: 
# If a node with this key already exists, remove it from the 
# linked list. 
if key in self.hashmap: 
self.remove_node(self.hashmap[key]) 
node= DoublyLinkedListNode(key, value) 
self.hashmap[key] = node 
# Remove the least recently used node from the cache if adding 
# this new node will result in an overflow. 
if len(self.hashmap) > self.capacity: 
del self.hashmap[self.head.next.key] 
self.remove_node(self.head.next) 
self.add_to_tail(node) 
Complexity Analysis 
Time complexity: The time complexity for the helper functions remove_node and add_ tail_node 
is 0(1) because they perform constant-time operations on a doubly linked list. The put and get 
functions utilize these helper functions, while also performing constant-time hash map operations. 
Consequently, they also have an 0(1) time complexity. 
LRU Cache I 69 
Space complexity: The overall space complexity of this solution is O(n), where n is the capacity of 
the cache. This is because both the doubly linked list and hash map can each occupy O(n) space. 
lntervi~w Tip 
------------------------------------------- - - -----------------
Tip: Explore how combining data structures can help achieve certain functionality. 
It's possible to encounter situations where no single data structure provides the functionality 
required for your solution. In such cases, try to work out if this functionality can be achieved 
using a combination of data structures. For instance, in this problem we combined a doubly· 
linked list and a hash map to achieve the functionality required for the LRU cache. 
--------------------------------------------------------------
70 I Chapter 3. Linked Lists 
.II 
Fast and Slow Pointers 
Introduction to Fast and Slow Pointers 
The fast and slow pointer technique is a specialized variant of the two-pointer pattern, character­
ized by the differing speeds at which two pointers traverse a data structure. In this technique, we 
designate a fast pointer and a slow pointer: 
• Usually, the slow pointer moves one step in each iteration. 
• Us1ually, the fast pointer moves two steps in each iteration. 
This creates a dynamic in which the fast pointer moves at twice the speed of the slow pointer. 
,· - - - - - - - - - -- - - - -
, slow = slow. next 1 
1 fast = fast . next. next 1 
I I 
Keep in mind these pointers aren't limited to just one and two steps. As long as the fast pointer 
advances more steps than the sl
1
ow pointer does, the logic of the fast and slow pointer technique 
still applies. 
Real-world Example 
Detecting cycles In symlinks: Symli nks are shortcuts that point to files or directories in a file system. 
A real-world example of using the fast and slow pointer technique is detecting cycles in symlinks. 
In this process, the slow pointer follows each symlink one step at a time, while the fast pointer 
moves two steps at a time . If the fast pointer catches up to the slow pointer, it indicat,es a loop 
in the symlinks, which can cause infinite loops or erro,rs when accessing files. To understand how 
fast and slow pointers detect cycle·s in this way, study the Linked List Loop problem. 
Chapter Outline 
Fast and slow pointers are particularly beneficial in data structures like linked lists, where index· 
based access isn't available. They allow us to gather crucial information about the data structure's 
I 11 
elements through the relative positions of the two pointers, rather than wi:th indexing. This will 
become clearer as we explore some common use cases in this chapter. 
( Fast and Stow Pointers J 
• 
' ••• ••• ··· - - ---·· .......... ,A • • • ··- --· .. . ..... . . ·-- - _ _ _ , 
. . . 
~ : ~ 
,- ----- ------- -- --... 
I I 
' Cycle Detection ' 
: - Linked List Loop : 
I I 
'----------------~ 
,---------------, 
I I 
: Sequence Analysis : 
, - Happy Number 
I I , _______________ , 
, ----------- ---------- , I I 
1 Fractional Point Identification 1 
: - Linked List Hidpoint : 
I I 
,_ - ---- ---- - --- -- ---- - - - -_, 
72 I Chapter 4. Fast and Slow Pointers 
Linked List Loop 
Given a singly linked list, determine if it contains a cycle. A cycle occurs if a node's next 
pointer references an earlier node in the list, causing a loop. 
Example: 
cycle ,-
1 
~©-4 
I Output: True 
Intuition 
I 
L 
' I 
A straightforward approach is to iterate through the linked list while ~eeping track of the nodes 
that were already visited in a hash set. Encountering a previously-visited node during the traversal 
indicates the presence of a cycle. Below is the code snippet for this approach: 
def linked_list_loop_naive(head: ListNode) -> bool: 
visited = set() 
curr = head 
while curr: 
# Cycle det ected if the current node has already been visited . 
if curr in visited: 
return True 
visited.add(curr) 
curr = curr . next 
return False 
This solution takes O(n) time , where n denotes the number of nodes in the linked list, since each 
node is visited once . However , this comes at the cost of O(n) extra space due to the hash set Is 
there a way to achieve a linear time complexity while using constant space? 
Imagine a race track represented as a circular linked list (i.e., a Ii nked list with a perfect cycle) where 
two runners start at the same node. 
If both runners move at the same speed, they wil I always be together at each node. However, con­
sider what happens when one runner (the slow runner) rnoves one step at a time, while the other 
Linked List Loop I 73 
-
runner (the fast runner) moves two steps at a time. In this scenario , the fast runner will overtake 
the slow runner at some point since the track is cyclic. But how can we use this information to 
deted a cycle? 
In a linked list, detecting whether the fast runner has overtaken the slow runner is difficult due to 
the lack of positional indicators (like indexes in an array). A better way to find a cycle is to see if the 
fast runner reunites with the slow runner by both landing on the same node at some point. This 
would be a clear sign the linked list has a cycle. 
The question now is, will the fast runner reunite with the slow runner, or is there a chance for the 
fast runner to consistently bypass the slow runner without ever converging on the same node? To 
answer this, let's start by looking at some examples . 
Perfect cycle 
First. let's check whether the two runners , represented as a slow pointer and a fast pointer, will 
reunite in a linked list thit forms a perfect cycle . As we can see from the figure below, the pointers 
will eventually meet. 
Delayed cycle 
What about wh:n the cycl~ doesn't start immediately in the linked list? Consider simu'lating the 
fast and slow pointer technique over the following example : 
74 I Chapter 4. Fast and Slow Pointers 
sl 
+- 0 1 
·---
Again, the pointers eventually met in the cycle despite the fact that fast and slow entered the 
cycle at different times. 
Will fast always catch up with slow? 
In both cases, it might seem like the fast pointer could keep overtaking the slow pointer without 
ever meeting it, but this isn't true. Here's an easier way to understand why they will meet 
The fast pointer moves 2 steps at a time , and the slow pointer moves 1 step at a time, so the fast 
pointer will gain a distance of 1 node over the slow pointer at each iteration. This can be observed 
below, where the distance between the fast and slow pointers reduces by one in each iteration 
until they inevitably meet. 
--+ 
fast 
Therefore, the maximal number of steps required for the fast pointer to catch up with the slower 
pointer is k steps (once both are in the cycle). where k is the length of the cycle. In the worst case, 
the cycle will contain all the linked list's nodes, and the pointers will eventually meet inn steps. 
Linked List Loop I 75 
-
No cycle 
The final case is when there is no cycle. In this case, the fast pointer will eventuallly reach the end 
of the linked list and exit the while• loop: 
(ft) 
null 
,-·------------ ------ -. 
1 fast =• null ~ no cycle ' 
I I 
------------------- -
Implementation 
This algorithm is formally known as 'Floyd's Cycle Detection' algorithm [1]. 
def linked_list_loop(head : ListNode) •> bool: 
slow= fast= head 
H Check both 'fast' and 'fast.next' to avoi~ null pointer 
# exceptions when we perform ' fast.next' and 'fast.next.next'. 
while fast and fast.next: 
slow= slow.next 
fast= fast . next.next 
if fast== slow: 
return True 
return False 
Complexity Analysis 
Time complexity: The time complexity of linli:ed_list_loop is O(n) because the fast pointer will 
meet the slow pointer in a linear number of steps, as desc(ibed. 
Space complexity: The space complexity is 0( 1 ). 
References 
[1] Floyd's Cycle Detection: https://en.wikipedia.org/wiki/Cycle_detection 
7 6 I Chapter 4. Fast and Slow Pointers 
Linked List Midpoint 
Given a singly linked list, find and return its middle node. If there are two middle nodes, 
return the second one. 
Example 1: 
Output: Node 4 
Example 2: 
1 Output: Node 4 
Constraints: 
• The linked list contains at least one node. 
, The linked list contains unique values. 
Intuition 
The most intuitive approach to solve this problem is to traverse the linked list to find its length (n), 
and then traverse the linked list a second time to fmd the middle node (n/2): 
This approach solves the problem in O(n) time, but requires two iterations to find the midpoint 
However, there's a cleaner approach that uses only a single iteration. 
When iterating through the linked list, our exact position is unclear. We only know where we are 
when we reach the final node. Is it possible to create a scenario where, as soon as one pointer 
reaches the end of the linked list, the other pointer is positioned at the middle node? 
I 
If we had one pointer move at half the speed of the other, by the time the faster pointer reaches 
the end of the linked list, the slower one will be at the middle of the linked list. 
We can achieve this by using the fast and slow pointer technique: 
• Move a slow pointer one node at a time. 
• Move a fast pointer two nodes at a time. 
Linked List Midpoint i 77 
One thing we must be careful about is when we should stop advancing the fast pointer. We need. 
to stop when the slow pointer reaches the middle node. When the linked list length is odd, this 
happens when fast. next equals null, as we can see above. 
What about when the length of the linked list is even? Consider the below example: 
, 
null 
.------------ - --- - -, 
1 fast== null~ break 1 
·- - --- -- --- --------- _, 
As you can see, to have slow point at the second middle node, we'd need to stop fast when it 
reaches a null node. 
Implementation 
def linked_list_midpoint(head: ListNode) -> ListNode: 
slow= fast= head 
# When the fast pointer reaches the end of the list , the slow 
# pointer will be at the midpoint of the lin ked list . 
while fast and fast.next : 
slow = slow. next 
fast = fast.next.next 
78 I Cha~ter 4. Fast and Slow Pointers 
.... 
return slow 
Complexity Analysis 
Time complexity: The time complexity of linked_list_midpoint is O(n) because we traverse the 
linked list linearly using two pointers. 
Space complexity: The space complexity is 0(1). 
Stop and Think 
What if you were asked to modify your algorithm to return the first middle node when the linked 
list is of even length? 
Answer: 
Following the same method, we should stop advancing the fast pointer when fast. next . next is 
null. This way, slow will end up pointing to the first middle node: 
,- - - - -- - - - - - - - - - - -- - - - - - -
: fast. next. next = null ~ break : 
- - - - - - - - - - - - - - - - - - - - - - --· 
Interview Tip 
-------------- --- -- ------- - -- ---- ------ ------ -------
Tip: Be prepared to address potential gaps in the information provided. 
During an interview, it's possible the intervie~er won't specify which middle node should be 
returned for linked lists of even length, leaving ,t up to you to recognize and address this special 
s-cenario. You might be expected to identi rfy ambiguities like this and actively engag,e with the 
interviewer to discuss a suitable resolution. 
~-------------------- -------------------------- --------------------' 
Linked List Midpoint I 79 
Happy Number 
In number theory, .a happy number is defined as a number that, when repeatedly s,µbjected 
to the proc.ess of squaring its digits and summing those squares, eventually leads to 1 [1). 
An unhappy number will never reach 1 during this process, and will get stuck in ~n infinite 
loop. 
Given an integer, determine if it's a happy number. 
Example, 
Input: n = 23 
] Output. True . 
I Explanation: 22 + 32 = 13 = 12 + 32 =10 ~ 12 + 02 =1 
Intuition 
We can simulate the process of identifying a happy number by repeatedly summing the sguares of 
each digit of a number, and then applying the same process to the resulting sum. 
According to the problem statement, this process could conclude in one of two ways: 
• Case 1: the proce:ss continues until the final number is 1. 
• Case 2: the. process gets stuck in an infinite loop. 
If we diagram both scenarios, we observe something interestin~: 
Case 1: 
~ 
This looks quite similar to a linked list problem. In particular, the problem of determining if a linked 
list has a cycle (case 2) or doesn't (case 1). 
We can reduce this problem to the same cycle detection challenge as the Linked LJst Loop problem. 
By applying the fast and slow pointer technique (i.e., Floyd's Cycle Detection algorithm), we can 
efficiently determine if a cycle exists. 
However, in this problem, We don't have an actual linked list to perform the fast and slow pointer 
algorithm on. Therefore, we ·need to find a way to tr,averse the sequence of numbers generated in 
the happy number process. 
Conveniently, we already know what the 'next' number in the sequence is for any number><. />.!, 
described in the problem statement, the next number can be calculated by summing the square 
80 l Ch~pter 4. Fast and Slow Pointers 
of each digit of x. So, if each number were a node in a linked list, we could get the 'next' node by 
calculating the next number in the sequence. 
Getting the next number in the sequence 
To calculate the next number of x, we need a way to access each digit of x. This can be done in 
two steps: 
1. The modulo operation (x % 10) is used to extract the last digit of a number x. 
2. Divide x by 10 {x = x / 1.0) to truncate the last digit positioning the next digit as the new 
last digit. 
We can see this unfold in full below for x = 123: 
X = 123 
get_next_num(x): 
X = 1 2~digit = X % 10 
X = X / 10 
= 1 2 3 / 10 
= 123 % 10 
= 3 
:: l~digit = X % 10 
= 12 % 10 
= 2 
x == x / 10 
= 1 2 / 10 
=@i----➔) digit = X ¾ 10 
= 1 % 10 
= 1 
X = X / 10 
= 1 / 10 
= 0 ~ stop 
2 2 2 
next_num = 3 + 2 + 1 
= 14 
Now that we have a way to traverse the sequence, we can implement Floyd's Cycle Detection 
algorithm. To start, set the fast and slow pointers at the start of this sequence. Then move the 
pointers as follows: 
• Advance the slow pointer one number at a time: 
slow = get_next_num(slow). 
• Advance the fast pointer two numbers at a time: 
fast= get_next_num(get_next_num(fast)). 
If the fast and slow pointers me·et during the process, it indicates the presence of a cycle, meaning 
the number is not a happy number. Otherwise, the algorithm will end when we reach 1, in which 
case the number is a happy number. 
Implementation 
def happy_number(n: int) -> bool : 
Happy Number I 81 
slow = fast = n 
while True : 
slow= g~t_n~xt_num(slow) 
fast= get_next_num(get_next_num(fast)) 
if fast== 1: 
return True 
# If the fast and slow pointers meet , a cycle is detected. 
# Hence, 'n' is not a happy number. 
elif fast== slow: 
return False 
def get_next_num(x: int) -> int: 
next_num = 0 
while x > 0: 
# Extract the last digit of ' x '. 
digit= x % 10 
# Truncate (remove) the last digit from ' x ' using floor 
# division. 
x II= 10 
# Add the square of the extracted digit to the sum. 
next_num +=digit•• 2 
return next_num 
Complexity Analysis 
Time complexity: The time complexity of happy _number is O(log(n)) . The full analysis of this time 
,complexity is quite complicated and beyond the scope of interviews . For interested readers, please 
se~ the reference below for a detailed analysis (2). 
Space complexity: The space complexity is 0(1). 
Interview Tip 
,--------------- --------------- ------------ ------ ------ --------- ---, 
Tip: Visualize the problem. ·rJ ; 
At first glance, this problem seems like it requires mathematical reasoning to solve. However, 
when we visualized the problem, we were able to formulate a solution using an algorithm 
we already know (Floyd's Cycle Detection). Visualizing a problem can help uncover hidden 
patterns or data structures that can lead to the solution. 
--- ------------ -------------- ------------------- ------- ----------- ' 
References 
l1J Happy Number: https:l /en.wi'kipedia.org/wikilHappy _number 
{2] The time complexity analysis of Happy Numbers can be found in the bonus PDF. 
82 I Chapter 4. Fast and Slow Pointers 
jiiP' 
Sliding Windows 
Introduction to Sliding Windows 
The sliding window t,echnique is a subset of the two-pointer pattern, as it uses two pointers (gen­
erally left and right) to define the bounds of a 'window' in iterable data structures like arrays. 
The window defines a subcomponent of the data structure (e.g., a subarray or substring), and it 
slides across the data structure unidirectionally, typically searching for a subcomponent that meets 
a certain requirement . 
llipJ . [rirt) 
[ . . . . . . . ] 
Lwindow 
Sliding windows are particularly valuable in scenarios where algorithms might otherwise rely on 
using two nested loops to search through all possible subcomponents to find an answer, resulting 
in an O (n2) time complexity, or worse. When using a sliding window, the subcomponent(s) we're 
looking for can usually be found in O(n) time, in comparison . But before discussing how they work, 
let's establish some terminology: 
• To expand the window is to advance the right pointer: 
rWt} (rift] G¥D T . . . . . . ] expand> [ • · • 
• To shrink the window is to advance the left pointer: 
.--··l·~)t 1 
• • • ·- ,, 
[Tett") [rir t) . [ l:r ](r1ht) 
~[ • ] shrink [ .. ····•· - -• • • • • ii • • • • • 
_:, - ., 
• To slide the window is to advance both the left and right pointers: 
~ ( rirt J ( lJt ) .. •··l·r•J.ight I 
~[ slide [ .•····-. . . . . . . ] ) . . . . . 
' 1 ,/' 
. ] 
. ] 
Note that sliding is equivalent to expanding and shrinking the window at the same time. 
Now, let's break down the two main types of sliding window algorithms: 
1. Fixed sliding window . 
2. Dynamic slliding window . 
I 83 
Fixed Sliding Window 
A fixed sliding window mai.ntains a specific length as it slides across a data structure. 
~ ~ .. -~-~-1, .---·'-~Jht) .-···~-J,ft, ~ ·--.,_.-····-,,:--···:~~t • 1 --+ [ • •. • • • • ] ---+ [ • • • /'~ • • • 1 
expand window slide to desired size 
slide 
We use the fixed sliding window technique when the problem asks us to find a subcomponent of 
a certain length. If we know what this length is, we can fix our window to that length ancj slide it 
through the data structure. 
r If a fi><ed window of length k traverses a data structur e from start to fmlsh, It's guaranteed to see 
I every subcomponent of length kin that data stru cture . 
Below is a generic template of how a fixed sliding window traverses a data structure . 
left = right = 0 
~hile r.ight < n : 
# If the window has reached the expected fixed length, we slide 
# the window (move both left and right) . 
if right - left + 1 == fixed _window_size: 
# Process the current window . 
result= process_current ~window() 
left+= 1 
right+= 1 
Dyna·mic Sliding Window 
Unli.ke fixed sliding \.yindows, dy,namic windows can expand or shrfnk in length as they traverse a 
data structure . 
([lt:?..,1 ... •··· ... ---···:1..-··~::r1 .•-··,v·--~~lft I (r_irt) •••••• ]-----t[• • • • • • ]---+[. 
r Let l 
• 
expand shrink expand 
Generally, dynamic sliding windows can be applied to problems that ask us to find the longest 
or shortest subcomponent that satisfies a condition (for example, a condition could be that the 
numbers in the window must be greater than 10). 
When finding the longest subcomponent, th(;! dynamics of expanding and shrinking are typically as 
follo~s: 
• If a wiridow satisfies the condition , expand it to see if we can find a longer window that also 
meets ,the condition. 
• If the condition is violated, shrink the window until the condition is met again. 
Below is,a generic template demonstrating how this works : 
le.ft = right = 0 
while right < n: 
# While the coh-dltion is violated , the winaow is invalid, so 
84 I Chapter 5. Sli,:fing Windows 
l' 
# shrink the window by advancing ~he left pointer . 
while condition is violated: 
left += 1 
# Once the window is valid, process it and then expand the window 
# bV advancing the right pointer. 
result~ process_current _window() 
right += 1 
Note that the provided templates for fixed and dynamic windows primariily emphasize the move­
ment of the left and right pointers rather than the specifics of updating the window itself. If the 
problem r,equires updating the window , the logic around it will be highly context-dependent. This 
is explored in detail through specific problems in this chapter. 
Real-world Example 
Buffering in video streaming: In video streaming, a dynamic sliding window can be used to manage 
buffering and ensure smooth playback. 
For instance, when streaming a video, the p,layer down loads chunks of the video data and stores 
them in a buffer. A sliding window controls which part of the video is buffered , with the window 
'sliding' forward as the vide,o plays. The sliding window ensures the video player can adapt to vary­
ing network conditions by dynamically adjusting the buffer size and position , leading to a smoother 
streaming experience for the viewer. 
Chapter Outline 
( Sliding Windows) 
f 
' . ---. ---............ -....... -... -.. ---................. -. ----.. -- ---------.. . ' ' 
,----------------- , 
I I 
I Fixed Sliding Window : 
: - Substring Anagrams , 
I I 
, .. -- --- --- - ----- -_, 
, - ------ --------, 
I I 
: Dynaic Sliding Window : 
, - Longest Substring With Unique Characters , 
: - Longest Unifonn Substring After Replacements 
I I , ____________________________________ , 
Introduction to Sliding Windows I 85 
Substring Anagrams 
Given two strings, s and t, both consisting of lowercase English letters, return the number 
of substrings in s that are anagrams oft. 
An anagram is a word or phrase formed by rearranging the letters of another wo.rd or 
Jjhrase, using all the original l.etters exactly once. 
Example: 
[ Inputs = "caabab", t = "aba" 
j Output: 2 
Explanation: There is an anagram oft starting at index 1 ("caabab") and another starting at 
index 2 rca-abab") 
Intuition 
We can reframe how we think about an anagram by altering the provided definition. A substring 
of s qualifies as an anagram oft if it contains exactly the same characters as tin any order. 
For a substring in s to be an anagram oft, it must have the same length as t (denoted as len_t~. 
This means we only need to consider substrings of s that match the length len_ t, which saves us 
from examining every possible substring. 
To examine all substrings of a fixed length, len_ t, we can use the fixed sliding window technique 
because a window of len_t is guaranteed to slide through every substring of this length. We can 
see this in the example below: 
len_t = 3 
( lf l (rirtl ( lr l (rlf tl I lr) [rr tl I lr] mr 
caabab ➔ caabab ➔ caabab ➔ caabab 
Now, we just need a way to check if a window is an anagram of t. Remember that in an anagram, 
the order of the letters doesn't matter; only the frequency of each letter does. By comparing the 
frequency of each character in a window against the frequencies of characters in string t, we can 
determine if that window is an anagram oft. 
Let's explore this reasoning with an example. Before starting the sliding window algorithm, we 
need a way to store the frequencies of the characters in string t. We could use a hash map for this, 
or an array, expected_freqs, to store the frequencies of each character in stri'ng t. 
I 
expected_ freqs is an integer array of size 26, with each index representing one of the lowercase 
English letters (O for 'a', 1 for 'b', a·nd so on, up to 25 for 'z'). 
s = ca a b ab, t:a~ 
expected freqs = [ 2 1 0 • .. e ] 
- 3 b C z 
86 / Chapter 5. Sliding Windows 
To set up the sliding window algorithm, let's define the following components: 
• Left and right pointers : Initialize both at the start of the string to define the window's bound ­
aries. 
• window_freqs: Use an array of size 26 to keep track of the frequencies of characters within 
the window. 
• count: Maintain a variable to count the number of anagrams detected. 
Before we slide the window, we first need to expand it to a fixed length of len_t . This can be done 
by advancing the right pointer until the window length is equal to len_t. As we expand. ensure to 
keep window_freqs updated to reflect the frequencies of the characters in the window: 
[ le~gight] 
c a a b a b 
( lel~~ight) 
c a a b a b 
~ ~~~rt] 
c a· a b a b 
len_t 
window_freqs = [ 0 
a 
window_freqs = [ 1 
a 
window_freqs = [ 2 
a 
0 
b 
0 
b 
0 
b 
1 
C 
1 
C 
1 
C 
0 ] z 
0 ] 
z 
0 ] 
z 
once the window is at the fixed length of len_t, we can check if it's an anagram oft by checking 
if the expected_freqs and window_freqs arrays are the same. This can be done in constant time 
since it requires only 26 comparisons, one for each lowercase English letter. 
To slide this window across the string, advance both the left and right pointers one step in each 
iteration. Ensure to keep window_freqs updated by incrementing the frequency of each new 
character at the right pointer and decrementing the frequency of the character at the left pointer 
as we move passed this left character : 
expected_freqs: [ 2 a 
~ [rirt) 
c a a b a b 
-~-:rt J -~~~rt] 
c a a b a b 
1 
b 
0 
C 
0 ] 
z: 
window freqs ~ [ 2 - a 0 
b 
1 
C 
------------------------------I t 
: window_freqs != expected_freqs : 
, --+ continue , 
------------------------------
window freqs = [ 2 
- a 
1 
b 
0 
C 
------------------- -----------
' I 
: window_freqs == expected_freqs : 
1 ---+count+= 1 
------------------ ----- -------
0 ] 
z 
0 ] 
z 
Substring Anagrams I 87 
~.:r 1 ~:rt1 
c a· a o a b 
window freqs = [ 2 - a 
1 
b 
0 
C 
------------ --- t 
: window freqs •= expected_freqs : I -
1 --+count+~ 1 ' ,_ -------.. ---- ---------... ------. 
---------- --
window freqs = [ 1 2 0 - a b C 
------ --------- ---------------' ' , window_freqs I= expected_freqs : 
; --+ continue 
' ~---------------~-------------
0 J 
2 
0 J z 
Once we've finished processing all substrings of length len_ t. we can return count, which reprt­sents the number of anagrams found. 
A small optimization we can make is returning O if t's length exceeds the length of s because forming an anagram oft from the substrings of sis impossible if t is longer. 
lmpf ementation 
In Python, we can use ord( character) - ord ( •a· ) to find the index of a lowercase English lettei in an array of size 26. The ord function takes an integer and returns its ASCII value. This fonnul~ calculates the distance of this character from 'a', resulting in an index between O and 25. 
def substring_anagrams(s : str, t: str) -> int: 
len_s, len_t = len(s), len(t) 
if len_t > len_s: 
return e 
count .. 0 
expected_freqs, window_freqs = [0] • 26, [0] • 26 
# Populate 'expec ted_freqs' with the characters in string 't'. for c in t : 
expected_freqs[ord(c) - ord('a')] += 1 
left = right = 0 
while right< len_ s: 
# Add the character at the right pointer to • window_freqs' 
# llefore sliding the window. 
window_freqs[ord(s[right]) - ord('a ') ] += 1 
# If the window has reached the expected fixed length, we 
# advance the left pointe r as well as the right pointer to # slide the window. 
if right - left+ 1 -- len_t: 
if window_freqs == expected_freqs: 
count += 1 
# Remove the character at the left pointer from 
# 'window_freqs' before advancing the left pointer. 
window_freqs[ord(s[left]) - ord('a')] -= 1 
left += 1 
right += 1 
return count 
88 I Chapter 5. Sliding Windows 
complexity Analysis 
nme complexlty: The time complexity of substring_anagrams is 0(11), where n denotes the 
length of s. Here's why : 
• Populating the expected _freqs array takes O(m) time , where m denotes the length oft. Since 
mis guaranteed to be less than or equal ton at this point, it's not a dominant term in the time 
complexity. 
• Then, we traverse strings linearly with two pointers, which takes O(.n) time. 
• Note that at each iteration , the comparison performed between the two frequency arrays 
(expected_freqs and window_freqs) takes 0(1) time because each array contains only 26 
elements. 
Space complexity: The space comple xity Is 0(1) because each frequency array contains only 26 
elements. 
Substring Anagrams I 89 
Longest Substring With Unique Characters 
Given a string. determine the length of its longest substring that consists only of unique 
characters. 
Example 1; 
Input s • •abcba• 
Output 3 
Explanation: Substring •abc• is the longest substring of length 3 that contains unique characters c•cba• also ftts this description) . 
Intuition 
The brute force approach involves examining all possible substrings and check ing·if any consist ol exclusively unique characters. Let's break down this approach : 
• Checking a substring for uniqueness can be done in O(_n ) time by scanning the substring and using a hash set to keep track of each character . where n denotes the length of s. If we encounter a character already in the hash set. we know it's a dupl icate character. 
• Iterating through all possible substrings takes O(n2) time . 
This means the brute force approach would take O(n3) time overall. This is quite slow, largely because we look through every substring. Is there a way to reduce-th e number of substrings we examine? 
Sliding window 
Sliding window approaches can be quite useful for problems that involve sub strings. In particular, because we're looking for the longest substring that sati sfies a specific condition (I.e., contains unique characters), a dynamic sliding window algorithm might be the way to go, as discussed in the introduction. 
We can categorize any window in two ways. A window either : 
A Consists onfy of unique characters (a window with no dupl icate characters) . 
a b c b a 
no duplicate characters 
8. Contains at least one character of a frequency greater than 1. 
a b c b a 
'b' is a duplicate 
If A is true, we should expand the window by advancing the right pointer to find a longer window that also contains no duplicates. 
If Bis true because we encounter a duplicate character in the window, we should shrink the window by advancing the left pointer until it no longer contains a duplicate. 
Let's try this strategy over the following example. We initialize a hash set to keep track of the 
90 I Chapter 5. Sliding Windows 
characters in a window . 
a b c b a 
8 1 2 3 4 
) 
hash set 
To implement the sliding window technique, we should establish the following : 
• Left and right pointers : Initial ize both at the start of the string to define the w indow 's bound · 
aries. 
• hash_set : Maintain a hash set to record the unique character s within the window, updating 
it as the window expands. Note , the hash set shown in the diagram displays its state before 
the character at the right pointer is added to it. 
Now, let's start look ing for the longest window . Expand the wind ow from the beginn ing of the 
string by advancing the right pointer. Keep expanding until a dupli cate character is found: 
~g}ght] 
a b c b a e 1 2 1 , 
~)[rl'ht] 
a•~ c b a 
e 1 2 3 4 
[ lrt I [rift) 
a b ... ~c b a 
0 l 2 3 4 
~ 0fD a b c·~b a 
8 1 2 3 4 
Nindow contains duplicate 
[ 
hash_set 
' : 'a' not in hash_set ~ expand window 
'- ------ ------ ---------------------- --
( a ) 
hash_set 
' : 'b' not in hash set~ expand window 
. ----- -- --- - -- ---: - -- --- ------ - -- ---- --
[D ----------- ------- ---- ------ ---------
' I 
: ' c' not in hash_set ~ expand window , 
hash_set 
I I 
[I] -- -------- ---- ---------------- --- -1 
; 'b' in hash_set ~ shrink window : 
hash_set 
I t 
-------~~------------ -----~--~----
We see above that the 'b' at index 3 is a duplicat e character in the window because 'b' is already 
in the hash set. 
Now that we found a duplicate, we should shrink the window by advancing the left pointer until 
the window no longer contains a duplicate 'b'. Once the window is valid again, continue expanding: 
[ lift ) [ rirt] 
a'--:.ib c b a 
e 1 2 3 4 
window contains duplicate 
[JJ 
I t 
: 'b' still in hash_set ~ shrink window : 
hash_set ·- ----- ---------------- ----------- -------' 
Longest Substring With Uniqu~ Characters I 91 
a 
a 
e 
a 
8 
( !rt 1 t r1htJ 
b c b'-'"'.::lla 
l 2 3 4 
( C J 
hash_set 
m hash_set 
.------- ------- -... - - --- - ------ -- -,. -- ---
; • b • not in hash_set ----+ expand window 
·-- -- --- -- - - - - --- ------ --- -- --------- --
, • ---------- -- I 
: •a• not in hash set -+ expand window : 
I - • 
... --- .. - - - --- - -- ---------- -... - -.. - ----... --. 
Expanding the window any further will cal.lse the right ~inter to exceed the string's boundary, at 
which point we end our search. The longest substring we've found with no duplicates Is of length 
3. We can use the variable max len to keep track of this length during our search. · 
Implementation 
def longest_substring_wi th_unique_chars (s: st r) - >· inrt: 
max;_len = 8 
hash_set = set() 
left= right= 0 
.while right < len(s): 
# If we encounter a dupl icate character in the window, shri,nk 
# the window until it's n9 longer a duplicate. 
while s[right] in hash _s_et: 
hash_set.remove(s[left]) 
left += 1 
# Once there are no more duplicates in the window, update 
# 'max_len ' if the current window is larger. 
max_len ,. max(max_len, right - J.eft + 1) 
hash _set.add(s[right)) 
#Expand .the window. 
right+= 1 
return max_len 
Complexity Analysis 
Time complexity: The time tQmplexity of longest_subs"tri 1ng_with_unique_chars is 0(11) be_.. 
cause We traverse the string linearly with two pointers . 
Space complexity; The space complexity is O(m) because we use a hash set to store unique <!har• 
acters, whe're m represents tihe total number of unique characters within the string. 
Optimization 
The above apJ:?ro,ach solves the problem, but we can stiU optimize it. The optimization has to do 
with how we shrink the window when encountering a duplicate character . Consider the following 
example, wihere the right poin_ter encounters a duplicate 'c': 
92 I Chapter 5 .. Sflding Win_dows 
~ 
(rift) 
c a b £ d e c a 
~ duplicate c 
In the previous approach. we (espond to encountering a duplicate by continuously advancing the 
left pointer to shrink the window untiil the window no longer contains a duplicate : 
11rt 1 8fiiD 
C a·-~--.,{~d e . C a 
The crucial insight here is that we advanced the left pointer until it passed the previous occurrence 
of 'c' in the window. This indicates that if we know the index of the previous occurrence of 'c', we 
can move our left pointer immediately past that index to remove it from the window : 
~~ 
-------~ --:r-c a b c d e c a - .. .. --
This gives us a new strategy for advancing the left pointer: if the right pointer encounters a char­
acter whose previous index (i.e., previous occurrence) is in the window, move the left pointer one 
index past that previous index. 
We can use a hash map (prev _indexes) to store the previous index of each character in the string . 
Now we just need to ensure the previous index of a character is in the window. To do this , we 
compare its index to the left pointer: 
• If this index is after the left pointer, it's inside the window. 
• If it is before the left pointer, it's outside the window. 
Below is a visual of how to check whether a character is inside the window: 
previous index inside the window: Previous index outside the window: 
~ , a b c d 
[ .. T,t) 
e iJ a 
,---*----------- . 
I 
prev_indexes['c'] = 3 ~ left 
---+ inside window 
---+ duplicate in the 
window , 
'· -... --- - --- - --... ------- - ---- -- - -.. - --_, 
i lrt i 
C a b c d e 
p rev _i rndexes [ 'a ' ] = 1 < left 
---+ outside window 
---+ not a duplicate 
in the window • 
I I 
-------- ~-------------------------
Implementation - Optimized Approach 
def longest_substring_with_unique_chars_optimized(s: str) -> int: 
max_len = 0 
prev_indexes = {} 
left = right = 0 
while right< len(s): 
# If a previous index of the current character is present in 
longest Substring With Unique Characters I 93 
# t he c,urrent win dow, it ' s a dup l ica t e charac t er in th e 
# wi ndo w. 
if ( s (right] in prev _indexes 
and prev_indexes[s[right)) >= left) : 
# Shri n k the win dow t o exclude t"he pre vi ous occurrence of 
# th is charac ter. 
left = prev_indexes[s[right]] + 1 
# Update 'max _l en ' if the curren t wi ndow is larg e r . 
max_len = max(max_len , right - left+ 1) 
prev_inde xes[s[right)) ~ right 
# Expand t he win do w. 
right+= 1 
re-.:urn 11ax_len 
Complexity Analysis 
Time complexity: The time complexity of the optimized implementation is O(n) because we 11J­
verse the string linearly with two pointers. 
Space complexity: The space complexity is O(m) because w e use a hash map to ~tore unique 
characters, wherem represents the total number of unique charact ers with.in the string. 
94 I Chapter 5. SJ/ding Windows 
Longest Uniform Substring After Replacements 
A uniform substring is one in which all characters are identical. Given a string, determine the 
length of the longest uniform substring that can be formed by replacing up to k characters. 
Example: 
longest uniform substring C C 
aa.b'c;fc C a ---+ a a C C C C C a 
Input: s = "aabcdcca", k = 2 
Output: 5 
Explanation: if we can only replace 2 characters, the longest uniform substring we can 
achieve is •ccccc", obtained by replacing b and d with c. 
Intuition 
Determining if a substring is uniform 
Before we try finding the longest uniform substring, let's first determine the most efficient way to 
make a string uniform with the fewest character replacements. Consider the example below: 
a b a a b a c 
Which characters should we replace to ensure the minimum number of replacements are per­
formed to make the string uniform? There are three main choices: make the string all 'a's, or all 'b's, 
or all 'e's. The most efficient choice, requiring the fewest repl'acements, is to make all characters 
'a', which involves just three replacements: 
a a a a jf a a jf a ~~a a a a a a a 
The key observation is that the minimum number of replacements needed to achieve uniformity is 
obtained by replacing all characters except the most frequent one. 
This suggests that if we know the highest frequency of a character in a substring, we cain determine 
if our value of k is sufficient to make that substrin,g uniform. The number of characters that need 
to be replaced (num_chars_to_replace) can be found by subtracting this highest frequency from 
the total number of characters in the substring: 
a)'a ajfa,e' 
-- ---- ---- ---- ----------- ------------ -----------·-
num_chars_to_replace = len(substring) - highest_freq 
= 7 - 4 
= 3 
Once we've calculated num_ chars_ to_repl ace for a given substring, we can assess if the substring 
can be made uniform: 
• If num_chars_to_replace ~ k, the substring can be made unirform. 
• If num_chars_to_replace > k, the substring cannot be made uniform. 
To calculate num chars to rep1lace, we need to know the value of highest_freq. This requires 
tracking the frequency -of ;ach character, which can be efficiently managed using a hash map 
Longest Uniform Substring After Replacements I 95 
/ 
(freqs). This hash map allows us to update highest_freq w~enever we encounter a characre.­
with a higher frequency . Below is an illustration of how freqs 1s updated : 
J. a b b c 
J. a b b c 
J, 
a b b c 
J, 
a b b c 
( 
[ 
[ 
fregs 
a 1 
ch:ar f req 
fregs 
a 1 
b 1 
cha r freq 
fre9s 
a 1 
b 2 
ch:;ar freq 
freQs 
a 1 
b 2 
C 1 
Ch~r freq 
) 
l 
l 
.---------- -- .... -·- ·--""·-.. 
: highest_freq = max(highest_freq, freqs('a'J) , 
! m 1 
·-- -- - ------ - - ---- ------- - ------. -----·-.... ,/ 
,-- - - - - ------ - ---- ----- -- - --- -... - ---· ·-..... . 
: highest_freq "' max(highest __ freq, freqs('b')) 
; • l 
• - - - - - - - - - - - - - - - .- - - - - - - - - - - -- - ... - - .. - ... - at ...... - - · 
-- - - -- - -- - - - - - --- -- - ------- - -- --.. --...... --... 
; highest_freq = max(highest_freq, f~qs('b'J) . 
.. 2 
-- - -- --- -------------- ----------------. ·--·-- -
----------- ---------- --- -- -----------.. ~ .... s , 
'. highest_-freq =- max(highest_freq, freqs['c']) ! 
: = 2 
'- - - - - - ---- ------ - -- -- -- - ---- ---- ---... __ . - :.. ; 
Now that we have the tools to determine if a substring can be made uniform, th.e next step is to 
ftgure out how to identify the longest uniform substring. Let's explore a technique that lets usdo 
this. 
Dyna1mic sliding window 
We know sliding windows can be useful for solving problems involving substrings. This Problen 
requires that we find the longest substring that satisfies a specific condition: 
l num_chars_to_replace <= k 
So, a dynamic sliding window might be appropriate, as discussed in the chapter introduction. 
We can use the above condition to determine how to expand or shrink the window: 
• If the condition is met (i.e .. the window is valid), we expand the window to find a IQngerwindow 
that still meets this condition. 
• Vf the condition is violated (i.e., the window is invalid), we shrink the window until it meets the 
condition again. 
Let's see how this works over the example below : 
a a b c d c c a, k = 2 
S~art by defining the left and right boundaries of the window at index 0. Continue expanding the 
Window for as long as it satisfies our condition (nums_char _to_replace <= k): 
k = 2 
LJe~~gh!) 
aabcdcca 
96 I Chapter 5. Sliding Windows 
I 
higoest_freq • 1 
num_chars_to_replace • window_length - h1ghest_freq • 
■ 1 - 1 
• 0 i k ---+ expa11d 
·- .... -... --------..... -.... -----------... ---.. -----... --... .' 
► 
~ -:i1htj 
a a b c d c c a 
~-~ a a ~ C d C C a 
i chars to replace 
{1tf!) [rift] 
T .,....., a a Q £ d c c a 
i i chars to repl ace 
I- - - - - - - - - - - - - - - - - • - - - - - - .. - ., .. .. - - .. - .. - - - .. "" - - - - .. - .. I 
highest_freq • 2 
num_chars_to_replace c window_length - highest_freq 
" 2 - 2 
c 0 s k--+ expand 
highest_freq • 2 
num_chars_to_replace • window_length - highest_freq 
• 3 · 2 
• 1 s k -+ expand : 
--------- ---------- ------ -----------------------
---- --------------- ------ --- . 
highest_freq • 2 ' 
num_chars_to_replace 2 window_length - highest_freq ' 
= 4 - 2 
: 2 5 k--+ expand 
Once the window expands to the fifth character ('d'), it will contain 3 characters that must be 
replaced to make the window uniform. Since we can only replace up to k = 2 characters, the 
window is invalid. So, we shrink the window: 
llipJ ~ 
·~"'~CC i i i chars to replace 
a I 
I 
1 
highest_freq = 2 : 
num_chars_to_replace ~ window_length - highest_freq : 
= S · 2 
• 3 > k-+ shrink ' • •••• - • - - • • • - - - •• - • - - - - • - - - - •• - - - - - ••• - • - • - - • - - _I 
or) (rTt) 
;(~-;a~~~~~ C C a 
~1''§,."f r 
' : highest_freq = 2 X : 
• ... - - -- .. - - ---- --- --- .. , 
chars to replace 
Notice that after shrinking the window, the value of highest_freq is still 2, which is no longer 
correct. Recall that our current method for updating highest_freq only increases it when en­
countering a character with a higher frequency, meaning it cain only remain the same or increase, 
but it can never decrease. 
one way to work around this is to develop a new method for updating highest_freq that ac­
curately decreases it when the highest frequency in a window decreases. However, our goal is 
to find the longest substring that meets the condition, so shrinking the window might not even 
be necessary. The crucial point here is that when we find a valid window of a certain length, no 
shorter window will 1provlde a longer uniform substring. 
I 
This means we can just slide the window Instead of shrinking it whenever we encounter an invalid 
window, effectively maintaining the length of the current window. 
With this observation, we should correct our previous logic: 
Longest Uniform Substring After Replacements I 97 
• If the window satisfies the condition: expand. 
• If the window doesn't satisfy the condition: slide. 
Let's correct the action taken in the first invalid wihidow above tiy sliding instead of shrinking. Then, 
we can continue processing the rest of the string . 
~ ~ 
------------------~••••---••••- I • ' highest_freq a 2 
-"~~c ca i i i 
, num_chars_to_replace .. window_lehgth - hiJhest_freq 
• 5 - 2 
• 3 > k----+ slide chars to replace 
◄-- - - - - - - - - - - - -- - - - - - - - .. - - - - - - - - - - - - - - - - - - .. --- - • __ 1 
-~ ~ 
,----------• -• - -- - _ _, __ I 
highest_freq • 2 , 
a~"'-• ca i i i 
' num_chars_to_replace .. window_length • highest_freq : 
• 5 - 2 
= 3 > k ~ slide chars to replace , ... - -- .... - - -- -- --- - --- - ---- - - - -- -- -- -- -- ---- - .... ---·! 
.. ~r1 ;~rt1 
- - ---- - ·-- - ----------- ◄ 
a a ~ c Q c c a 
i i chars to replace 
' highest_freq., 3 
, num_chars_to_replace • window_-length - highest_fll~ 
,. 5 - 3 
• 2 ~ k -t expand 
. ---- - - - --- .. -.. -.. --- -- . -.. --.... -- -.. ---------... ·----. ' 
The above window is the final window because we cannot expancl or slide it any further. The 
longest valid window encountered during this process is a window of length 5. 
Implementation 
def longest_uniform_subs,tring:._after_re ,placements(s : str, k: int) ·> int: 
freqs = {} 
highest_freq = max_len = 0 
left = right = 0 
while right< len(s): 
'Update the frequency of the character at the right pointer 
# and the highest frequency for the current window. 
freqs[s[right]] = freqs.get(s[right], 0) + 1 
highe~t_freq = max(highest_freq, freqs(s[right]]) 
# Calculate replacements needed for the current Window. 
num_chars_to_replace = ( right - le-ft + 1) - highest_freg 
# Slide the window if the number of reptaoements needed exceeds 
# 'k '. The right pointer always gets advanced, so we jus,t need 
# to advance 'left'. 
if num_chars_to_replace > k: 
# Remove the character at the left pointer from the hash map 
98 I chapter 5. Sliding Windows 
# before advancing the left pointer. 
freqs(s[left]] -= 1 
left+= 1 
# Since the length of the current window increases or stays the 
# same , assign the length of the current window to 'max_len' . 
max_len = right - left+ 1 
# Expand the window. 
right+= 1 
return max_len 
Complexity Analysis 
Timecomplexity: The time complexity of fongest_uni form_substring_after _replacements is 
O(n), where n denotes the length of the input string. This is because we traverse the string linearly 
with two pointers. 
Space complexity: The space complexity is O(m), where m is the number' of unique characters in 
the string stored in the hash map freqs. 
Longest Uniform Substring After Replacements I 99 
100 I Chapter 5. Sliding Windows 
► 
II 
Binary Search 
Introduction to Binary Search 
Let's say you have a standard, hard-copy English dictionary, and you want to find the definition of 
the word 'internet.' How could we do this? 
One approach is to flick through it page by page, until reaching the page with 'internet. ' But this 
is inefficient, and realistically, you're more likely to immediately open a page somewhere in the 
middle. 
Let's say you do this and land on a page of words beginning with 'M.' Realizing that 'internet ' is 
somewhere to the left of 'M' in the alphabet, you open a page somewhere between the letters 
'A' and 'M.' You continue this process of checking if 'internet' is to the right or left of the current 
page, and narrowing the search down until you find the correct page. With this method, you've 
significantly reduced the number of p~ges to be searched , in contrast to linearly turning every page 
in order. This is the fundamental concept of binary search. 
turn to a "r turn to a 
H, , , M, •• page between 
F, • • f, • • page between 
11 ••• M ••• A and M. F. •. F .. . F and M. 
f '1} r---
I ... i:: .. ::, 
Internet Q. .. 
M .. , M ••• F ... F ••• 
.... 
I ... ~ .. 
' 'II' ;J" 
Implementing Binary Search 
Binary search is an algorithm that searches for a value in a sorted data set. 
Even experienced developers can find it quite tricky to implement binary search correctly because 
"the devil's in the detail." 
• How should the boundary variables left and right be initialized? 
• Should we use left < right or left ~ right as the exit condition in our while-loop? 
• How should the boundary variables be updated? Should we choose left = mid, left = mid 
+ 1, right = rnid,orright = mid - 1? 
This chapter offers clear, intuitive guidance on how to master these challenges, and confidently 
handle even the trickiest edge case. 
I 101 
To begin any binary search implementation , do the following : 
1. Define the search space. 
2. Denne the behavior inside the loop for narrowing the search space . 
3. Choose an exit condition for the while-loop. 
4. Return the correct value. 
Let's break down these steps. 
1. Defining the search space 
The search space encompasses all possible values that may include the value we're searching~· 
For instance, when searching for a target in a sorted array, the search space should cover the entire 
array, as the target could be anywhere within it. This is illustrated in the array below, where the 
left and right pointers define the search space: 
i lrt i 
[ 1 3 4 9 10 12 14 
[r-irt) 
17 20 ] 
1------ search space---------< 
2. Narrowing the search space 
Narrowing the search space involves progressively moving the left or right pointer inward until the 
search space is reduced to one element or none. 
At each point in the binary search, we need to decide how to narrow the search space. We can either: 
• Narrow the search space toward the left (by moving the right pointer inward): 
• Narrow the search space toward the right (by moving the left pointer inward): 
_______ [ lrt J .. - -, -.J 
[------ - -- . . 
Using the midpoint 
We decide whether to move the left or right pointer based on the value in the middle of the search 
space, indicated by the midpoint variable (mid). 
• • • 
The main question to ask at each iteration of binary search is: Is the value being searched for to the left or the right of the midpoint? 
Here's the general idea: if the value we're looking for is to the right of the midpoint. narrow the 
search space toward the right. Otherwise, narrow the search space toward the left 
To narrow the search space towards the right, there are two options: 
102 I Chapter 6. Binary Search 
•left= mid+ 1 
r 11
t i i~ri ~ . _________ is~}{ 1ytJ (rirt) 
[ • • • • • ] left = nud + 1 > [ • - "' - -.> • • • ] 
We do this if the midpoint value is definitively not the value we're looking for and should be 
excluded from the search space. 
•left= mid 
~ [119t) (rirt) ----- [ l~~ ~id) (rirt) 
[ • • • ] left - mid > [ ,-- ->~ . . . . ] 
We do this if the midpoint value itself could potentially be the value we're looking fo:r and 
should still be included in the search space. 
The exclude/include logic applies when narrowing the search space towards the left, as well (i.e., 
between right = mid - 1 and right = mid). 
Calculating the midpoint 
In most cases , the midpoint is calculated using mid = (left + right) / / 2 in Python.1 To lower 
the risk of integer overflow , mid = left + ( right - left) / / 2 is preferred in many other lan-
guages. 
3. Choosing an exit condition 
Choosing an exit condition for when the while-loop should terminate can be tricky. Our choices 
are primarily between left < right and l ,eft s right. Both conditions are applicable in differ-
ent situations. 
• When the exit condition is left < riglht, the while-loop will break when left and right meet.
2 
• On the other hand, left i right ends once left has surpassed righl 
'while left< right' ends 
once left== right 
~~ • • • • 
'while left~ right' ends 
once left> right 
[ri~t][ lrt] 
• • • 
When the left and right pointers meet after exiting the left < right condition, both converge to 
a single value. This is the final value in the search space after the binary search process is complete. 
This will be the exit condition we use throughout this chapter. 
4. Returning the eorrect value 
As previously mentioned, the while- loop terminates once we've narrowed the search space down 
to a final value (assuming no value was returned during earlier iterations), pointed at by both left 
and right: 
~,ht) 
[ _,.._---- . ----] 
In rare cases, we calculate the midpoint differently, such as when doing an upper•bound binary search. The details 
are explained In the First and Last Occurrences of a Number problem. 
There are some rar,e situations where left and right will cross, which is also explored in the First and Last Occurrences 
of a Number problem. 
Introduction to Binary Search I 103 
-
This final value is the answer we're looking for, assuming a valid answer exists . 
Time Complexity 
The time complexity of the binary search is O(log(n ) ). where n is the number of values in thesear,h 
space. The algorithm is logar ithmic because, in each iter-ation of the algorithm , it divides the search 
space in half until a single value is located, or no value is found . This reduction by half in each step 
is characteristic of logarithmic behavior . 
Real-world Example 
Transaction search in financial systems: In financial systems. a binary search can be used to quickly 
find a transaction or record by narrowing down the search range, as the data is typically stored 
in order. This makes it efficient to retrieve spedfic entries without search ing through the entire 
database. 
Chapter Outline 
Binary search has many applications , and we explore a range of problems covering various uses. 
( Binary Search) 
• ·······-···---•·••·· ...... -·-----·----· -···--... ---· ----..... ··-.... . - . . . . . 
~ ~ 
, -- --- -- -- ---- , , -~ 
I I I 
: Sorted Arrays : Non-intvitive Search Space 1 
, - Cutting Wood - First and Last Occurrences of 
a NUlllber 
- Find the Insertion I11dex 
I I 
- Local. l"laxima in Array (BONUS PDF) 
- Wei ghted Random Selection (BONUS PDF) 
I 
·--------------------------· 
' - - - - - - - - - - - - - - - - - - - - - - - - - - - ____ 1 
.----------·-------------------· ---······---------···---------------------: . . 
V * ,------------------- -----, I I I I 
: Partiat\y Sorted ArreY$ : 
, - find the Target in a Rotated • 
I I 
, Sorted Array 1 
I I 
I ftU1.tipl.e Arrays I 
: - Find the l"ledian From Two Sorted : 
I Arrays (BONUS POF) : 
I 
, ___ -- --- ------ ----- -- ---_, ' - --- - - - --- -- --- ---- ------_, 
, --- -- -- --- ------ - - ---, 
194 I Chapter 6. Binary Search 
I 
: NatriX 
, - Hatrix Search (BONUS PDF) , 
I I , ____ __________________ , 
► 
Find the Insertion Index 
You are given a sorted array that contains unique values, al·ong with an integer target 
• If the array contains the target value, return its index. 
• Otherwise, return the insertion index. This is the index where the target would be itit 
were inserted in order, maintaining the sorted sequence of the array. 
Example 1: 
j Input: nums = [1, 2, 4, 5, 7, 8, 9], target= 4 
1 Output: 2 
Example 2: 
I 
Input: nums = [1, 2, 4, 5, 7, 8, 9], target = 6 
Output: 4 
Explanation: 6 would be inserted at index 4 to be positioned between 5 and 7: [1, 2, 4, 
5, 6, 7, 8, 9]. 
Intuition 
The goal of this problem varies depending on whether the sorted input array contains the target 
value or not. If it does, we should return its index. If it doesn't, we return its insertion index. 
case 1 - target exists in array: case 2 - target not in array: 
target= 4 target= 6 
[ 1 2 4 ) 5 7 8 9 ] [ 1 2 4 5 7 8 9 ] 
0 1 2 3 4 5 6 0 1 2 3 4) 5 6 
i insertion index 
When the target doesn't exist in the array, we observe the insertion index is found at the first value 
in the array greater than the target, as can be seen in the second diagram above, where the first 
value larger than the target of 6, is 7. 
S'ince we don't know if the target exists in the array before we start looking for it, we can combine 
both cases by finding the first value greater than or equal to the target. This gives us a universal 
objective regardless of whether the target is in the array or not. 
As the array is sorted, we can use binary search to find the desired index. 
Binary search 
In this binary search, we're effectively looking for the first value that matches a condition, where 
the condition is that the number is greater than or equal to the target. Let's visualize which values 
of the array meet this condition and which don't: 
Find the Insertion Index I 105 
-
:- -~u_m_s_[i) .?; target ? : 
1._ - - - - - - - - - - - - - - - - - - - - -
target = 4 target = 6 
[ 1 2 4 s 7 8 9 ] [ 1 2 4 5 7 8 9 1 
0 1. 2 3 4 5 6 0 . 1 2 3 4 5 6 
J, l l J. 
j 
l l l I l l L ..... ..., ...... ,,,., 
[ F F T T T T T ] [ F F F F T T T ] 
From this diagram, we can see the value we want t o find is effectiv e ly the lower bound of values 
that satisfy this condition : 
[ F F ._t i T T T T ] 
i lower 
bound 
[ F F F F T i T 
i lower 
bound 
T ] 
Note that finding the lower bound is equivalent to finding the leftmost value . With this in mind. 
l.et's come up with an algorithm . 
First , define the search space. If the target exists in the array, it could be located at any index 
within the range from O to n - 1 . However. if the target is not in the array and is larger than aU 
the elements , its insertion index is n. Therefore , our search space should cover all inde,xes in,the 
range [O, n]. 
To figure out how we narrow the search space, let's first explore an example array that contains 
the target, then dive into an example where the array doesn't contain the target. 
Targf,!t exists in the array 
Consider searching for target value 4 in the follow ing sorted array . 
[ llf't) 
[ 1 2 
0 1 
4 
2 
5 
3 
7 
4 
8 
5 
[ r-i!h't) 
9 ] , 
6 7 
target= 4 
Initially -, the midpoint is positioned at element 5, which is a number that satisfies our condition of 
being greater than or equal to the targe t. This means the lower bound is either at this midpoint, or 
to its left since the lower bound is the leftmost value that satisfies the condition. 
So,. narrow the search space toward the left, while including the midpoint (i.e., right .. mid~ 
[lift) 
[ 1 2 
0 1 
{4,} ~ 
(riiht) 
----------------------- ·----5 ] 
I I 
7 8 9 I nums[mid] ~ 4 --+ right "" mid I 
2 
1 
-------------- -------- ------
t 
3 4 5 6 7 
{ lrt} 
[ 1 2 
0 1 
106 I Chapter 6. Binary Search 
► 
Now, the midpoint is positioned at element 2. The lower bound should be a value greater than or 
equal to the target (4), which means the current midpoint is too small. To look for a larger value, 
we need to search to the right cf the midpoint. 
so. narrow the search space toward the right while excluding the midpoint: 
~~ 
[ 1 2 
0 1 
,' 
(rittJ 
4\ 5 
Z 3 
2 3 
(J ] 
----------- -- ------- ---------- -' ' , nums[mid] < 4 ~ left = mid + 1 1 
·- - -- - ---- --- - - ---- ---- - --------' 
13 
Now, the midpoint is positioned at element 4, which satisfies the condition of being greater than 
or equal to the target. So, narrow the search space toward the left while including the midpoint: 
f lef?Yd ( /ght J 
[ l 2 "4 ) 5 7 ;; C} ] 
----------------------------' I 
1 nums[mid] 2 4--+ right= mid 1 , _________ _ ___________ _______ J 
2 3 
[ 1 
Once the left and right pointers meet, the lower bound is located, which is the first value greater 
than or equal to the target. Now, we just return left to return this value's index. 
Target doesn't exist in the array 
Let's test the above logic in the following example where the target is not in the array: 
I llt) 
[ 1 2 4 
0 1 2 
[ 1 
0 
~ 
5 
3 
7 
2 
1 
4 < 
____________ }11t) 
, ~ '~ 
[ 1 
~ 
- 4 ,- 7 .I. ,::, 
4 
4 
2 
8 
5 
8 
5 
5 
3 
I r-itt l 
9 ] 
6 
[r-irt) 
9 ] 
6 
7 8 , target= 6 
4 . 5 
9 ] 
6 7 
~--------~---------------------I I 
I nums[mid] < 6 ~ left = mid + 1 1 
' 
I 
7 --- --- -------------------------
7 
Find the Insertion Index I 107 
r 
[ 1 
[ l L 
i 1rt1{
1
d) 
7 8 
4 S 
1 ,-1ft 1 
9 ] 
6 7 
~----J. ~- ' , 
:-. 7 8 ·.::;- ] 
;"4 5 
( lef(1jtd I j'ght) 
:- 7 8 
4 5 
( lef~,}yght) 
] 
- ......,-... 
::, 7 6 ' ] 
4 
----- ------- -------- --------, 
; nums (mid] ~ 6 ---,> right = mjd : 
·- - - - - - - -- - - - - -- - - - - ---- --- --
------------------ ---------~ 
: nums [mid] ~ 6, ---+ right = mid : 
·-- ----- ------- -- ----- -- -----
As we can see, by the end of the binary search , we've narrowed down the search space to a single 
value, identifying index 4 as the insertion index. Return left. 
Summary 
For clarity, let's summarize the two main scenarios we encounter while narrowing down the search 
space. 
case 1: The midpoint value is greater than or equal to the target, indicating the lower bound is 
either at the midpoint. or to its left. In this case, we narrow the search space toward the left, 
ensuring the midpoint is included: 
I 
if nums[mid] I i target: 
right= mid 
[ lrt) ~ 
(rir t J 
[ 1 2 !1 5 7 8 9 ] 
e l 2 3 4 5 6 7 
11ift 1 ~ I..;------------ -....... 
[ 1 2 4 , 5 . .. '.:, ] . .,, 
e l 2 3 -
case 2: The midp,oint value is less than the target. indicating the lower bound is somewhere to the 
right. !In this case, we narrow the search space toward the right. ensuring the midpoint is excluded: 
10g l Chapter 6. Binary Search 
► 
L 
if nums[mid] < target: 
left = mid + 1 
~ l•rl (rift) 
[ 1 2 4 5 7 8 9 ] 
0 1 2 3 4 s 6 7 
---------- (11ft) [r1ft) 
,,- --. ~ 
[ 1 ? -+ '> 7 ,8 ~ 9 ] l 
' 4 5 6 7 
Implementation 
def find_the_insertion_index{nums: List[int], target: int) -> int: 
left, right= 0, len(nums) 
while left< right: 
mid= (left+ right)// 2 
# If the midpoint value is greater than or equal to the target, 
# the lower bound is either at the midpoint, or to its left. 
if nums[mid ] >= tar get: 
right = mid 
# The midpoint value is less than the target, indicating the 
# lower bound is somewhere to the right. 
else : 
left= mid+ 1 
return left 
Complexity Analysis 
Time complexity: The time complexity of find_the_insertion_index is O(log(n)) because it 
performs a binary search over a search space of size n + 1. 
Space complexity: The space complexity is 0(1). 
Find the lnserti.on Index I 109 
First and Last Occurrences of a Number 
Given an array of integers sorted in non-decreasing order, return the first and last indexes of a target number. If the target is not found. return [ -1, -1] . 
Example 1: 
I 
Input nums = [1, 2, 3, ~, 4, ~, S, 6, 7, 8, 9, 10, 11), target = 4 
Output. [3, 5) 
Explanation: The first and last occurrences of number 4 are indexes 3 and 5, respectively. 
Intuition 
A brute-force solution to this problem involves a linear search to find the first and last occurrences 
of the target number. However, since the array is sorted, we can try searching for these two occurrences using binary search. 
The challenge of using binary search here is that we need to find two separate occurrences of the same number. This means that a standard binary search alone isn't sufficient. 
To help us find a solution, it's important to understand that the problem is effectively asking us to find the lower and upper bound of a number in the array: 
[ 1 
e 
2 
1 
3 
2 
4 4 
3 4 
J, 
lower 
bound 
4 
5 
J, 
upper 
bound 
5 
6 
6 
7 
7 
8 
This indicates we can solve this problem in two main steps : 
8 
9 
1. Perform a binary search to find the lower bound of the target. 
2. Perform a binary search to find the upper bound of the target. 
Lower-bound binary search 
9 
10 
10 
11 
11 ] 
12 
To find the start position of the target, let's first define the search space. The target could be 
anywhere in the array, so the search space should encompass all the array's indexes. 
Next, let's figure out how to narrow the search space. At each point in the binary search, there are 
three conditions to consider based on the midpoint value: 
• When it's greater than the target. 
• When it's less than the target 
• When it1s equal to the target. 
In each of these cases, think about where the target is in relation to the midpoint. Note that we're 
effectively looking for the leftmost occurrence of the target value. 
Midpoint value is greater than the target 
If the midpoint value is greater, it means the target is to the left of this number. So, narrow the 
search space toward the left. 
110 I Chapter 6. Binary Search 
7 
.... 
When we do this, we can exclude the midpoint from the search space (i.e., right ,,. mid • 1) 
because its value is not equal to the target : 
~ 
( 1 2 
~ 
3 "4 .t 4 4 5 6 7 8 
[r1Iht) 
9 10 11 ] 
0 1 2 3 4 S 6 7 8 9 10 11 12 
:··n-u~~[~id] > 4 ~ right = mid - 1 · : 
l_ - .. - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - _1 
~ ~ ---------------------,, ---,,. ' , 
( 1 2 3 4 · 4 4 5 6 l r! 9 JO 1:. ] 
0 1 2 3 4 s .,, t J 
Midpoint value is less than the target 
If the midpoint value is smaller, it means the target is to the right of this number . So, narrow the 
search space toward the right. Again, we can exclude the midpoint from the search space (i.e., 
left = mid + 1) because its value is not equal to the target: 
f lr t j i~r1 f rirt) 
[ 1 2 3 4 4 4 s ., 7 (. q .t f:} 11 ] 
0 1 2 3 4 5 
--------------- - --------- . I 
; nums[mid] < 4 ---+ left = mid + 1 1 
,_ - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - _ 1 
---- ~ (rirt) 
~,. .... , 
,, '..J 
[ l 2 !- 4~ 4 4 0 - ·' f.l H} 1i ] ;: •7 u 
3 4 s 1.1 L 
Midpoint value is equal to the target 
Now is when things get interesting. When the midpoint value is equal to the target, there are two 
possibilities: 
1. This is the lower bound of the target value. 
2. This is not the lower bound, so the lower bound is somewhere further to the left. 
We don't know which possibility is true at the moment, so we should narrow the search space 
toward the left to continue looking for the lower bound, while also including the midpoint itself in 
the search space (i.e., right = mid). 
~I •r II r1tt 1 
[ 1 - 4' 4 4 b 
~ 
~ I.) 10 .tl· ] ,:. _, > 
3 4 s 
,,,. ~; 
)1 ~ :. 
--------- ---- -----~- -------- ----1 I 
, nums[mid] == 4 ~ right = mid 1 
'·-- ----------- ---- - --- ----------' 
First and Last Occurrences of a Number I 111 
r ler )[ rrht I 
......... -.. c; <' 7 3 ~ H• 1:1 ] [ 1 2 3 (4,, 4 4 
? 3 4 E. 1 11 l 
Continue this reasoning for the next midpoint as it's also equal to the target: 
( l ef(Xjid I jght J 
[ 1-- 2 - -j 14 1 4 4 
~ 
(, - 8 -~ ·1~~ 1 ] .., , 
"' 3 4 l 
' -------- ---------------- -------- I 
I nums[mid] == 4 ---+ right = mid ' ' ' -------------------- ------------
( lef\,1(/ght) 
[ 
......... -... 
6 -r c- g l . 11 ] 
., 
,t. 3 ~ :~ ,:. $ ~ 
•> 
3 .J -~ 
The final value, once the left and right pointers meet, is the lower bound of the target. 
Upper-bound binary search 
There's a lot of similarity between this and lower-bound binary search . For starters, the search 
space is identical. Additionally, the cases when the midpoint value is greater than or less than the target are handled the same. This makes sense because, in both binary searches, we're seeking the 
same target value. So, when the midpoint value is not equal to the target, the actions we take will be the same as the actions taken in the lower-bound b;nary search . 
The difference in logic occurs when the midpoint is equal to the target , as we're now looking for 
the rightmost value of the target, instead of the leftmost value . As such, let's just focus on the 
logic for when the midpoint value is equal to the target . 
Midpoint value is equal to the target 
Similar to lower-bound binary search, there are two possibilities: either this is the upper bound, or 
it's not Again, we're not sure which is true. So, let's narrow the search space toward the right 
to continue looking for an upper bound while including the midpoint in the search 5,pace (i.e., 
left = mid): 
( lit lmr)[rlht) 
( --3.--2-; 4 4 f4 G C . ,, - 7 
,-, .,., c; 1-0 
~ I l- ] 
t· 3 4 s ,. • J 1 
I ----- ---------- ----- -----------nums[mid] 
I 
1 -- 4 -+ left = mid I 
' I ----------- ---- --- -------------
[ ler I[ riht I 
,-'..J 
[ 1 - 2->- -· 4 4 ~ , :>--f: .., e 1c ll J 
t !J ~ 
~- 4 5 . . . 
When we continue this logic for the next midpoint values, we notice something peculiar happen: 
112 I Chapter 6. Binary Search 
pa 
~ 
[ 1 i'.. i" Ll 4 4 } s- r, ,, ., ., ,, 
I B : 1 ] 
4 5 ~ 
1••--•-- I 
, nums [mid] == 4 ---+ left = mid : ·---- ----------- -- ----------- ---
[ ler u rrt l 
[ 1 ~ 4 4-,. 
4 S 
J -b----7--3 -9--1~- :'.:-1-] 
~,,i i 1 L, 
( 1ef~J1d I rlht l 
[ l 2 3 .! 4 '4 6 7 6 -9 - 1., 11 ] 0 
\ 4 5 l 1 '; 
---~-------------·- --- - - I , nums[mid] 4 left mid I 
I -- ---+ = 
I 
I ---------------------- --- --
( lel )I rtt) 
'l. <l 4 4~ 
,-
7 ~ '?. l (I 1J ] [ " 2 
"; - ,, 
1 
4 5 
It looks like we just got stuck in an infinite loop, where the position of the left pointer keeps getting 
set to mid when they're both at the same index. Why does this happen? 
Debugging the infinite loop 
When the left and right pointers are right next to each other, mid ends up being positioned where 
the left pointer is: 
~[rTtJ 
[ . . ] mid= (left+ right)// 2 ) [ . . ] 
Since one of our operations is left = mid, we get stuck in an infinite loop where left and mid 
are continuously set to each other's positions, which means progress cannot be made. The reason 
this wasn't a problem during lower-bound binary search was that we never had left = mid as an 
operation in the logic. One way to avoid this issue is by biasing the midpoint to the right. 
When the midpoint is biased to the right, we a,void an infinite loop during upper-bound binary 
search. 
• We no longer need to worry about the left pointer since mid is now being positioned at the 
right pointer when the search space has two elements. 
• We won't encounter any infinite loops with the right pointer because it never gets set to the 
midpoint's position, as we use right = mid - 1. 
A right bias of the midpoint can be achieved using mid = (left + right) /l 2 + 1: 
First and last Occurrences of a Number I 113 
~(rJhtJ 
[ . . J 
Now, performing left = mid allows us to properly narrow the se arch space. 
I As a general rule, in upper-bound binary search . we should bias mid to the right. 
Let's apply this change to the same example and see what happens : 
r l:f X "'t I r:iht I 
[ -.! 2 -3 4 4 4 - t., ,:-,. :). 1~ l l ] 
<" 3 4 s 
------------------------------- , 
; nums[mid] == 4 -+ left = mid 1 
, _ - - - - - - - ~ - - - - - - - - - - - - - - - - - - - - - - t 
( le\ I 11lr7ght) 
[ 1- L. ::: L' --...4 4 · ,::- 7 (: Q ll 'I • ] - .... _ 
; 4 5 ~ 
,- ----- ' 
• nums[mid] == 4 -+ left = mid , 
I I 
----------------- --------------
( lef\) '(/ght) 
,-'.J - ~ 
~ '7 
] [ 1 . 3:-- 3- 4- _ .:., _4 .:- '..;, : =' .t- --
' 
..:.. 5 l 
As we can see, we've avoided an infinite loop, with the left and right pointers meeting at the upper 
bound of the target. 
If the target doesn't exist 
The last step in both algorithms is to check that the final values located are equal to the target 
If the target does not exist in the array, the final values in both binary search algorithms won't be 
equal to the target. In this case, we should return - 1. 
Implementation 
def first_and_last_occurrences_of_a_number(nums : List[int], 
target: int) - > List (int] : 
lower _bound = low.er _bound_binary_search{nums, target) 
upper_bound ~ upper_bound_binary_search(nums, target) 
return [lower _bound, upper_bound] 
def lower_bound_binary_search(nums: List[int], target: int)-> int: 
left , right= 0, len(nums) - 1 
while left< right: 
114 J Chapter 6. Binary Search 
► 
mid= (left+ right) // 2 
if nums[mid] > target: 
right= mid - 1 
elif nums[mid] < target: 
left= mid+ 1 
else : 
right= mid 
return left if nums and nums[left] == target else -1 
def upper_bound_binary_search(nums : List[int] , target: int) -> int: 
left, right = 0, len ( nums) - 1 
while left < right : 
# In upper-bound binary search , bias the midpoint to the right . 
mid= (left+ right)// 2 + 1 
if nums[mid] > target : 
right= mid - 1 
elif nums[mid] < target : 
left= mid+ 1 
else: 
left= mid 
# If the target doesn't exist in the array, then it's possible that 
# ' left= mid+ 1 ' places the left pointer outside the array when 
# 'mid== n - 1' . So , we use the right pointer in the r eturn 
# statement inst ead. 
return right if nums and nums[right] == target else -1 
Complexity Analysis 
Time complexity: The time complexity of both the lower _bound_binary_search and 
upper _bound_binary_search helper functions is O(log(n)), where n denotes the 1length of the 
input array. This is because each function performs a binary search over the entire array. There­
fore, first_and_last_occurrences_of _a_number is also O(log(n)) because it calls each helper 
function once. 
Space complexity: The space complexity is 0(1). 
Interview Tip 
------------------------------------------- -------------------
Tip: Always test your algorithm. 
-·o· --. . • 
Binary search can be a tricky algorithm to implement. The best way to uncover unexpected 
errors is to test your code. The infinite loop encountered during the upper-bound binary search 
problem is quite easy to miss while designing the algorithm. If you're unable to recognize this 
issue during implementation, manual testing can help reveal it. In binary search, an infinite 
loop can be uncovered when testing a search space that contains just two elements, similar to 
what we did in the explanation. 
\ 
I 
I 
I 
------ ---------- ----------- -------------------------- --------- ---- ' 
First and Last Occurrences of a Number I 115 
---
I 
Cutting Wood 
You are given an array representing the heights of trees, and an intege ir k representing the 
total length of wood that needs to be cut. 
For this task, a woodcutting machine is set to a certain height, H. The machine cuts off the 
top part of all trees taUer than H, while trees shorter than H remain untouched. Determine 
the highest possible setting of the woodcutter (H) so that it cuts at least k meters of wood, 
Assume the woodcutter cannot be set higher than the height of the tallest tree in the array. 
Example: 
height 
8 
7 
6 
5 
4 
tv: 
1 
5 
H = 3 
e ._.__0____._ .......... _1 ...... _,__2__.__....__3 ___ i 
I 
l Input heights = (2, 6, 3, 8], k = 7 
I Output : 3 
Explanation: The highest possible height setting that yields at least k = 7 meters of wood is 
3, which yields 8 meters of wood. Any height setting higher than this will yield less than 7 
meters of wood. 
Constraints: 
• It's always possible to attain at least k meters of wood. 
• There's at least one tree . 
Intuition 
At first, it might strike you as strange that this problem is in the Binary Search chapter. The given 
input array isn't necessarily sorted, so how is binary search applicable here? Well, this is an example 
of a common application of binary search, where the search space does not encompass the Input 
array. 
Let's consider a visualization of four trees of heights [2, 6, 3, 8] and assume k = 7: 
116 I Chapter 6. Binary Search 
.... 
height 
8 
7 
6 
5 
4 
3 
2 
1 
0 0 1 2 3 i 
The tallest tree above has a height of 8. So the height setting, H can be set to any height between 
Oand 8. 
• The most amount of wood is cut at H = 0, where all trees are cut from the bottom. 
• The least amount of wood is cut at H = 8, where no wood is cut at all. 
height most wood cut: 19 height least wood cut: 0 
8 
7 
6 
5 
4 
3 
2 
1 
/jvH=881---------,~~ 
7 
f H = e 0 L..t:,;~L-~~1....~~-..1:.:.:~➔ i 
6 
s 
4 
3 
2 
1 
01-L-c-1-....L..-l.-.L-....1..--~~1 
0 1 2 3 
Gradually increasing the height setting of the woodcutter from H =-Oto H = 8 yields less and less 
wood, and our goal is to find the highest value of H that gives us at least k meters of wood. 
Determining if a height setting yields enough wood 
we need a function that determines if any given height setting H yields at least k met,ers of wood. 
Let's name this function cuts_enough_wood(H, k), which will calculate the total wood obtained 
by cutting the trees taller than H, and return true if this total meets or exceeds k. Below is a visual 
representation of how to determine if a height setting of 3 yields enough wood in the example: 
Cutting Wood I 117 
◄ 
cuts_enough_wood(H = 3, k = 7) : 
@ meters 
height 
8 e meter s e mete rs 
7 
6 ---------- - - -- - ' : wood_collected ~ 3 + f s , 
I 5 
4 , _____ _ __ ______ = s ~ _k ~ return True_: 
3 
2 
l 
0 
1 3 
Applying this function to all possible values of H (from O to 8) gives us the outcome below, where 
heights Oto 3 yield at least k meters of wood and heights 4 to 8 are too high and don't yield enough, 
Note t hat here, we visualize which H values make the function cuts_enough_wood returntrue,a·nd 
which will result in false. 
[True) (True) (True] ( True) (False) (False) [False) (False) (Fals~J 
H=0 H=l H=2 H=3 H=4 H=S H=6 H=7 H=8 
We could call cuts_enough_wood on each value of H from Oto 8 until we reach the highest value 
that still causes cuts_enough_wood to return true. However , a key observation is that the above 
sequence of boolean outcomes is effectively a sorted sequence , since all true outcomes are posi• 
tioned before false ones. 
As this is a sorted sequ.ence, we should try using binary search. 
Binary search 
The goal is to find the last value of H that cuts at least k meters of wood . In other words, we're 
looking for the upper bound value of H that satisfies this condition . 
(True) (True) (True] (True] (False) (False) [False] (False] [False) 
H=0 H=l H=2 H=3 H=4 H=S H=6 H=7 H=8 
t upper 
bound 
As such, we should use upper-bound binary search. This means we'll need to calculate the mid• 
point using mid = (left + right) // 2 + 1, as mentioned in the First and Last Occurrences of 
a Number problem. 
Let's first define the search space. Our search space should encompass all values of H between o 
and the height of the tallest tree in the anay, as these are all possible answers. 
To figure out how to narrow the search space, let's use the exampl
1
e below, setting left and right 
pointers at the ends of the search space: 
118 I Chapter 6. Binary Search 
► 
~ ---------------'~ ------ ---- - - - 8F (frue] [ True J ( True J (.:rru0 (False] [False) ~ al~e) (Fals~ (_False) 
H=0 H=1 H=2 • H=3 1 H=4 H=S H=6 H=7 H=8 
Initially, the midpoint is set to H = 4. When we call cuts_enough_wood(4, k), it ret urns false. 
This means the height setting is not yielding enough wood and is, hence, set too high. To n nd a 
lower height setting , we should narrow our search space toward the left : 
~ ------------ -· C¥ ,_ __ ,--......... -~- ~ [!ru~ [ True J ( True ) ( True } [False] (F~ls!) (false) [False] ~alse} 
H=0 H=l H=2 H=3 .J H=4 H=S H=6 H=7 H=8 
-------- ----------------- 1 
: cuts_enough_wood{4) =False : 
I 1 
: -+ right = mid - 1 : 
~-------------------------(rifiJ __ __________________ _ 
~, ~ , 
--- --~ -=---- {- --- --- ___ , ~'---'---
(!rue ) [ True J ( True ) (True j _F d s~ j l r ci l !, -J ; r :32. !, ~' [F .,±1, ,'J Ji)~ .,~; 
H=0 H=l H=2 H;;:3 J H:=4 H~5 H"'o tl-=7 H=8 
The next midpoint is set to H = 2. When we call cuts_enough_wood(2, k), it returns true. This 
means the upper bound is either at the midpoint or to its right , as the upper bound is the rightmost 
height setting t hat cuts enough wood. 
So, narrow the search space toward the right whi1le including the midpoint: 
c1rtJ ~ 8F 
• - ~ (---, ,-------,. ,--~ ,·:-.:;----i r--:--r:;:::::lT e [True)( rrue]( TrueJ r;:i ' .-o 1Fet 0 j F2 .1: -, ,-,,·pj -. J · o) ~ '---- ,__ _ __. : .,.1....,_1 l .,.... ., . '-' ,,hj :: L' z~--~J 
H=0 H=1 H=2 H=3 h=-4 rl=5 H=6 H=7 H=8 
, ••-•-----•- I 
: cuts_enough_wood(2) = True : 
I I 
, -+ left .. mid • 
I I 
·----------- --------------
The next midpoint is set to H = 3. When we call cuts_enough_wood(3, k), it returns true. So, 
narrow the search space toward the right while including the midpoint: 
Cutting Wood I 119 
~~ 
~l -_-_---:--;----,r=->~[ True ]'( T~ue ) -_ ___.__:.---,-.:_;...~=-+~::-::;-,;--;:-----;-r- -+-~~--=-- t:""" 
!-l .l H=2 H=3 h S 
t ' 
: cuts_enough_wood(3) = True : 
: -+ left • mid ' 
~-------------------------
, -~ 
~':"'-::-:,....--.---r---:_-----=-·_-c,_-( True }-.___-.....;-_::;_::~..c.:.:..;· :....,--~ :'-=-~:;--;-'----=:c:-,--,-,-__... 
- 4 H=3 
Once the left and right pointe rs meet. we have located the upper bound height setting that yields 
at least k meters of wood . 
Summary 
Case 1: The midpoint is set at a height that allows us to cut at least k meters of wood, indicating 
the upper bound is somewhere to the right. Narrow the search space to the right whil'e including 
the midpoint: 
I 
if cuts_enough_wood(mid) : 
left= mid l 
llr t ) ~ - ..... ------- ~ ________ ~ 
[ Tru@) ( True ] [ True ) [ True J ( Tru@ J [False] (False) 
H=0 H=l H=2 H=3 H=4 H=S H=6 
-------- [ 11ft ) {rii ht) ,--- -............ 
," '.J 
r-~ - j s; _ [.--T-ru---.e J ( True ) [Fals~] (False) 
i-- '"' )' _1 H ,. H=3 H=4 H=S H=6 
Case 2: The midpoint is at a height that doesn't allow us to cut enough wood, indicating the upper 
bound is somewhere to the left. Narrow the search space to the left while excluding the midpoint: 
120 I Chapter 6. Binary Search 
► 
if not cuts_enough_wood(mid): 
right - mid - 1 
~ ,----a;~-- C¥1 --- --- ~ ( True ] ( True J (False) {False) (False ] (False] [Fa1se ] 
H=0 H=-1 H=2 H=3 H=4 H=S H=6 
lmplementati on 
def cutting_wood{heights: List[int], k: int) -> int: 
left , right= 0, max{heights) 
while left< right: 
# Bias the midpoint to the right during the upper - bound binary 
# search. 
mid= (left+ right) // 2 + 1 
if cuts_enough_wood(mid, k, heights): 
left = m.id 
else : 
right= mid - 1 
return right 
# Determine if the current value of 'H' cuts at least 'k' meters of 
# wood. 
def cuts_enough_wood(H: int, k: int, heights: List[int]) -> bool : 
wood_collected = 0 
for height in heights: 
if height > H: 
wood_collected += (height - H) 
return wood_collected >= k 
Complexity Analysis 
Time complexity: The time complexity of cutting_wood is O(n log(m)), where n denotes the num­
ber of trees, and m de·notes the maximum height of the trees. This is because we perform a binary 
search over the range [ o, m]. Each iteration of the binary search calls the cuts_enough_wood func­
tion, which runs in O(n) time. This results in an overall time complexity of O(log(m)) · O(n) = 
O(n' log(m)). 
Space complexity: The space complexity is 0(1). 
Cutting Wood I 121 
-
Find the Target in a Rotated Sorted Array 
A rotated sorted array is an array of numbers sorted in ascending order, in which:, l)Ortion 
of the array is moved from the beginning to the end. For example, a possible rotation of(1, 
2, 3, 4, 5) is [3, 4, s, 1, 2], where the first two numbers are moved to the end. 
Given a rotated sorted array of unique numbers, return the index of a target value. ff the 
target value is not present. return • l, 
Example: 
I Input nums ,. (8, 9, !, 2:, 3, 4, 5, 6, 7), target = 1 
1 Output: 2 
Intuition 
A naive solution is to iterate through the input array until we find the target number. This strat~ 
takes linear time, and doesn't take into account that the input is a rotated sorted array. Gwen the 
array was sorted before it was rotated, we should figure out how binary search might be Useful in 
finding the target 
First let's define the search space for the binary search . Since the target value could exist anY'Nhere 
in the array, the search space should encompass the entire array . 
Now, let's figure out how to narrow the search space, which is an interesting challenge considering 
the array isn't perfectly sorted . Let's work through this by exploring an example: 
[ 8 
e 
9 1 
1 2 
2 
3 
3 
4 
4 
s 
s 
6 
6 
7 
7 ] , 
8 
target = 1 
Let's set left and right pointers at the boundaries of the array and consider the first midpointYalue: 
~ 
[ 8 9 1 
e 1 2 
l•tJ 
2 3 4 
3 4 5 
5 
6 
( r1tt) 
6 7 ] 
7 8 
In a nom:ial s?rted array, we'd be able t? lo~ically assess whether to search to the left or the right 
of the m1dpo1~t. based solely on the_ m1dp~mt ~alue and the target. In a rotated sorted array, it's 
much less straightforward to determine which side the target value is on. 
To decide whether to narrow the search space toward the left or right of the midpoint, let's visuari 
t~e height of each number in _the array and _pay ~tt~ntion to subarrays ( left : mid] and [■it 
r1•ght] separaitely. Note, we tnclude the midpoint m both subarrays since the midpoint Is Used to 
decide which subarray to narrow the search space towards ; 
122 I Chapter 6. Binary Search 
► 
( lrt i 
[ 8 9 1 
e 1 2 
8 9 
~ 
2 3 4 5 
3 4 S 6 
(rift) 
6 7 ] 
7 8 
4 5 6 7 
asce ndi ng 
Here, we see the subarray [mid : right] is sorted in ascending order. Since it's sorted, we know 
what the smallest and largest numbers in that range are: 3 and 7, respectively . This means we can 
check if the target is in this subarray by checking if it's in between 3 and 7. The target (1) is not in 
this range, so therefore , it must be in the left subarray. 
So, we should narrow the search space toward the left, excluding the midpoint (right = mid -
1): 
( lrt i 
[ 8 9 
(rii:~-----------------. 
1 2 1 - t. C. n 7 ] 
0 1 2 3 
The reason we excluded the midpoint value was because it wasn't equal to the target, and so should 
no longer be considered in the search space. 
Let's continue with the example. 
~'•ti (rirt) 
[ 8 9 1 2 ·- L .; - 7 ] ,, -~- f 
8 1 2 3 ~ 
8 9 
ascending 
This time, the sorted subarray is the left subarray, [left : mid]. So, we can use this subarray to 
check where the target value is. Since the target (1) doesn't fall within the irange between 8 and 9, 
it indicates the target resides in the right subarray. Therefore, we narrow our search space toward 
the right, excluding the midpoint (left = mid + 1): 
_____ 11:f ]lriht] 
,' .... , 
[ '-, I 1 2 . / 7 ] 
2 3 
Find the Target in a Rotated Sorted Array I 123 
jiF 
Again, we excluded the midpoint value (9) as it was not equal to the targ et . 
Finally, we've found the target at the midpoint , so we can return its index (mid) : 
f lei!jid I :?ht) 
[ 8 9 1 2 3 4 0 7 ] 
2 3 
Summary 
From our discussion above, an important strategy emerges : between the two subarrays, [left 
mid] and [mid : right], we can use the sorted one to determine where the target is. 
Before examining the subarrays, let's first compare the target with the value at the midpoint If 
they match, we've found our target at mid. If not, then we decide where to adjust our search 
depending on which subarray is sorted , as detailed in the following two test cases: 
Case 1: the left subarray, [left : mid], is sorted 
• If the target falls in the range of this left subarray , we narrow the search space toward the left. 
• Otherwise , we narrow the search space toward the right. 
Case 1 - [left: mid] is sorted: 
l 
i 
r i ght 
4 5 6 7 
: if nums[left] ~ target 
, ~right= mid - 1 ....... -==,.....,,._,____;;..-.,-,,,_,_ 
, else 
I 
~ left = mid + 1 . ·· 
----~---------------------------
Case 2: the right subarray, [mid : right], is sorted 
• If the target falls in the range of this right subarray, we narrow the search space toward the 
right. 
• Otherwise, narrow the search space toward the left. 
124 I Chapter 6. Binary Search 
, 
Case 2 [mid : right] is sorted: lttt 
mid .,,-----.... ., .. [rt) 
T 
., .. 
/ - , \ 
\ 
\ 
6 7 5 
----------- ----- -----------------' ' , 
: if nums[mid] < target s. nums[right] : ,,_,,,,pY 
' ~ left = mid + 1 - -· •·-- · ·· - · - _ .. ....J-,i..· ==--: ~=-~ 
, else 
~ right = mid - 1 · ·· 6 
-------- ------------- ------------
It's possible to encounter a situation where both su barrays are sorted. In this case, it doesn't matter 
which subarray we use to check where the target is. 
One final thing to note is that the array might not contain the target value at all. In this case, once 
the binary search terminates and narrows down to a single value, we need to check if this value is 
the target. If not, it indicates the target is not present in the array, and we return -1. 
Implementation 
def find_the_target_in_a_rotated_sorted_array(nums: List[int], 
target: int) -> int: 
left, right= 0, len(nums) - 1 
while left< right: 
mid= (left+ right)// 2 
if nums[mid] == target: 
return mid 
# If the left subarray [left: mid] is sorted, check if the 
# target falls in this range. If it does, search the left 
# subarray. Otherwise, search the right . 
elif nums[left] <= nums[mid]: 
if nums[left] <=target< nums[mid]: 
right= mid - 1 
else: 
left = mid + 1 
# If the right subarray [mid : right] is sorted, check if the 
# target falls in this range. If it does, search the right 
# subarray. Otherwise, search the left . 
else: 
if nums[mid] <target<= nums[right]: 
left = mid + 1 
else: 
right = mid - 1 
# If the target is found in the array, return it's index . Otherwise, 
# return -1. 
return left if nums and nums[left] == target else -1 
Find the Target iri a Rotated Sorted Array I 125 
Complexity Analysis 
Time complexity: The time complexity of find_the_target_in_a_rotated_sorted_array is 
O(log(n)) because we're performing a binary search over an array of length n. 
Space complexity : The space complexity is 0(1). 
126 I Chapter 6. Binary Search 
II 
Stacks 
Introduction to Stacks 
Imagine a stack of plates. You can only add a new plate to the top of the stack, and when you need 
a plate, you take the one from the top. It's not possible to take a plate from the bottom or middle 
without first removing all the plates above it. 
1 add plate 
~-~~ 
remove platy 
~~ 
This analogy encapsulates the essence of the stack data structure. Adding a plate to and taking a 
plate from the top of the stack, physically demonstrates the two main stack operations: 
• Push (adds an element to the top of the stack). 
• Pop (removes and returns the element at the top of the stack). 
Llpush(l) 
stack 
urpop 
stack 
LIFO (Last-In-First-Out) 
I ~ I A ~push(2) 
~ push{4) w 
stack stack 
w stack 
wpop 
stack 
Lipop LJ 
stack stack 
Stacks follow the LIFO principle, meaning the most recently added item is the first to be removed. 
This unique characteristic makes stacks particularly useful in various scenarios where the order of 
processing or removal is critical. Here are a few key applications: 
• Handling nested structures: Stacks are a good option for parsing or validating nested struc­
tures such as nested parentheses in a string (e.g., " ( ()) () "). They allow us to process the 
innermost nested structures first due to the LIFO principle. 
• Reverse order: When elements are added (pushed) onto a stack and then removed (popped), 
I 127 
they come out in the reverse order of how they were added . This property is useful for re­
versing sequences . 
• Substitute for recursion: Recursive algorithms use the recursive call stack to manage recursive 
calls. Ultimately, this recursive call stack is itself a stack . As such. we can often implement 
recursive functions iteratively using the stack data structure. 
• Monotonic stacks : These special-purpose stacks maintain elements in a consistent , increasing 
or decreasing sorted order. Before adding a new element to the stack , any elements that break 
this order are removed from the top of the stack, ensuring the stack remains sorted. 
Some examples of the above applications are explored in this chapter. 
Below is a time complexity breakdown of common stack operations : 
Operation Worst case Description 
Push 0(1) Adds an element to the top of the stack . 
Pop 0(1) Removes and returns the element at the top of the stack. 
Peek 0(1) Returns the element at the top of the stack without removing it 
lsEmpty 0(1) Checks if the stack is empty. 
Real-world Example 
Function call management As hinted above, a common rea I-world example of stacks is in function 
call management within operating systems or programming languages. 
When a function is called, the program pushes the function 's state (including its parameters, local 
variables, and the return address) onto the call stack. As functions call other functions, their states 
are also pushed onto the stack. When a function completes, its state is popped off the stac~ 
and the program returns to the calling function. This stack-based approach ensures that functions 
return control in the correct order, managing nested or recursive function calls efficiently. 
128 I Chapter 7. Stacks 
► 
Chapter Outline 
(Stacks) 
'! 
I ••••--•••~•-••••••••••••••••• .. ••• .... ••: 
I : I 
,' ---------~-------------. l ,' V • 
, Nested Structures ' , : Queue , 
: - valid Parenthesis Expression : , : - Impl.ement a Queue Using : 
: - Eval.uate Expression : , Stacks (BONUS PDF) , 
I I ~ I 1 
'------------------------ ' 
, _____________________ , 
---... --... -·--------------------·------------·-................. --·-· ' ' ' ' ~ ~ 
------------------, ,---------------------------, , I 
: DeqlJ8 I 
: - Maximums of Sliding 
Window (BONUS PDF) 
I 
I Honot:Oflic Stack I 
I I 
, - Next Largest Number t .o the Right , 
I I 
' , ---------------------------
I , 
, _________________ _ 
,------ -------- ---------------- - - -------, I I 
, Processing Dupl.icates , 
: - Repeated Removal. of Adjacent Duplicates (BONUS PDF) : 
I I , _________________________________________ , 
This chapter explores a variety of problems, offering detailed explanations for how to use stacks 
in problem solving. Additionally, we briefly introduce queues and deques, which are two data 
structures that share similarities with stacks, but operate on different principles. 
Introduction to Stacks I 129 
Valid Parenthesis Expression 
Given a string representing an expression of parentheses containing the characters ' ( ', ') ', 
' [ ' , ' ] ' , ' { ' , or ' } ' , determine if the expression forms a valid sequence of parentheses. 
A sequence of parentheses is valid if every opening parenthesis has a corresponding clos­
ing parenthesis , and no closing parenthes is appears before its matching opening parenthesis. 
Example 1: 
I 
Input : s = "((]{})" 
Output: True 
Example 2: 
I Input s = " ( [ J {) }" 
1 Output False 
Explanation : The ' ( ' parenthesis is closed before its nested ' { ' parenthesis is closed. 
Intuition 
An early observation is that for each type of parenthesis , the number of opening and closing paren­
thesis must be identical. However, to check if an expression is valid, this observation alone isn't 
enough . For example , the string " ()) (" has the same number of opening and closing parentheses 
but is still invalid. This means we need a way to account for the order of parentheses . ' 
Consider the string " () ". The first parenthesis is opening, and we're waiting for it to be closing. 
Upon reaching the second parenthesis , the first parenthesis gets closed. 
waiting to be closed closes '(' 
J. J, 
( ) ( ) 
0 l 0 1 
Now, consider the string " [ (]) ". When we reach index 1, we have two opening parentheses wait­
ing to be closed. In particular , we expect ' ( • to be closed before ' [ '. The first closing parenthesis 
we encounter is ' ] ' , which does not close ' ( •. Therefore, this string is invalid . 
most recent parenthesis does not close most 
waiting to be closed recent parenthesis 
.J, -1, 
[ ( ] ) [ ( ] ) 
0 1 2 3 0 1 2 3 
The key observation here is that the most recent opening parenthesis we encounter should be 
the first parenthesis that gets closed. So, opening parentheses are processed from most recent to 
least recent, which is indicative of a last-in-first-out (LIFO) dynamic. This leads to the idea that a 
stack can be used to solve this problem. 
Stack 
Here's a high-level strategy: 
• Add each opening parenthesis we encounter to the stack. This way, the most recent paren­
thesis is always at the top of the stack. 
130 I Chapter 7. Stacks 
• When encounter ing a closing parenthesis, check if it can close the most recent opening paren­
thesis. 
o If it can, close that pair of parenthesis by popping off the top of the stack. 
o If not, the string is invalid . 
Let's see how this strategy works over an example: 
( [ ] { ) } 
For each opening parenthesis we encounter, push it to the top of the stack: 
1 { ) top:LJ-( push ( 
stac 
} 
cp 
( [ 1 { ) } 
top,J ~ .J_push [ 
~ 
Next, we encounter a closing parenthesis. Comparing it to the opening parenthesis at the top of 
the stack, we see that it coirrectly dos.es that opening parenthesis . So, we can pop off the opening 
parenthesis at the top of the stack : 
~ ( [ l { ) } 
,- - - - - - - - - - - - - - - - -
l!f '[' is closed by']': : 
I t 
--- - ---- --- ---- - -top: pop 
( 
C 
The next character is an opening parenthesis, which we just push to the top of the stack: 
( [ ] t ) } t op J i J__ push { 
~ 
The next character is a closing parenthesis, ')',which does not close the opening parenthesis at the 
top of the stack,'{'. This means this parenthesis expression is invalid. As such, we return false. 
I I 
{ 
rp 
) } 
t op: w( 
sac 
, '{' is not closed by ')': , 
t I 
, return False 1 
If we've iterated over the entire string without returning false, that means we've accounted for all 
closing parentheses in the string. 
Valid Parenthesis Expression I 131 
Edge case: extra opening parentheses 
We only check for invalidity at closing parenthesis , so we need to perform a final check to ensure 
there aren't any opening parentheses in the string left unclo sed. This can be done by checking if 
the stack is empty after processing the whole input string, as a non-empty stack indicates opening 
parentheses remain in the stack. 
Managing three types of parentheses 
In our algorithm , we need a way to ensure we compare the correct types of opening and closing 
parentheses . We can use a hash map for this , which maps each type of opening parenthesis to its 
corresponding closing parenthesis : 
parenthesis map 
{ } 
[ ] 
( ) 
open closed 
This hash map can also be used as a way to check if a parenthesis is an opening or a closing one: if 
the parenthesis exists in this hash map as a key, it's an opening parenthesis . 
Implementation 
def valid_parenthesis_e xpression(s : str) - > bool : 
parentheses_map = { • ( •: •) ' , • { ': •}', ' [ •: ' ] •} 
stack=[] 
for c ins: 
# If the current character is an opening parenthesis , push it 
# onto the stack . 
if c in parentheses_map : 
stack.append(c) 
# If the current character is a closing parenthesis, check if 
# it closes the opening parenthesis at the top of the stack. 
else : 
if stack and parentheses_map[stack[-1]] -- c : 
stack.pop() 
else : 
return False 
# If the stack is empty, all opening parentheses were successfully 
# closed. 
return not stack 
Complexity Analysis 
Time complexity: The time complexity of valid_parenthesis_e xpression is O(n), where n de· 
notes the length of the character. This is because we traverse the entire string once. For each 
character, we perform a constant-time operation, either pushing an opening parenthesis onto the 
stack or popping it off for a matching closing parenthesis. 
Space complexity: The space complexity is O(n) because the stack stores at most n characters, and 
the hash map takes up 0(1) space. 
132 I Chapter 7. Stacks 
r 
Next Largest Number to the Right 
Given an integer array nums. return an output array res where, for each value nums[i], 
res[i] is the first number to the right that's larger than nums[i]. If no larger number exists 
to the right of nums [i J, set res [i] to -1. 
Example: 
6 
5 
4 
3 
2 
1 
0 
5 
res = [ 6 
- - - - -> 
--- --- ----)> 
2 
4 
---) 
---> 
-> 
4 6 1 
6 -1 -1 ] 
I Input : nums = [5, 2, 4, 6 , 1] 
1 Output [6, 4, 6, -1, -1] 
Intuition 
A brute-force solution to this problem involves iterating through each number in the array and, 
for each of these numbers, linearly searching to their right to find the first larger number. This 
approach takes O(n2) time, where n denotes the length of the array. Can we think of something 
better? 
let's approach this problem from a different perspective . Instead of finding the next largest number 
for each value, what if we check whether the value itself is the next largest number for any value(s) 
to its left? For example, can we figure out which values in the following example have 6 as their 
next largest number?: 
6 
s 
4 
3 
2 
1 
0 
5 
----------) 
2 4 
---) 
6 1 
4 6 is the next largest 
number of 5 and 4 
With this shift in perspective, we should search the array from right to left: certain values we 
encounter from the right could potentially be the next largest number of values to their left. Let's 
call these values "candidates." But how do we determine which numbers qualify as candidates? 
Consider the example below: 
Next Largest Number to the Right I 133 
4 
3 
2 
l 
0 
(1 1 2 3 2 3 2 4] 
Let's start at the rightmost index, where the only value we know initially is 4 : 
4 J. 
3 
2 
l 
0 
[ . 4] candidates = [] 
res= [ 1 
Right now, we can say 4 is a candidate as it might be the next largest number of values to its lelt 
No candidates have been encountered before 4 because it's the rightmost element, so we should 
mark the result for 4 in res as -1: 
4 
J, 
3 
2 
l 
0 
[ . 4] candidates = [4] 
res= [ ·1] 
Next, we encounter a 2. The next largest number of 2 is the most recently added candidate that's 
larger than it. In this case, the rightmost candidate in the candidates list represents the most re• 
cently added candidate, which is 4 in this case. 
Record 4 as the next largest number of 2 in res, and then add 2 to the candidates list because it 
could be the next largest number of elements to its left: 
4 
3 
2 
1 
e 
[ . 
res= [ 
134 I Chapter 7. Stacks 
J, 
2 4] candidates = [ 4 2] 
4 -1] 
, 
The next number is 3. Notice that with the introduction of 3, number 2 should no longer be con­
sidered a candidate. This is because it's now impossible for 2 to be the next largest number of any 
value to its left. Since 3 is both larger and further to the left in the array, it will always be prioritized 
over 2 as the next largest number. So, let's remove 2 from the candidates list, as well as any other 
candidate that's less than or equal to 3: 
4 
3 
2 
l 
0 
[ . 
res = [ 
.J, 
3 2 4] 
4 -1] 
remove all candidates~ 3: 
candidates = [ 4 -¾] 
Since we removed all candidates smaller than 3, the rightmost candidate is now 4. So, let's record 
4 as the next largest number of 3 in res and add 3 to the candidates list: 
2 .. 
l -
0 
[ . 
res == [ 
This provides a crucial insight : 
! - - - - - -) 
3 2 4] candidates = [4 3] 
4 4 -1] 
I 
Whenever we move to a new number, all candidates less than or equal to this number shoul'd 
be removed from the candidates list. 
Another key observation is that the list of candidates always maintains a strictly decreasing order 
of values. This is because we always remove candidates less than or equal to each new value, 
ensuring values are added in decreasing order. We can see this more clearly in the final state of 
the candidates list of the previous example: 
4 
3 
2 
1 
0 
[ 1 1 2 3 2 3 2 4] candidates = [4 3 2 1] 
res = [ 2 2 3 4 3 4 4 -1] decreasing 
This indicates a stack is the ideal data structure for storing the candidates list, since stacks can be 
used to efficiently maintain a monotonic decreasing order of values, as mentioned in the introduc-
tion. 
Next Largest Number to the Right I 135 
The top of the stack represents the most recent candidate to the right of each new number en­
countered . Given this , here's how to use the stack to add and remove candidates at each value: 
1 . Pop off all candidates from the top of the stack less than or equal to the current value . 
2 . The top of the stack will then represent the next largest number of the current value. 
• Record the top of the stac k as the answer for the current value . 
• If the stack is empty, there 's no next largest number for the current value . So, record -1. 
3. Add the current value as a new candidate by pushing it to the top of the stack. 
Implementation 
def next_largest_number_to_the _ right(nums: List[int]) - > List[int] : 
res= [0] * len(nums) 
stack=[] 
# Find the next largest number of each element, starting with the 
# rightmost element. 
for i in range(len(nums) - 1, -1 , -1) : 
# Pop values from the top of the stack until th e current 
# value's next largest number is at the top. 
while stack and stack[ - 1] <= nums[i]: 
stack . pop() 
# Record the current value's next largest number, which is at 
# the top of the stack. If the stack is empty, record -1. 
res(i] = stack(-1] if stack else -1 
stack . append(nums[i]) 
return res 
Complexity Analysis 
Time complexity: The time complexity of next_largest_number _to_the_right is O(n). This is 
because each value of nums is pushed and popped from the stack at most once . 
Space complexity : The space complexity is O(n) because the stack can potentially store all n values. 
136 I Chapter 7. Stacks 
Evaluate Expression 
Given a string representing a mathematical expression containing integers, parentheses, 
addition, and subtraction operators , evaluate and return the result of the expression. 
Example: 
'! Input: s = "18-(7+{2-4))" 
Output: 13 
Intuition 
At first, it might seem overwhelming to deal with expressions that include a variety of elements 
like negative numbers, nested expressions inside parentheses, and numbers with multiple digits. 
The key to managing this comple xity is to break down the problem into smaller, more manageable 
parts. Let's first focus on evaluating simple expressions that contain no parentheses. 
Handling positive and negative signs 
Consider the following expression: 
2 8 1 0 + 7 
There's already some complexity in this expression with there being two signs to consider: plus and 
minus. An immediate simplification we can make is to treat all expressions as ones of pure addition . 
This is possible when we assign signs to each number (1 representing '+' and -1 representing ' - '). 
This sign can be multiplied by the number to attain its correct value. This allows us to just focus 
on performing additions: 
sign::: 1 
?' (+) 2 8 
sign = -1 
1' ( - ) 1 0 
sign= 1 
(' 
(+ ) 7 
Processing numbers with multiple digits 
Another complexity in this expression is that some numbers have multiple digits. We'll need a way 
to build numbers digit by digit until we reach the end of the number. We can build a number using 
the variable cu rr _num, which is initially set to O. Every time we encounter a new digit, we multiply 
curr _num by 10 and add the new digit to it, effectively shifting all digits to the left and appending 
the new digit. 
We can see this process play out for the string "123" in the following diagrams: 
Evaluate Expression I 137 
r dirt i 
1 2 3 
f I 
, curr _num = 10 • curr _hum + digit , 
: = 0 + 1 : 
I .., 1 I 
·- - -- -- - - -- -- - - - - - - - -- ---
(d:iit) 
1 2 3 
curr _num • 10 • curr _num + digit 
: = 10 + 2 
l = 12 L __ _ __ _ ____ _ _ ___ _ _ _____ _ 
[dil H j 
1 2 3 
curr _num = 10 • curr _num + digit 
= 120 + 3 
= 123 
We can stop building this number once we encounter a non-digit character, indicati 1ng the end ot 
the number. 
Evaluating an expression without parentheses 
With the information from the section above , let's evaluate the follow ing expression, which ton­
tains no parentheses. We'll st.art off with a sign of 1: 
2 8 1 0 + 7, sign= 1, curr_num = 0 
Upon reaching the ' - ' operator , we've reached the end of the first number (28). So, let1s: 
1. Multiply the current number (28) by its sign (1). 
2. Add the resulting product (28) to the result. 
3. Update the sign to -1 since the current operator is a minus sign. 
4. Reset curr _num to O before building the next number. 
sign = 1 ffJ 
,,!-, .-2--8'• - 1 0 + 7 ,_, , __ _ !' __ , 
curr_num = 28 
r ---- ------------ --
: res +s sign • curr _num 
I +::::: 28 
= 28 
sign• -1, curr_num • 0 
-- --- -- -- -- -- - --- - -
Once we reach the second operator, we multiply the cur,rent number (10) by its sign of -1 before 
adding the resulting product (-10) to the result This effectively subtracts 10 from the result: 
138 I Chapter 7. Stacks 
+ 2 
sign == -1 cp 
8 
_t_ ,-- -----, - .. _ 1 0• + ... -, --·r --,. 
curr_num = 10 
7 
res +== sign • curr _num 
+== -10 
= 18 
sign== 1, curr_num = 0 
Finally, once we've reached the end of the string, we just add the final number (7) to the result after 
multiplying it by its sign of 1: 
+ 2 8 1 
sign = 1 q1 
,! , ,-. 0 •+• •7• ' -, '1' 
res += sign • curr _num 
+== 7 
== 25 
curr _num = 7 , sign = 1, curr _num = 0 
Evaluating expressions containing parentheses 
Now that we can solve simple expressions, it's time to bring parentheses into the discussion. Mov­
ing forward, we define a nested expression as one that's inside a pair of parentheses. 
One challenge is that we need to evaluate the results of nested expressions before we can calculate 
the original expression . Once all nested expressions are evaluated, we can evaluate the original 
expression. 
1 8 ( 7 + ( 2 4 ) ) 
solv e 
1 8 ( 7 2 ) 
solv e 
· 1 8 5 
solve 
Consider another problem in this chapter that also contains parentheses: Valid Parenthesis Expres­
sion. In that problem , we used a stack to process nested parentheses in the right order. This 
suggests a stack might also help us evaluate nested expressions in the right order. Let's explore 
this idea further . 
Similar to Valid Parenthesis Expression, an opening parenthesis ' ( ' indicates the start of a new 
nested expression, whereas a closing parenthesis ' ) ' indicates the end of one. Understanding 
this, let's try to use a stack to solve the following expression. 
1 8 ( 7 + ( 2 4 ) ) 
We already know how to evaluate expressions w ithout parentheses, so let's just focus on what to 
do when we encounter a parenthes is. 
Evaluate Expression I 139 
At the first opening parenthesis , we know a nested expression has started. Before we evaluate the 
nested expression, we'll need to save the running result (res) of the current expression, as well 
as the sign of this upcoming nested expression . This way, once we're done evaluating the nested 
expression, we can resume where we were in the current expression. 
Here are the steps for when we encounter an opening parenthesis: 
1. stack. push (res): Save the running result on the stack . 
2. stack.push(sign): Save the sign of the upcoming nested expression on the stack . 
3. res = 0. sign = 1: Reset these variables because we're about to begin calculating a new 
expression. 
res= 18 , ___ t ___ ,-•1 s ·,,--, , ______ , '1' 
sign= -1 
7 + ( 2 
cp 
1 8 { 7 + ( 2 
4 ) ) 
4 ) ) 
u 
- - - - -- - --- -----
stack. push(res) 
stack.push(sign) 
, reset res and sign , 
-------- ------ ' 
LJ
push 
push 
C 
The next parenthesis we encounter is an opening parenthesis. Again, this indicates the start of a 
new nested expression. Let's save the current result and sign on the stack , before resetting them 
to evaluate the upcoming nested expression: 
res= 7 
1 8 ( 2 4 ) ) 
rp 
1 8 ( 7 + ( 2 4 ) ) 
-1 
18 
sac 
1 
7 
-1 
18 
sac 
-- - -- -------
stack. push(res) 
stack. push(sign) 
, reset res and sign : 
- - - -- - - - - .. - -- ----· 
push 
push 
The next parenthesis we encounter is a closing parenthesis. This means the current nested ex­
pression just ended, and we need to merge its result with the outer expression. Here's how we do 
this: 
1. res *= stack. pop (): Apply the sign of the current nested expression to its result. 
2. res += stack.pop(): Add the result of the outer expression to the result of the current 
nested expression. 
140 I Chapter 7. Stacks 
1 
f 
1 8 ( 7 + 
lfj
pop ' 
pop 
1 
8 
C 
res•~ stack.pop() 
·- 1 • -2 
res+• stack.pop() 
+• 7 
- 5 
After applying those operations, the value of res will be 5, representing the result of the highlighted 
part of the expression below : 
1 8 
w 
8 
C 
At the final closing parenthesis , we can apply the same steps : 
1 8 
res = s ~ ________ ____ , t -------------
( {_? __ _ ::_ ___ (__ -~---=---~--_)) ) 
W
pop 
pop 
C 
res•= stack.pop() 
•= -1 
= -5 
res += stack . pop() , 
+= 18 
= 13 
Finally, the value of res will be 13, representing the result of the entire expression: 
u 
Now that we've reached the end of the string, we can return res. 
Implementation 
def evaluate_expression(s: str) -> int: 
stack == [] 
curr_num, sign, res == 0, 1, 0 
for c ins: 
if c.isdigit() : 
curr_num = curr_num * 10 + int(c) 
# If the current character is an operator, add 'curr_num' to 
# the result after multiplying it by its sign . 
elif c == '+' or c == '-' : 
res+= curr_num * sign 
# Update the sign and reset 'curr_num'. 
Evaluate Expression I 141 
sign= -1 if c == •-• e1se 1 
curr_num = 0 
# If the current character is an opening parenthesis, a new 
# nested expression is starting . 
elif c == '(': 
# save the current 'res' and 'sign' values by pushing them 
# onto the stack, then reset their values to start 
# calculating the new nested expression . 
stack.append(res) 
stack.append(sign) 
res, sign= 0, 1 
# If the current character is a closing parenthesis, a nested 
# expression has ended. 
elif c == ')': 
# Finalize the result of the current nested expression. 
res+= sign* curr_num 
# Apply the sign of the current nested expression's result 
# before adding this result to the result of the outer 
# expression. 
res*= stack.pop() 
res+~ stack . pop() 
curr_num = 0 
# Finalize the result of the overall expression . 
return res+ curr_num * sign 
Complexity Analysis 
Time complexity: The time complexity of evaluate_expression is O(n) because we traverse each 
character of the expression once, processing nested expressions using the stack, where each stack 
push or pop operation takes 0(1) time. 
Space complexity: The space complexity is O(n) because the stack can grow proportionally to the 
length of the expression. 
142 I Chapter 7. Stacks 
p 
El 
Heaps 
Introduction to Heaps 
A heap is a data structure that organizes elements based on priority, ensuring the highest-priority 
element is always at the top of the heap. This allows for efficient access to the highest-priority 
element a,t any time. There are two main types of heaps: 
• Min-heap: prioritizes the smallest element by keeping it at the top of the heap. 
• Max-heap: prioritizes the largest element by keeping it at the top of the heap. 
~ 
&:12\ 
lmax[l 12 ) 
~ min_heap max_heap 
Efficient prioritization is possible due to how heaps are structured . A heap is essentially a binary 
tree. In the case of a min-heap. for example, each node's value is less than or equal to that of its 
children. This guarantees the root of this tree (the top of the heap) is always the smallest element: 
Here's a time complexity breakdown of common heap operations: 
I 143 
Operation ' Time complexity I Description 
Insert O(log(n)) 
Deletion O(log(n)) 
Peek 0(1) 
Heapify I O(n) 
1 Adds an element to the heap, ensuring the binary tree 
l remains correctly ordered . 
Removes the element at the top of the heap, then 
I restructures the heap to replace the top element 
Retrieves the top element of the heap without 
removing it. 
1 Transforms an unsorted list of values into a heap [1]. 
This chapter discusses the practical uses of heaps. For a deeper understanding of how a heap 
works, we recommen~ diving int? th~ details _behind _ its internal _implementation, and how its binary 
tree structure is consistently maintained during various operations (2). 
Priority queue 
A priority queue is a special type of heap that follows the structure of min-heaps or max-heaps but 
allows customization in how elements are prioritized (e.g., prioritizing strings with a higher number 
of vowels) . 
Real-world Example 
Managing tasks in operating systems: Operating systems often use a priority queue to manage 
the execution of tasks, and a heap is commonly used to implement this priority queue efficiently. 
For example, when multiple processes are running on a computer , each process might be assigned 
a priority level. The operating system needs to schedule the processes so that higher-priority tasks 
are executed before lower-priority ones . A heap is ideal for this because it allows the system to 
quickly access the highest-priority task and efficiently re-arrange the priorities as new tasks are 
added or existing tasks are completed. 
Chapter Outline 
8 . . . ········ ·········· ······ ······· ·······················-····-······-·: . . 
V ~ 
,---- ' I , --------------.. 
I ' 
I Sorting 
: - Combine Sorted Linked lists 
: - Sort a K-Sorted Array (BONUS PDF) : 
I I , ____________________________ , 
: Finding Va\ues in Sorted Order : 
: - K Host Frequent Strings 
, - Hedi.an of an Integer Strea 
I 
• I 
- - --- ---- -------. ·' 
References 
[1] Time complexity analysis of the heapify operation: https://www.prepbytes.com/blog/heap/ 
time-complexity-of-building-a-heap/ 
(2] Breakdown of heap operations: https:/ /en.wikipedia.org/wiki/Binary _heap 
144 I Chapter 8. Heaps 
1 
I 
I 
F 
K Most Frequent Strings 
Find the k most frequently occurring strings in an array, and return them sorted by 
frequency in descending order. If two strings have the same frequency, sort them in 
lexicographical order. 
Example : 
1 lnput:strs = ["go", "coding" , "byte", " byte" , "go•, •interview •, •go•], 
k "' 2 
1 Output : ["go", "byte"] 
Explanation: The strings "go" and "byte" appear the most frequently, with frequencies of 
3 and 2, respectively . 
Constraints : 
• k s n, where n denotes the length of the array. 
Intuition - Max-Heap 
The two main challenges to this problem are: 
1. Identifying the k most frequent strings . 
2. Sorting those strings first by frequency and then lexicographically. 
For now, let's concentrate on identifying the most frequent strings and address lexicographical 
ordering afterward . 
First, we need a way to keep track of the frequencies of each string. We can use a hash map for 
this, where the keys represent the strings and the values represent frequencies: 
(go coding byte byte go interview go] -
freqs 
go 
coding 
byte 
interview 
str 
3 
1 
2 
1 
freq 
The most straightforward approach is to obtain an array containing the strings from the hash map, 
sorted by frequency in descending order. The k most frequent strings would be the first k strings 
in this array. 
freqs 
go 3 
coding 1 sort • 
byte 2 
interview 1 
str freq 
f reas 
go 
byte 
coding 
interview 
str 
3 
2 
1 
1 
freq 
---+ k most frequent 
(k = 2) 
The main inefficiency of this solution is that it involves sorting all n strings, even though we only 
K Most Frequent Strings I 145 
need the top k frequent ones to be sorted . 
Something useful to consider: if we remove the most frequent string , the new mostfrequentstn 
after this removal represents the second-most frequent overall. By repeatedly identifying and ng 
moving the most frequent string k times, we efficiently obtain our answer. re-
To implement _this idea, we nee~ a data structu~e that allows efficient access to the most frequent 
string at any time . A max-heap 1s perfect for this . 
Max-heap 
Let's find the k most frequent strings from the previous input, this time using a max-heap. First, 
populate the heap with each string along with their frequencies . 
~ ) ~ 
(go, 3) 
I \ 
(byte, 2) 
{coding, 1) 
{interview, 
max_heap max_heap 
One way to populate the heap is to push all n stri_ngs into it one by on~, _which will ta_ke O(nlog(n)) 
time. Instead, we can perform the heapify operation on an array containing all the string-frequency 
pairs to create the max-heap in O(n) time . 
To collect the k most frequent strings, pop off the top element from the heap k times and store the 
corresponding strings in the output array res: 
k = 2 
~-: --(g_e_,_3_) ___ ) ) pop: 
~.!:-=====~J add to res 
(byte, 2) 
{interview, 
max_heap 
-------- -' I 
, res = [go] 1 
I I 
~ (~e, 2) ) > pop : 
1 add to res 
{coding, 1) 
{interview, l) 
max_heap 
I I 
, res = [go, byte] 1 
I ) 
--- ----------
~ ( coding, 1) 
{interview, 1) 
max_heap 
,- - ----------. 
: res .. [go, byte) ; ___ ___ T ___ __ _. 
4return 
Now, we just need to ensure that when two strings have the same frequency, the one that comes 
first lexicographically has a higher priority in the heap. To do this, we can define a custom compara­
tor for the heap that prioritizes strings lexicographically when their frequencies match, as demon• 
strated in the implementation below. 
Implementation - Max-Heap 
We create a Pair class for string-frequency pairs, enabling us to customize priority using a custom 
comparator. 
146 I Chapter 8. Heaps 
class Pair: def _init_(se1f, str, freq): 
self.str = str 
self.freq= freq 
# Define a custom comparator. 
def _lt_(self1 other): 
# Prioritize lexicographical order for strings with equal 
# frequencies. 
if self . freq== other.freq: 
return self.str < other.str 
# Otherwise, prioritize strings with higher frequencies . 
return self.freq> other.freq 
def k_most_frequent_strings_max_heap(strs: List[str], 
k: int) -> List[str]: 
# we use 'Counter' to create a hash map that counts the frequency 
# of each string . 
freqs = Counter(strs) 
# Create the max heap by performing heapify on all string -frequency 
# pairs. 
max_heap = (Pair(str, freq) for str, freq in freqs.items()] 
heapq.heapify(max_heap) 
# Pop the most frequent string off the heap ' k' times and return 
# these 'k ' mosT frequent strings. 
return [heapq.heappop(max_heap).str for in range(k)] 
Complexity Analysis 
Time complexity: The time complexity of k_most_ frequent_strings_max_heap is O(n+k log(n)). 
• It takes O(n) time to count the frequency of each string using Counter, and to build the 
max_heap. 
• We also pop off the top of the heap k times, with each pop operation taking O(.log(n)) time. 
Therefore, the overall time complexity is O(n) + k · O(log(n)) = O(n + k log(n)). 
Space complexity: The space complexity is O(n) because the hash map and heap store at most n 
pairs. Note that the output array is not considered in the space complexity. 
Intuition - Min-Heap 
As a follow up, your interviewer may ask you to modify your solution to reduce the space used by 
the heap. 
In the previous approach, we ended up storing up ton items in the heap. However, since we only 
need the k most frequent characters, is there a way to maintain a heap with a space complexity of 
O(k)? 
An important observation is that when our heap exceeds size k, we can discard the lowest f re­
quency strings until the heap's size is reduced to k again. We can do this because those discarded 
strings definitely won't be among the k most frequent strings. 
K Most Frequent Strings I 147 
However , we can't implement this strategy with a max-heap because we won't have access to the 
lowest frequency string . Instead. we need to use a min-heap. 
let's observe how this works over an example: 
fre s 
~ 1 go 3 push (go, 3) 
coding 1 to heap 
I \ 
byte 2 
interview 1 
str ~req min_heap 
freqs 
~ (coding, ) go 3 
1) 
coding 1 +- '-push 
I \ 
byte 2 to heap (go, 3) 
interview 1 
str -freq min_heap 
freqs 
~ ~ 
) heap size > k: Eee~:i:Ag, :1: ➔ 
go 3 pop 
1, coding 1 
byte 2 +-'-push ' (byte, 2)' 
interview 1 to heap (go, 3) 
str freq min_heap 
freqs 
i~j ) heap S'ize > k: min: · :i:Mef'\1:i:&11 go 3 pop 
coding 1 
byte 2 (byte, 2) 
interview 1~ --push (go, 3) 
to heap 
str freq min_heap 
In the end, the strings remaining in the heap are the top k frequent strings: 
~ (byte, 2) ) 
(go, 3) 
min_heap 
148 I Chapter 8. Heaps 
+' 
To retrieve these string s, pop them from the heap until it's empty. Because we're using a min-heap. 
we're popping off the less frequent strings first. So, we need to reverse the order of the retrieved 
strings before returning the result: 
~ E~e, ~) ) , pop: 
ll__-ffl.,.,.:..,..:_-.:-,h-::-:::..,..p-\~add to res 
~ (,:111 3) ) , pop : 
/~_____,\' ,. ,., 
min_heap 
.,. - - - I 
; res • [byte] : 
'--------- --
I --- - - - - - , 
• res a [byte, go] , 
1 _ - - - - - - - - - - - -· 
class Pair : 
def _init_(self , str, freq): 
self . str = str 
self.freq= freq 
# Since this is a min-heap comparator , we can 
# comparator as the one used in the max -heap, 
# inequality signs to invert the priority . 
def _lt_(self, other) : 
if self.freq== other.freq: 
return self.str > other.str 
return self.freq < other.freq 
11in_heap 
,------------- -, 
1 res • (byte, go] , 
1 
4 return ° revers e (res ) 
use the same 
but reversing the 
def k_most_frequent_strings_min_heap(strs: List[str] , 
k: int) -> List[str]: 
freqs = Counter(strs) 
min_heap = [] 
for str, freq in freqs . items() : 
heapq.heappush(min_heap, Pair(str, freq)) 
# If heap size exceeds ' k', pop the lowest frequency string to 
# ensure the heap only contains the 'k' most frequent words so 
# far. 
if len(min_heap) > k: 
heapq.heappop(min_heap) 
# Return the 'k' most frequent strings by popping t he remaining 'k' 
# strings from the heap. Since we're using a min-heap, we need to 
# reverse the result after popping the elements to ensure the most 
# frequent strings are listed first. 
res= [heapq . heappop(min_heap) . str for_ in range(k)] 
res. reverse () 
return res 
Complexity Analysis 
Time complexity: The time complexity of k_most_frequent_strings_min_heap is O(n log(k)). 
• It takes O(n) time to count the frequency of each string using Counter. 
• To populate the heap, we push n words onto it, with each push and pop operation taking 
K Most Frequent Strings I 149 
O(log(k)) time. This takes O(n log(k)) time. 
• Then, we extract k strings from the heap by performing the pop operation k times. This takes 
O(k log(k)) time . 
• Finally. we reverse the output array, which takes O(k) time. 
Therefore, the overall time complexity is O(n) + O(n log(k)) + O(k log(k)) + O(k) = O(n log(k)). 
Space complexity: The space complexity is O(n) because the hash map stores at most n pairs, 
whereas the heap only takes up O(k) space. The res array is not considered in the space complexity. 
150 I Chapter 8. Heaps 
Combine Sorted Linked Lists 
Given k singly linked lists . e ach sorted in ascending order, combine them into one sorted 
linked list. 
Intuition 
A good place to start with this problem is by figuring out how to merge just two sorted linked lists. 
We car:i do this by initiating a pointer at the start of both linked lists. Comparing the nodes at these 
pointers, add the smaller one to the output linked list and advance the corresponding pointer . This 
results in a combined sorted linked list: 
(pti_lj (ptl_2 I 
~0 ~0 
I CD' 1 output: 1 1 
'---- - -- - --' 
I pti_l} (pti_2) 
~ 0 ~0 : output: ~@-: ----- --- ---- ---
[pti_l] (pti_2) 
~ 0 ~ 0 
,------- ---- ----- ----
: output: @---+~@ : ---- -------- ------ --
: output: @---+~~0 : --- ----- --- ------- --------
But what if we have more than two linked lists? Combining two linked lists involves comparing two 
nodes at each iteration, but combining k linked lists would require k comparisons per iteration. 
The reason we need to make so many comparisons is that we don't know which node has the 
smallest value at any point in the iteration, requiring us to search for it. Wouldn't it be nice to have 
an efficient way to access the smallest-valued node at any given point? A min-heap is perfect for 
this. 
We can essentially do the same thing as in our initial approach, but instead of using pointers to 
Combine Sorted Linked Lists I 151 
t 
·, 
J 
i j, 
I 
; 
\ 
l 
~ i 
~ l 
I 
.I 
I 
I 
determine the smallest node, we use a min-heap. Let's see how this works over the three sorted 
linked lists below: 
To start, populate the heap with the head nodes of all k linked lists, so they're ready for comparison: 
output: 
® 
Then, let's implement our strategy of adding the smallest-valued node to the output linked list, 
using the heap to identify it. We'll use a dummy node to help build the output linked list (denoted 
as node 'D' in the above diagram). 
After a node rs popped off, the subsequent node from its linked list is added to the heap. 
Now, let's go through the example. First, we pop off the smallest-valued node from the heap and 
connect it to the tail of the output linked list 
output: 
~ CD 
Then, add the subsequent node from the same linked list to the heap: 
min: push© 
Continue this until we've added each node from alJ k linked lists to the output linked list: 
152 I Chapter 8. Heaps 
© 
0 
■in:@ 
© 
0 
~ ''"'~ 
~ 
■ir1 :~ 
© 
0 
output: 
~~©-+® 
output: 
~ ~©-+~©-+© 
Once the heap is empty, we can return dummy. next, which is the head of the combined linked list 
Implementation 
Note that in the implementation below, we modify the ListNode class globally to simplify the 
solution. It's important to confirm with your interviewer that global variables are acceptable. 
def combine_sorted_linked_lists{lists: List[ListNode]) -> ListNode: 
Combine Sorted Linked Lists I 153 
# Define a custom comparator for 'ListNode', enabling the min-heap 
# to prioritize nodes with smaller values. 
ListNode._lt_ = lambda self, oth -er : self.val < other.val 
heap=(] 
# Push the head of each linked list into the heap . 
~or head in lists: 
if head: 
heapq.heappush(heap, head) 
# Se't a dummy node to poin't t"o the he ad of 'the output linked list. 
dummy= ListNode(-1) 
# Create a pointer to iterate through the combined linked list as 
# we add nodes to it. 
curr = dummy 
while heap: 
# Pop the node with the smallest value from the heap and add it 
# to the output linked list . 
smallest_node = heapq . heappop(heap) 
curr . next = smallest_node 
curr = curr . next 
# Push the popped node ' s subsequent node to the heap. 
if smallest_node . next : 
heapq.heappush(heap, smallest_node.next) 
return dummy.next 
Complexity Analysis 
Time complexity: The time complexity of combine_sorted_linked_lists is O(n log(k)), wheren 
denotes the total number of nodes across the linked lists. Here's why: 
• It takes O(k log(k)) time to create the heap initially because we insert k nodes into the heap 
one by one. 
• ~hen, for all n nodes, we perform a push and pop operation on the heap, each taking O(log(k}} 
time . 
This results in a total time complexity of O(k log(k)) + n • O(Iog(k)) = O(n log(k)). 
Space complexity : The space complexity is O(k) because the heap stores up to one node from 
each of the k linked lists at any time. 
154 I Chapter 8. Heaps 
""' I 
I 
Median of an Integer Stream 
Design a data structure that supports adding integers from a data stream and retrieving the 
median of all elements received at any point. 
• add(num: int) -> None: adds an integer to the data structure. 
• get_median () -> float: returns the median of all intege_rs so far. 
Example: 
! Input: (add(3), add(G), get_median(), add(l), get_median()] 
I Output: [ 4 • s, 3 • 0] 
Explanation: 
I 
add(3) 
add(6) 
I get_median ( ) 
1 add(l) 
I get_median () 
Constraints: 
# data structure contains [3] when sortec:l 
# data structure contains [3. 6] when sorted 
# median is (3 + 6) / 2 = 4.5 
# data structure contains [1. 3, 6] when sorted 
# median is 3.0 
• At least one value will have been added before get_median is called. 
Intuition 
The median is always found in the middle of a sorted list of values. The challenge with this problem 
is that it's unclear how to keep all the values sorted as new values arrive, since the values don't 
necessarily arrive in sorted order. 
A useful point to recognize is that we don't necessarily care if all the values are sorted. What really 
matters is that the median values are in their sorted positions. But is it possible to position these 
values in the middle without maintaining a fully sorted list of values? If it is, we'd need to find .a 
way to differentiate the median values from the rest. 
Consider the elements below, which contain an even number of values arranged in sorted order. 
The two values used to calculate the median are highlighted in the middle: 
0 1 2 2 ii ___ 4: 5 7 8 9 ·---.---· median values 
When a list contains two median values, we can make the following observations: 
, The first median is the largest value in the left half of the sorted integers. 
, The second median is the smallest value in the right half of the sorted integers. 
,------, 0 1 2 2 l3 4l 5 7 8 9 
~---,r__, 
largest of smalle·st of 
left half right half 
If we had a way to split the data into two halves, with one half containing the smaller values and 
the other half containing the larger values, we would just need an efficient method to identify the 
Median of an Integer Stream I 155 
largest value in the smaller half, and the smallest value in the larger half. This is where heaps corne 
in. 
W@ can use a combination of a min-heap and a max•h-eap: 
• A max-heap manages the left half, where the top value represents the first median value. 
• A min-heap manages the right half, where the top value represents the second me-dian value. 
If the total number of elements is odd, there's only one median . In this case, we just need to use 
one of the heaps to store it. Let's desigriate the max-heap to store this median: 
8 1 2 2 f3~ "4 5 .-.,-J -
median 
s· 
Populating the heaps 
Before identifying how we populate each heap, it's useful to understand the behavior they must 
follow . Here are a couple of observations we can make: 
• All values in the left half must be less than or equal to any value in the right half.. 
• The two halves should contain an equal number of values , except when the total number of 
values is odd ,'in which case the left half has one more value, as specified earlier. 
These observations help us define two rules for managing the heaps: 
1. The maximum value of the max-heap (left half) must be less than or equal to the minimum 
value of the min-heap (right half), ensur ing all values in the left half are less than or equal to 
those in the right half. 
2. The heaps should be of equal size, but the max-heap can have one more element than the 
min -heap. 
Let's figure out how to maintain these rules in an example i'n which we try to add number 3 to the 
heaps . Note, the heaps before adding this number meet the above rules . 
left_half 
~ 
r:J 
right_half 
~ 
m 
size= 5 size= 4 
Since 3 is less than the maximum value of left_half (4), it belongs in the left_half heap. so, 
let's add 3 to this heap: 
left_half right_hal-F 
~ ~ 
[1j {Ij 
size= 6 size= 4 
After adding 3, we notice rL1le 2 has been violated. since the size of the left_hal f heap is more 
than one element larger than the right_hal f heap. We can fix this by moving the max value of 
156 I Chapter 8. Heaps 
f 
I 
I 
I 
j 
I 
I 
I 
I 
I 
I 
left_half to right_hal-f: 
lei't half _ __ _ _ _ __ right half 
(max 5 .;> l - j·,,;1~:: I 5- 1 
f!j B 
size = 6 size = 4 
left half 
jma{I 3 ) 
Q 
size= 5 
right_half 
~ 
Q 
size= 5 
So, to ensure the sizes of the heaps don't violate rule 2, we need to rebalance the heaps after 
adding a value: 
• If the left_hal f heap's size exceeds the r i ght_hal f heap's. size by more than one, rebalance 
the heaps by, transferr:ing le-ft_hal f's top value to right_hal f: 
imbalanced: 
I 
I 
B 
size(left_half) size(right_half) 
balanced: 
size(left_half) size(right_half) 
• If the right_hal f heap's size exceeds the left_hal f heap's size, rebalance the heaps by 
transf,erring its top value to the left_half: 
imbalanced: balanced: 
,. - - , 
I I 
size(left_half) size(right_half) size(left_half) size(right_half) 
Returning the median 
With the median values at the top of the heaps, returning the median boils down to two cases: 
• If the total number of elements is even, both median values can be found at the top of each 
heap. So, we return their sum divided by 2. 
• If the total number of elements is odd, the median will be at the top of the left half heap. 
lmplementati on 
Note that in Python, heaps are min-heaps by default. To mimic the functionality of a max-heap, 
we can insert numbers as negatives in the left_hal f heap. This way, the largest original value 
Median of an Integer Stream I 157 
becomes the smallest when negated, positioning it at the top of the heap . When we retrieve a 
value from this heap, we multipl y it by -1 to get its original value . 
class MedianOfAnintegerStream: 
def _init_(self): 
self.left_ha1f = [] # Max-heap. 
self.right_half = [] # Min - heap . 
def add(self, num: int) - > None: 
# If •num ' is less than or equal to the ma x of 'left_half', it 
# belongs to the left half. 
if not self.left_half or num <= -self.left_half[0] : 
heapq . heappush(self.left_half# - num) 
# Rebalance the heaps if the size of the 'left_half ' 
# exceeds the size of the • right _ half • by more than one. 
if len(self . left_half) > len(self . right_half) + 1: 
heapq.heappush(self . right_half, 
-heapq.heappop(self.left_half)) 
# Otherwise, it belongs to the right half . 
else: 
heapq . heappush(self . right_half, num) 
# Rebalance the heaps if 'right_half' is larger than 
# 'left_half ' . 
if len(self.left_half) < len(self.right_half): 
heapq . heappush(self . left_half, 
-heapq.heappop(self.right_half)) 
def get_median(self) - > float: 
if len(self . left_half) == len(self . right_half): 
return (-self . left_half[0] + self.right_half[0]) / 2.0 
return -self.left_half[0] 
Complexity Analysis 
Time complexity: 
• The time complexity of add is O(log(n)), where n denotes the number of values added to 
the data structure. This is because we first push a number to one of the heaps, which takes 
O(log(n)) time. Then, if rebalancing is required, we also pop from one heap and push to the 
other, where both operations also take O(Iog(n)) time. 
• The time complexity of get_media n is 0(1) because accessing the top element of a heap takes 
0(1) time. 
Space complexity: The space complexity is O(n) because the two heaps together store n elements, 
Note: this explanation refers to the two middle values as •median values• to keep things simple. However 
it's important to understand that these two values aren't technically "medians," as there's only ever on' 
median. These are just the two values used to calculate the median. e 
158 I Chapter 8. Heaps 
II 
Intervals 
Introduction to Intervals 
An interval consists of two values: a start point and an end point. It represents a continuous 
segment on the nun1ber line that includes all values between these two points. It is often used to 
represent a line, time period, or a continuous range of values. 
• An interval's start poi nt indicates where the interval begins. 
• An interval's end point indicates where the interval ends. 
start end 
Intervals can be closed, open, or haU-open, based on whether their start or end points are included 
in the interval. 
• Closed intervals: Both the start and end points are included in the interval. 
3 8 
• Open intervals: The start and end points are not included in the interval. 
3 8 
, Half-open intervals: Either the start or the end point is included, while the other is not 
3 8 3 8 
When presented with an interval problem in an interview, It's important to clarify whether the 
intervals are open, closed, or half-open, as this can change the nature of how intervals overlap. 
Overlapping interva.ls 
Two intervals overlap if they share at least one common value. 
2 
4 
I 
overlap· 
6 
7 
I 
The central challenge in most interval problems involv,es managing overlapping intervals effectively. 
Whether identifying or merging ove,rlapping intervals, it's important to determine how the overlap 
I 159 
between intervals influences the desired outcome of the problem. The problems in this chapter 
involve handling overlapping intervals in varying situations. 
Sorting Intervals 
In most interval problems, sorting the intervals before solving the problem is quite helpful since it 
allows them to be processed in a certain order. 
We usually sort intervals by their start point so they can be traversed in chronological order. When 
two or more intervals have the same start point, we might als·o need to consider each interval's end 
points during sorting. 
Separating start and end points 
In certain scenarios, it might be beneficial to process the start and end points of intervals sepa­
rately. This usually involves creating two sorted arrays: one containing all start points and another 
containing all end points . For example, this is needed in the sweeping line algorithm, which is 
explored in the Larsest Overlap of Intervals problem. 
intervals = [ [1, 6] [2, 4] [5, 9] [8, 10] [10, 12]] 
start points = [ 1 2 5 8 10] 
end points = [ 4 6 9 10 12] 
Interval class definition 
For the problems in this chapter , intervals are represented using the class below. 
class Interval: 
def _init_{self, start, end): 
self . start= start 
self.end= end 
Real-world Example 
Scheduling systems: Intervals a:re widely used in scheduling systems. For instance, in a conference 
room booking system, each booking is represented as an interval. The interval representation is 
used if the system requires functionality, such as determining the maximum number of overlap­
pin,g bookings to ensure sufficient room availability. By analyzing these intervals, the system can 
efficiently allocate resources and prevent double bookings. 
Chapter Outline 
( Interval.s ) 
• ' ' ····--···············-···---·----···········---·······-·········· ' . . . V V 
, ----- ------ --- --- - -·- --- ---
I -. 
: Managing Overlaps , 
1 - Merge Over1apping Interva1s 
I • 
, - Identify All Interval Overlaps 
~ I 
__________________________ , 
,----- ---- - - - --- \ 
I I 
• Finding Vatues in Sorted Order 1 
I I 
, - Largest Overlap of Interval.s 1 
I I 
, _ - -- -- - -- - -- - - ---- ---- -_, 
160 I Chapter 9. Intervals 
Merge Overlapping Intervals 
Merge an array of intervals so there are no overlapping intervals. and return the resultant 
merged intervals. 
Example: 
r 1 2 J 4 s 6 7 8 
Input: intervals'° [[3, 4], (7, 81, [2, 5], [6, 7), [1, 41) 
I Output: [[1 , Sl, (6 , 8)) 
I 
Constraints: , The input contains at least one interval. 
• For every index i in the array, intervals[i) .start ~ intervals[i] .end. 
Intuition 
There are two main challenges to this problem: 
1. Identifying which intervals overlap each other. 
2. Merging those intervals. 
Let's start by tackling the first challenge. Consider two intervals, A and B, where interval A starts 
before B. Below, we visualize the case when these two intervals don't overlap: 
Non-overlapping : a.start 
,.t--B-t 
-· ,,,,,; .. 
I-== A,--__. 
A.end 
l 2 3 4 s 6 7 8 
-
The dashed line above shows that interval A ends before interval 'B starts, which eliminates the 
possibility of a overlapping A. This indicates that intervals A and B will never overlap when A. end 
< B,start. 
Now, consider a couple of cases where these two intervals do overlap: 
overlapping: a.start r-8--t 
: i----A-----1 A.end 
1 2 3 4 ~ 6 7 g 
overlapping: a.start 
t-:-:--B----4 
~ 
',, 
A- '· 
A.end 
1 2 3 4 5 6 7 8 
Merge Overlapping Intervals 1161 
In these cases, we see that B starts before (or when) A ends (A. end ~ B. start). In other words, 
some portion of B overlaps A since interval A hasn't ended before interval B starts. Ther,efore, 
intervals A and e overlap when A. end ?: B. start. 
We have now established the two cases that cover all overilapping and non-overlapping scenarios 
for two intervals, given interval A starts before interval B: 
• If A. end < B. start , the intervals don't overlap . 
• If A. end ~ B. start, the. intervals overlap. 
To apply these conditions to any two intervals in the input, it's useful to have a way to identify 
which interval starts first. One idea is to sort the intervals by their start value , which will make it 
clear which one of each two adjacent intervals starts first. 
Merging intervals 
With the above logic ih mind, let's tackle an example. Consider the following intervals: 
[3, 4) [7, 8] [2, 5] [6, 7] [1, 4] 
The first step is to sort these intervals by start value: 
[3, 4) [7, B] [2, 5] [6, 7] [1, 4] 
I 
soft 
I!, 4) [i, s] [J, 4] [I, 7) [Z, s] 
To aid the explanation, let's represent the intervals vi~ually: 
~ 
intervals: 
1 2 3 4 5 6 7 8 
Let's add/merge each interval into a new array called merged, starting with the first one, which we 
can add to the merged array straight away as it's the first interval: 
intervals: 
merged: 
1 
I 
2 3 4 5 6 7 8 
I 
After the first interval is added, we start the process of merging. Let's define A as the last interval in 
the merged array and B as the current interval in the input. This makes sense since the last interval 
in the merged array (A) always starts befor,e or at the same time a,s B. 
We notice B starts before A ends, indicating an overlap. So, let's merge them: 
162 I Chapter 9. lnterv~ls 
r 
a .start 
intervals: ,- -- - -- - - - - - - --- - - -- -' 
1 Z 3 4 5 6 7 
11erged: i----A---A.end 
: A.end ~ 8 . start (overlap) : 
, -----+ merge A and B , 
I I 
--------------------
When merging A and B, we use the leftmost start value and the rightmost end value between them. 
Since A. will always start before or at the same time as B, we always use A. start as the start point. 
This means we just need to identify the end point, which is the largest value between the end 
points of A and e: 
intervals: 
l z 3 4 
? 
6 7 
merged! 
l merged: 
t----A 
I 
j, 
i 
l 
J, 
A.start max(A.end, B.end) = s .. end 
We can apply the same logic to the next interval: 
a.start 
t-8-f 
intervals: 
1 2 3 4 S 6 
merged: t-----A------1 A.end 
t-8-t . 
7 
8 
8 
intervals : 
,......___. 
1------1 
1 2 3 4 !', 6 7 8 
merged: A 
! 
i I ! 
merged: J, .• ...:, 
A.start max(A.end, B.end) = A.end 
l I 
: A.end~ a.start {overlap) : 
1 ~ merge A and B 1 
'- - - -- - - - - -- - -- - --- - _, 
When we reach the fourth interval, we notice B starts after A ends, indicating there is no overlap. 
intervals: 
merged: 
1 2 3 4 5 
B. start 1----1 
t-8-t 
6 7 8 
----A-----t A.end 
.- ------ ---.. ---------- - -, 
: A.end< B.start (no overlap) : 
, ~ add B to merged list 1 
I 
---------- -------------
Merge Overlapping Intervals I 163 
So, we just add it as a new interval to the merged array: 
1-----1 
intervals: --,a1 
1 2 3 4 s 6 1 8 
I J. merged : A 
~ 
~ 
➔ 
The next interval, B, overlaps the last lnterva ~ in the merged array, A, since B starts when A ends 
(A. end == B. start). 
intervals : 
1 2 3 4 
merged : 
So, let's merge A with B: 
intervals : 
1 2 3 4 
merged: 
l 
5 
s 
a . start 
t-8--4 
....,.._.._.. 
6 7 8 
t-A--4 
A. end 
6 7 
t-A--t 
I 
J, 
' 
I 
i I 
i 
I I 
1 A.end 2: a.start (overlap) 1 
I I 
, ~ merge A and B , 
' - - - - - - - - - - - - - - - - - - - - _ 1 
merged: 
A.start max(A.end, B.end) • B.end 
After processing the last interval, we've successfully merged all intervals. 
Implementation 
def merge_overlapping_intervals( 
intervals : List[Interval]) -> List[Interval] : 
intervals.sort(key=lambda x: x.sta r t) 
merged= [intervals[0]] 
for Bin intervals(l :] : 
A= merged(-1) 
# If A and B don 't overlap, add 8 to t he merged list. 
if A.end< a.start : 
merged.append(B) 
# If they do overlap, merge A with B. 
else: 
merged[-1] = Interval(A.start, max(A.end, B.end)) 
return merged 
164 I Chapter 9. Intervals 
p 
com.plexity Analysis 
Time complexity: The time complexity of merge_overlapping_intervals is O(n log(n)), where 
" denotes the nvmber of intervals. This is due to the sorting algorithm. The process of merging 
overla,pping intervals itself takes O(n) time because we iterate over every interval. 
space coinplexlty: The space complexity depends on the space used by the sorting algorithm. In 
PY!:hon, the built-in sorting algorithm, Tim sort, uses O(n) space. Note that the me,:ged array is 
not considered in the space compl .exity calculation because we're only concerned with extra space 
used, not space taken up by the output. 
Interview Tip 
------------------------------------------------------------------, .n. ·v· Tip: Visualize intervals to uncover logic and edge cases. 
Managing intervals and handling edge cases is much easier when visualizing example inputs. 
Drawing examples also helps your interviewer follow along wrth your reasoning and under- , 
stand your thought process. : , 
\ _________ __ ______ _________ -------------------------------------
Merge Overlapping Intervals I 165 
Identify All Interval Overlaps 
Return an array of all overlaps betw e en two arrays of intervals; intervals1 and 
intervals2 . Each individual interv al array is sorted by start value, and conta ins no 
overlapp ing intervals w ithin itself. 
Example: 
1ntervals 1 : 
intervals2: 
I 
( 1 
( 
2 3 4 !;i 6 7 
' i 
intersections: I 
Input: i ntervals1 .., [[1, 4]., [5., 6], [9, 10)]. 
intervals2 = [[2., 7]., [8, 9]] 
1 
Output: [(2, 4], [5, 6], [9, 9]] 
Constraints: 
I 
I 
I 
I 
18 > 9 8 
• For every index i in intervals 1, intervals1[i]. start < i .ntervalsl[i ] .end. 
• For every index j in intervals 2, intervals2[j] . start < intervals2[j] .end. 
Intuition 
We're given two arrays of intervals, each contain ing non-overlapping intervals. This implies an 
overlap can only occur between an interval from the first array and an interval from the second 
array. 
Let's start by learning how to identify an overlap between two overlapping intervals. 
Identifying the overlap between two overlapping intervals 
We know from the Merge Overlapping Intervals problem that two intervals , A and B, over1apwhen 
A. end 2: B. start , assuming we know A starts before B. Let's have a look at a couple of examples 
which each contain two overlapping intervals that match this condition : 
A.end .,_--.A----1 
i------e----- ... a.start 
1 2 3 4 s 6 7 
A.end ..,_--A----t 
1 
t--B--t 
B. start 
2 3 -4 s 6 7 
To extract the overlap between these two overlapp ing intervals , we'll need to identify when itstarts 
and ends. 
• The overlap starts at the furthest start point, which is always B. start. 
• The overlap ends at the earliest end point (min (A. end , B. end)) . 
166 I Chapter 9. Intervals 
,, 
1 
-------a------
2 
' 
3 4 
l 
5 6 
a.start min(A.end, B.end) 
= A.end 
7 
---A,---1 
• I 
l 
~-..... 
3 
f 
4 5 6 
1---f 
a.start min(A.end, a.end) 
• a.end 
7 
Therefore, when two intervals overlap, their overlap is defined by the range ( B. start., IIJ.n(A. end, 
a.end) J. Remember that in all these cases, interval A always starts first. 
Identifying all overlaps 
Now, let's return to the two arrays of intervals. Consider this example: 
intervalsl : 
i ntervals2 : 
1 2 3 4 5 6 
Let's start by considering the first interval from each array: 
intervalsl : 
intervals2: 
1 2 3 4 s 6 
7 8 9 10 
7 8 9 18 
To check if these intervals overlap, we'I I need to identify which interval between 
intervalsl[i] and interva1s2[j] starts ftrst, so we can assign that interval as interval A and 
the other as interval B. The code snippet for this is provided below: 
# Set A to the interval that starts first and B to the other interval. 
if intervalsl[i].start <= intervals2[j].start : 
A, B = intervalsl[i], intervals2[j) 
else: 
A, B = intervals2[j], intervals1[i] 
In this example, intervalsl[i] starts first 
intervals1: 
1ntervals2: i------8----~ 
1 2 3 4 5 6 7 8 9 10 
Intervals A and B overlap when A.end ~ a.start , which is true here. Since they overlap, let's 
record their overlap: [B. start, min (A, end, B. end)): 
intervalsl: 
1ntervals2: 
i----A-----t 
( 1 2 3 4 
' 
s 6 7 
intersections : 
a.start min(A.end, B.end) = A.end 
g 
Identify All Interval Overlaps I 167 
Now that we've identified the overlap between those two intervals, let's move on to the next 
pair by advancing the pointer at one of the interval arrays . Since intervals1[i] ends before 
inte .rvals2[j] , we know that intervals1[i] won't overlap with any more intervals from the 
intervals2 array, so let's increment the intervals1 pointe r (i) to move to the next interval in 
this array : 
intervalsl : 
intervals 2: 
1 2 3 4 5 6 7 8 9 10 
Note, we use intervalsl [i] and intervals2[j] instead of A and B since we don't know which 
interval array A or B belongs to. 
We've now identified a process that allows us to identify and record all overlaps while traversing 
the arrays of intervals . For the pair of intervals being considered at i and j: 
1 .. Set A as the interval that starts first, and Bas the other interval. 
2. Check if A. end ~ B. start to see if these intervals ove rlap. If they do, record the overlap as 
[B . start, min(A.end, B.end)] . 
3. Whichever interva ,I ends first, advance its corresponding pointer to move to the next interval. 
Continue to apply these steps until either i or j have passed the end of their array. Once this 
happens , we know there won't be any more overlapping intervals. 
Implementation 
def identify_all_interval_overlaps( 
intervalsl : List[Interval], intervals2 : Li st[Interval] 
) - > List[Interval]: 
overlaps = [] 
i = j = 0 
while i < len(intervalsl) and j < len(intervals2): 
# Set A to the interval that starts first and B to the other 
# interval. 
if intervalsl[i].start <= intervals2[j].start: 
A, B = intervalsl[i], intervals2[j] 
else: 
A, B = intervals2[j], intervalsl[i] 
# If there's an overlap, add the overlap. 
if A.end>= B.start: 
overlaps.append(Interval(B.start, min(A,end, B. end))) 
# Advance the pointer associated with t he interval that ends 
# first . 
if intervalsl[i] . end < intervals2[j] . end : 
i += 1 
else: 
j += 1 
return overlaps 
168 I Chapter 9. Intervals 
complexity Analysis 
Time complexity: The time complexity of identify _a 1 l_interva l_over laps is O(n + m) where 
n and mare the lengths of intervals1 and intervals2, respectively. This is because we traverse 
each interval in both arrays exactly once. 
Space complexity: The space complexity is 0(1). Note that the overlaps array is not considered 
because space complexity is only concerned with extra space used and not space taken up by the 
output. 
Identify All Interval Overlaps I 169 
Largest Overlap of Intervals 
Given an array of intervals , determine the maximum number of intervals that overlap at any 
point . Each interval is half-open. meaning it includes the start point but excludes the end 
point. 
Example : 
1 2 3 
3 overlapping intervals 
r - 2 ~ • I 
4 5 6 7 8 
Input intervals c [[1, 3), [2, 6), [4, 8]~ [6, 7) , [S, 7]] 
Output 3 
Constra ints: 
• The input will conta in at least one interval. 
• For every index i in the array, intervals[i]. start < intervals[!] .end. 
Intuition 
Think about what it means when x intervals overlap at a certain point in time. This means at this 
point, there are x 'active' intervals. whe,re an interval is active if it has started but not ended. 
In the example below, we see three active intervals at time 5 (intervals that started at or before 
this time, and haven't yet ended): 
--------- - -- - - -
---: 3 active intervals 
.. 
J 
t t 
I I 
1 - have started I 
• - haven • t yet ended 
I 
- - ------- ·---- --.. • 
1 2 3 4 5 6 7 8 
To find the number of active intervals at any point in time , we need to identify when an interval 
has started and when an interval has ended. The start point of an interval indicates the start of a 
new active interval, whereas an end point represents an active interval finishing. This suggests an 
approach which looks at start and end points indiv idually could be useful. Let's explore this idea 
further. 
Processing start points and end points 
Let's step through each point in the array of intervals in chronological order, and see if we can 
determine the number of active intervals at each point. 
The first point is a start point ~ indicating the start of the first active interval. So, let's increment our 
counter : 
170 I Chapter 9. Intervals 
,--- - ----------- ----. 
• 
1 start point ~ ilctive intervals - 1 , 
I - • 1 I 
C I 
----------- ------------ -----
l 2 3 4 5 6 7 8 
The next point is another start point . This is the start of the second active interval, so let's inc,-e. 
ment our counter again. Now, the number of active intervals is 2, which correctly corresponds 
with the number of overlapping intervals at this point: 
cp 
• 
r- - - - - - - - - - - - - - - - - - - - - - - - - - - • • 
, start point ~ active_intervals +- 1 , 
I •2' 
I I 
-- --------- -----------------
l 2 3 4 s 6 7 8 
The next point is an end point, which means an active interval has just finished. So, let's decrement 
our counter. Now, the number of active intervals is 1, which also corresponds with the current 
number of overlapping intervals : 
l - -, 
, end point---+ active_intervals -s 1 , 
I : 1 I 
• 
I 
1 2 3 4 s 6 7 8 
We've now rationalized what we need to do whenever we encounter a start point or end point 
• If we encounter a start point: increment active_intervals . 
• If we encounter an end point: decrement active_intervals. 
Processing the remaining points allows us to attain the number of active intervals at each point 
The final answer is obtained by recording the largest value of active_intervals. 
Edge case: processing concurrent start and end points 
An edge case to consider is when a start and end point occur simultaneously: 
, - , 
I 
I I 
I ~ 
--~ 
1 2 3 4 s 6 7 8 
Which point should we process first? Keep in mind the value of active_intervals is 3 right 
before we reach time 6 in the above example. 
At time 6, if we process the start point fiirst and increment active_intervals, we would update 
it to 4 first, which is incorrect as there are never 4 active intervals at this moment This is an issue 
because our final answer is the largest value of active_intervals encountered, which means 
we'll incorrectly record 4 as the answer. 
largest Overlap of Intervals I 171 
process 
active_intervals • 3 
process 
start point , _@ _ end point • 3 
'-..wrong: too high 
If we process the end point first. we won't encounter this issue: 
active_intervals - 3 
process 
end point 
- 2 
process 
start point 
- 3 
Therefore, for start and end points that occur simultaneously , we should process end points before 
start points . 
Iterating over Interval points In order 
We need a way to iterate through the start and end points in the order they should be processed. 
To do this, we can combine all start and end points into a single array and sort it. For start and end 
points of the same value, we ensure end points are prioritized before start points while the points 
are being sorted . 
Let's use 'S' and 'E' to differentiate between start and end points , respectively : 
intervals .. [1, 3] [2, 6)., [4, 8] [6, 7] [5, 7) 
_.points= [ 1 2 3 4 5 6 6 7 7 8 ] 
s s E s s E s E E E 
----end point sorted 
before start point 
The algorithm we used to solve this problem is known as a "sweeping line algorithm .• It works by 
processing the start and end points of intervals in order , as if a vertical line was sweeping across 
them. This method efficiently handles the dynamic nature of interval overlaps by specifically fo­
cusing on start and end points , rather than individual intervals . 
Implementation 
def largest_overlap_of_intervals(intervals: List[Interval]) -> int: 
points=[] 
for interval in intervals: 
points . append ( (interval. start, 'S •)) 
points . append ( ( i nterval. end, 'E')) 
# Sort in chronological order. If multiple points occur at the same 
# time, ensure end points are prioritized before start points, 
points . sort(key=lambda x: (x[0], x[l])) 
active_intervals = 0 
max_overlaps = 0 
for time, point_type in points: 
if point _type == 'S' : 
active_intervals += 1 
else : 
active_intervals -= 1 
max_overlaps = max(max_overlaps, active_intervals) 
return max_ overlaps 
172 I Chapter 9. Intervals 
Complexity Analysis 
Time complexity: The time complexity of la rgest_over lap _of _intervals is O(n log(n)). where 
n denotes the number of intervals . This is because we sort the points array of size 2n before 
iterating over it in O(n) time . 
Space complexity: The space complexity is O(n) due to the space taken up by the points array. 
largest Overlap of Intervals I 173 
174 I Chapter 9. Intervals 
m 
Prefix Sums 
Introduction to Prefix Sums 
Imagine keeping track of how much money you spend on takeout meals each day over a period of 
days. 
spendings= [ 10 15 20 10 5] 
Mon Tue Wed Thu Fri 
Let's say you want to know the total spent on takeout food up until a particular day. For example, 
you might like to know that the total you've spent up until Wednesday is $45 ($10 + $15 + $20). 
This is information which a prefix sum array can store. For an array of integers. a prefix sum array 
maintains the running sum of values up to each index In the array. 
spendings= [ 10 15 20 10 5] 
Mon Tue Wed Thu Fri 
prefix_sums = [ 10 25 45 55 60] 
lio obtain the prefix sum at each index, we just add the current number from the input array to the 
prefix sum from the previous index. 
[ 10 15 20 10 5 ] 
l 
prefix_sums = [ 10 ] 
~ 
= [ 10 25 ] 
~ 
= [ 10 25 45 ] 
r{ 
= [ 10 25 45 55 ] 
r'{ 
= [ 10 25 45 55 60] 
In code, the above process looks like this: 
1 175 
-
def compute_prefix _sums(nums): 
# Start by adding the first numbe r to the prefix sums array. 
prefix_sum ~ [nums(0]] 
# For all remaining indexes, add 'nums Ci] ' to the cumulative sua 
# from the previous index. 
for i in range(l, len(nums)): 
prefix_sum.append(prefix_sum[-1] + nums[i]) 
As you can see, building a prefix sum array takes O(n) time and O(n) space, where n denotes the 
length of the array. 
Applications of prefix sums 
Aside from allowing us to have constant-time access to running sums at any index within an array, 
prefix sums are commonly used to efficiently determine the sum of subarrays. This application is 
examined in depth in the problems in this chapter. 
Another interesting variant of prefix sums is prefix products, which populates an array with a nm• 
ning product instead of a running sum. Similar to prefix sums, prefix products provide an efficient 
way to determine the product of subarrays. 
Real-world Example 
Financial analysis: As hinted at earlier, a real-world use of prefix sums is for financial analysis, 
particularly in c.:1lculating cumulative earnings or expenses over time. 
For instance, consider a company's daily revenue over a month . A prefix sum array can be used 
to quickly calculate the total revenue for any given period within that month. By precomputing 
the prefix sums, the company can instantly determine the revenue from day 5 to day 20 withoot 
having to sum each day's revenue individually. This is especially useful for generating financial 
reports, where quick calculations over various periods are necessary to analyze trends. 
Chapter Outline 
( Prefix Sums ) 
' 
, . ··-··-----.............. ····--··-.............. -......... -... -. , ' . ' 
~ ~ 
,- ------------ -- - , 
I I 
I SUIJan-ay $uas I 
I I 
, - Sun Between Range , 
I I 
, - K-Sum Subarrays , 
I I 
,_ -------------- _, 
176 I Chapter 10. Prefix Sums 
,. 
I 
-- ---- ----, 
I 
I Product 5ulls I 
I I 
, - Product Array Without Current El.elent , 
', I 
--------- - - - -- ---- ------ ------_, 
p 
Sum Between Range 
Given an integer array, write a function which returns the sum of values between two 
indexes. 
Example: 
SUIII • 2 
sum_range(0, 3) = [ 3 - 7 6 0 -2 s ] 
e 1 2 3 4 5 
sum= 4 
sum_range(2, 4) = [ 3 -7 6 0 -2 s ] 
e 1 2 3 4 5 
sum .. 6 
~ 
sum_range(2, 2) = [ 3 -7 6 0 -2 5 ] 
e 1 2 3 4 5 
lnput:nums = [3, -7, 6, 0, -2, 51, [sum_range(0, 3), sum_range(2, 4), 
sum_range(2, 2)] 
Output: [2, 4,. 6] 
Con,stralnts: 
• nums contains at least one element 
• Each sum_range operation will query a valid range of the input array. 
Intuition 
We need to code a function sum_range(i, j), where i and j are the indexes defining the bound­
aries of the range to be summed up. 
A naive solution is to iteratively sum the array values from index i to j, which takes linear time for 
each call to sum_range. Since we have access to the input array before any calls to sum_range are 
made, we should consider if any preprocessing can be done to improve the efficiency of sum_range. 
This problem deals with subarray sums, so it might be useful to think about how prefix sums can 
be applied to solve it. Consider the integer array below and its prefix sums: 
nums = [ 3 -7 6 0 -2 s ] 
0 1 2 3 4 s 
prefix_sum = [ 3 -4 2 2 0 5 ] 
e 1 2 3 4 5 
We already notice that the prefix sum array has some use: the prefix sum up to any index j essen­
tially gives the answer to sum_range(0, j). For example, the sum of the range [0, 3) is just the 
prefix sum up to index 3: 
Sum Between Range I 1 n 
C 
I I 
sum_range(0, 3) = prefix_sum[3]: 
sum • 2 
nums = [ 3 -7 6 0 -2 5 1 
e 1 2 3 4 5 
J, 
prefix_sum = [ 3 -4 2 2 0 s ] 
0 1 2 3 4 5 
Therefore, when i == 0: 
f sum_range(B, j) = prefix_sum[j] 
What about when the requested range doesn't start at O? Let's say we want to find the sum in the 
range (2, 4): 
[ 3 -7 
e 1 
6 
2 
0 -2 
3 4 
5 ] 
5 
Is there a way to get this using only prefix sums? All prefix sum values are sums for ranges that 
start at index 0. So, let's see how we could make use o.f these ranges. Consider the sum of the 
range [O, 4], which corresponds to pref=i.x_sum[4]: 
sum[0 : 4) 
[ 3 -7 6 0 
e 1 2 3 
-2 
4 
s 1 
5 
The key observation here is that the sum of the range [2. 4) can be obtained by subtracting the 
sum of the range [O, 1) from the sum above. This can be visual 'ized: 
sum[e : 4) 
['"'3 ~~-'i ... ":'- 6 0 -2 5 ] ' .... ' ..... " \:.P ~-0.. '-1 -~ 2 3 4 s 
sum[0 : 1] sum[2 : 4] 
Since the sums of ranges [O. 4) and [O, 1] are both values in our prefix sum array, we can obtain the 
sum of the range [2, 4) from the following expression : prefix_sum[ 4] - prefix_sum[ 1]. 
Therefore , when i > 0: 
f sum_range(i, j) = prefix_sum[j] - prefix_sum[i - 1] 
Implementation 
class SumBetweenRange: 
def _init_(self, nums: List[int]): 
self.prefix_sum = [nums[0]] 
for i in range(l, len(nums)): 
self.prefix_sum.append(self.prefix_sum[-1] + nums[i]) 
def sum_range(self , i: int, j: int) -> i nt: 
if i == 0: 
return self.prefix_sum[j] 
return self.prefix _sum[j] - self . prefix_sum[i - 1] 
178 I Chapter 10. Prefix Sums 
ya 
Complexity Analysis 
Time complexity: The time complexity of the constructor is O(n). where n denotes the length of 
the array. This is because we populate a prefix_sum array of length n. The time complexity of 
sum_range is 0(1). 
Space complexity: The space complexity is O(n) due to the space taken up by the 
prefix_sum array. 
Sum Between Range I 179 
K-Sum Subarrays 
Find the number of subarrays in an integer array that sum to k. 
Example: 
sum• 3 
[ 1 _ 2 , -1 
8 1 2 
I 
Input nums "' 
Output: 3 
Intuition 
1 2 ] 
3 4 
[1. 2. -1. 
sum• 3 
[ 1 2 -1 1 e 1 2 -· 3 
2 ] 
4 
1, 2], k .. 3 
[ 1 
e 
2 -1 
1 2 
SUIII • 3 
· 1 2 ) 
3 4 
The brute force solution to this problem involves iterating through every possible subarray and 
checking if their sum equals k. It takes O(n2) time to iterate over all subarrays, and finding the sum 
of each subarray takes O(n) time, resulting in an overall time complexity of O(n3), where n denotes 
the length of the array. This solution is quite inefficient, so let's think of somethi'ng better. 
Since we're working with subarray sums, it's worth considering how prefix sums can be used to 
solve this problem. 
Prefix sums 
As described in the Sum Between Range problem in this chapter, the sum of a subarray between 
two indexes, i and j, can be calculated with t1he following formula: 
[ 1 2 
sum[i : j] 
-1 1 
& (i) 
prefix_sum[j] 
2] = [ 1 2 -1 1 
(i) 
prefix_sum[i 
2 1 - [ 1 2 -1 
(8 
- 1] 
1 2 1 
For subarrays which start at the beginning of the array (i.e., when i == 0), the formula is just 
sum[0: j] 
[ 1 2 -1 
0 
1 
& 
prefix_sum[j] 
2 ] = [ 1 2 -1 1 
& 
2 ] 
In this problem, we already know the sum we're looking for (k), meaning our goal is to find: 
• All pairs of i and j such that prefix_sum[j] - prefix_sum[i - 1] == k when i > e. 
• All values of j such that prefix_sum[j] == k when i == 0. 
We can unify both cases by recognizing that the formula prefix_sum[j] == k is the same as the 
formula prefix_sum[j] - prefix_sum[i - 1] == k when prefix_sum[i • 1] equalsO(i.e., 
prefix_sum[j] - 0 == k). 
One issue with this is when i == 0, index i - 1 is invalid. To make this unification possible while 
avoiding the out-of-bounds issue, we can prepend ' [ 0]' to the prefix sums array, making it pos­
sible for prefix_sum[i - 1] to equal O when i - 1 == 0. 
180 I Chapter 10. Prefix Sums 
nums = [ 1 
prefix_sums = [ 1 
e 
2 -1 
3 2 
1 2 
1 
3 
3 
2 ] 
5 1 
4 
start prefix 
sums with 0 
! 
[ 0 1 3 
e 1 2 
2 
3 
3 
' 
5 ] 
5 
Keep in mind that we should iterate over the array from index t because we added this o to the 
start of the prefix sum array. 
Here's the code snippet for this approach: 
def k_sum_subarrays(nums: List[int], k: int) -> int: 
n = len(nums) 
count= 0 
# Populate the prefi x svm array, setting its first element to B. 
prefix_sum = (0] 
for i in range(0, n): 
prefix_sum.append(prefix_sum[-1] + nums(i]) 
# Loop through all valid pairs of prefix sum values to find all 
# subarrays that sum to 'k' . 
for j in range(l, n + 1): 
for i in range(l, j + 1): 
if prefix_sum[j] - prefix_sum[i - 1] == k: 
count+= 1 
return count 
This is an improvement on the brute force solution, which reduces the time complexity to O(n2). 
Can we optimize this solution further? 
Optimization - hash map 
An important point is that we don't need to treat both prefix_sum[j] and 
prefix_sum[i - 1] as unknowns in the formula. If we know the value of prefix_sum[j], we 
can find prefi x_sum[i - 1] using prefix_sum[i - 1] = prefix_sum[j] - k. 
I 
Therefore, for each prefix sum (curr _prefix_sum), we need to find the number of times 
curr _prefix_sum - k previously appeared as a prefix sum before. 
This is similar to the problem presented in Pair Sum • Unsorted in the Hash Maps and Sets chapter, 
where we learn a hash map is useful for implementing the above idea efficiently. In this context, 
if we store encountered prefix sum values in a hash map, we can check if curr _prefix_sum - k 
was encountered before in constant time. 
Note, it's also important to track the frequency of each prefix sum we encounter using the hash 
map, as the same prefix sum may appear multiple times. 
Let's try using a hash map (prefix_sum_map) on the example below with k = 3. Initialize 
prefix_sum_map with one zero for the same reason we prepended Oto the prefix sum array in the 
O(n2) solution discussed earlier: 
K-Sum Subarrays I 181 
• 
k • 3 
( 1 2 -1 
e 1 2 
1 
3 
2 ] 
4 
prefix_sum map 
[ 0 1 ] 
$Ull freq 
We're using a hash map to keep track of prefix sums, we no longer need a separate array to store 
e.ach individual prefix sum. 
Initially, the prefix sum (curr _prefix_sum) is equal to 1. Its complement, -2, is not in the hash map 
as illustrated below. So, we continue: 
k = 3 
curr_prefix_sum = 1 
! [ 1 2 - 1 1 2 1 e 1 2 3 4 
prefix_sum_map ,· ___ - _. - . - - - - - - - _ - .. - - - _____ .... _. _. _. 
[ 0 · 1 ] ; curr _prefix_sum - k = -2 (not in hash 11ap): 
_ _ , --+ continue : 
• ... -- -- ------ ------ -... ---- ---· ---. --... ---... -... · SUffl freq 
Store the ( curr _prefix_sumJ freq) pair (1, 1) in the hash map before moving to the next 
prefix sum. 
The next curr _prefix_sum value is 3 (1 + 2). Its complement, 0, exists in the hash map with a 
frequency of 1. This means we found 1 subarray of sum k. So, we add 1 to our count 
k = 3 
curr_prefix_sum = 3 
t 
[ 1 2 - 1 1 
0 1 2 3 
2 ] 
4 
rlx-••·~-r 
sua freq 
: curr _prefix_sWI - k = 0 (in hash -~;p)·: 
; --+ count +• prefix_sum_map[0] : 
I +s 1 I 
1 _ ..... - - - - - - - - - - - - - - - .. ~ - ~ - - ~---- - - - - - .. - .. ' 
Store the ( curr _prefix_sumJ freq) pair (3, 1) in the hash map before moving on to the next 
value. 
We now have a strategy for processing each value in the array: 
1. Update curr _prefix_sum by adding the current value of the array to it. 
2. If curr _prefix_sum - k exists in the hash map, add its frequency 
( prefix_sum_map[ curr _prefix_sum - k]) to count. 
3. Add ( curr _prefix_sum, freq) to the hash map. If the key is already present increase its 
frequency; if not, set it to 1. 
Repeat this process for the rest of the array: 
k = 3 
curr_prefix_sum = 2 
t [ 1 2 -1 1 2 ] 
0 1 2 3 4 
rU-••;-jp 
SUII freq 
-----------· --------·----- -----: curr _prefix_sum - k • -1 (not in h~;h -~p): 
: --+ continue : 
- - - - - - - - - - - - - - - - .. - - - - - - .. - - - - - • - - ..... - .... . 1 
182 I Chapter 10. Prefix Sums 
k"' 3 p[C]refix_sum 111ap 
1 curr prefix sum • 3 
- r 
[ 1 2 -1 1 2 ] 
e 1 2 3 4 
k = 3 
curr prefix sum • 5 
- - t 
[ 1 2 -1 1 2 ] 
e 1 2 3 4 
1 
1 
SUII freq 
prefix su111_map 
2 1· 
3 2 
1 1 
0 I 1 
SUffl freq 
: curr _prn1x:s;,; -: i -;,,-9-(1,;-h~~h-.-;;p)-: 
: ---t ,ount +• prdix_s&a_up[t] 
-1 
------------------------ ---------~ 
:·;u-r-;.~;;iix""_~~ -:: -.;-;.-2 -(1~ -h~;h -;.;p)-: 
; ---... count += pre-fix_sua_map[2] j 
: +• 1 ' 
-- -... -------------------- -------- --' 
Once we've processed all the prefix sum values, we return count, which stores the number of 
subarrays that sum to k. 
Implementation 
def k_sum_subarrays_optimized(nums: List[int], k: int) - > int: 
count= 0 
# Initialize the map with 0 to handle subarrays that sum to 'k' 
# from the start of the array. 
prefix_sum_map = {0: 1} 
curr_prefix_sum = 0 
for num in nums: 
# Update the running prefi x sum by adding the current number. 
curr_prefix_sum += num 
# If a subarray with sum 'k' exists, increment 'count' by the 
# number of times it has been found . 
if curr_prefix_sum - kin prefix_sum_map: 
count+= prefix_sum_map[curr_prefix_sum - k] 
# Update the frequency of ' curr_prefix_sum' in the hash map. 
freq= prefix_sum_map.get{curr_prefix_sum, 0) 
prefix_sum_map[curr_prefix_sum] =freq+ 1 
return count 
Complexity Analysis 
Time complexity: The time complexity of k_sum_subarrays_optimized is O(n) because we iter­
ate through each value in the nums array. 
Space complexity: The space complexity is O(n) due to the space taken up by the hash map. 
K·Sum Subarrays I 183 
Product Array Without Current Element 
Given an array of integers, return an array res so that res[i] is equal to the product of all 
the elements of the input array except nums [ i] itself. 
Example: 
I 
Input: nums .. [2, 3, 1, 4, 5) 
Output: [60, 40, 120. 30, 24) 
Explanation: The output value at index O is the product of all numbers except nums[0] (3 . 
1 . 4 • 5 = 60). The same logic applies to the rest of the output 
Intuition 
The straightforward solution to this problem is to find the total product of the array and divide it 
by each of the values in nums individually to get the output array: 
product= 120 
~ [ 120 120 120 120 120] [ 2 3 1 4 5 1 ~ res = 2 3 1 4 5 
res = [ 60 40 120 30 24] 
This approach allows us to solve the problem in linear time and constant space. However, a paten• 
tial follow-up question by an interviewer is: what if we can't use division? Let's explore a solution 
to this. 
Avoiding division 
A brute force approach involves calculating the output value for each index one by one. This would 
take O(n) time per index, leading to an overall time complexity of O(n2), where n denotes the length 
of the array. This is inefficient, so let's look at other approaches. 
An important insight is that the output for any given index can be determined by multiplying two 
things: 
1. The product of all numbers to the left of the index. 
2. The product of all numbers to the right of the index. 
p 
[ 2 3 1 4 5 ] 
product = 6 product = 20 
res[i) = 6 • 20 
= 120 
Why is this helpful? If we have precomputed the products of all values to the left and right of each 
index, we can quickly calculate the output for each index. More specifically, we would need two 
arrays that contain the left and right products of each index, respectively: 
• left_products : an array where left_products[ i] is the product of all values to the left of 
i.. 
184 I Chapter 10. Prefix Sums 
• right_products : an array where rig ht_products (1 J is the product of an values to the ri&ht 
of i. 
To obtain the left_product s array, we need to keep track of a cumulative produd of all elffl'lents 
we encounter as we move from left to right. The value of this product at a specific index should 
represent the product of all values to its left. The same is true of the right_prod ucts array, but 
the cumulative products start from the right Once we have these arrays, multiplying the left and 
right product values at each index gives us the output value of that index. 
nums .. [ 2 3 1 4 s ] 
left_pr oducts = [ 1 2 6 6 24 1 
• • • • • 
right_products = [ 60 20 20 s 1 ] 
II 
" " 
II u 
res= [ 60 40 120 30 24 ] 
Since the left and right product arrays are formed through cumulative multiplication, this leads us 
to the concept of prefix products . 
Prefi•x products 
Prefix prod ucts are created in the same way as a prefix sum array, with two key differences: 
1. Instead of cumulative addition , we use cumulative multiplication. 
2. We initialize the prefix product array with 1 instead of 0, to avoid multiplying the cumulative 
products by 0. 
Let's try creating the left_products array, initializing it with 1 at index 0: 
nums = [ 2 3 1 4 5 1 
left_products = [ 1 ] 
For each subsequent index in the left _products array, we calculate its value by multiplying the 
running product by the previous value in the nums array: 
nums = [ 2 3 1 4 s ] 
~ 
l eft_pro ducts [ 
.,.,,,*~ ] = 1 2 
nums = [ 2 3 1 4 5 ] 
~ 
left_products 
.,,::,,*~ 
] = [ 1 2 6 
nums = [ 2 3 1 4 5 ] 
':,I 
,..,,*~ ] left_products = [ l 2 6 6 
Product AAay Without Current Element l 185 
nums • [ 2 
left_products = [ 1 
3 
2 
1 
6 
4 S ] 
""">l 
*~ 6/f 24) 
The same can be done for the r ight_products array, but starting on the right and moving leftward: 
nums = [ 2 3 1 4 s ] 
right_products = [ 1 ] 
nums = ( 2 3 1 4 s ] 
It:!' 
v:-•~ 
] right_products = [ s 1 
nums = ( 2 3 1 4 5 ] 
It"" 
v:-•~ 
right_products = [ 20 5 1 ] 
nums = [ 2 3 It"" 1 4 5 ] 
[ 
v:-•~ 
] right_products = 20 20 5 1 
nums = [ 2 3 1 4 5 ] It:"' 
V:- *~ 
] right_products = [ 60 20 20 5 1 
Once both arrays are populated, we can compute each value of the output array, where res(iJ 
is equal to the product of left_products[i] and right_products[i], as previously demon­
strated . 
Reducing space 
We have successfully found a solution that doesn't involve division and runs in linear time. How­
ever, this solution takes up linear space due to the left and right product arrays. Can we compute 
the output array in place without taking up extra space? 
An important thing to realize is that we don't necessarily need to create the left and right product 
arrays to populate the output array. Instead, we can directly compute and store the left and right 
products in the output array as we calculate them. 
This can be done in two steps: 
1. First. populate the output array (res) the same way we populated left_products. This pre­
pares the output array to be multiplied by the right products : 
nums = [ 2 3 1 4 5] 
left_products = [ 1 2 6 6 24 ] 
res = [ 1 2 6 6 24 ] 
----------~ 
186 I Chapter 10. Prefix Sums 
2. Then , instead of populati ng a r i ght _prod ucts array, we directly multiply the running product 
from the right (right_product) int o the output array: 
nums = [ 2 
res = [ 1 
3 
2 
1 
6 
.--- -- - - -- - -- - - - -- ---- - --- - - - -, 
, right_product • 1 
: res [i] • res(i] • ri ght_product 
5) I • 24•1 
cp 
4 
I • 24 I 
6 24 ) I I 
• , right_product • right_product • nums[i] , 
: • 1 • 5 : 
' " . :_ ---------_:~~ = ----------_: 
_________ . _,.,,.,,,._,__~~---~-~-- ------ ---
m : res[ i ] • res[i ] • right_product : 
nums = [ 2 
res= [ 1 
nums = [ 2 
res = [ 1 
nums = [ 2 
re s = [ 1 
~ 
num.s = [ 2 
res = [ 60 
3 
2 
3 
2 
p 
3 
t,0 
3 
40 
1 
6 
p 
1 
·120 
-~-
1 
120 
1 
120 
Implementation 
1' I • 6 • 5 I 
4 
4 
30 
4 
30 
4 
30 
5) I • 30 I I 
24 J 
5 ] 
24] 
5 ] 
24] 
5 1 
241 
, ri ght product~ ri ght_product • nums[i] • 
I - I 
.. 5 • 4 
• 20 
------------- -------- -------~ 
--------- --------- -------- ---res[ i ] = res[i] • right _product 
= 6 • 20 
= 120 I I 
, right_product = ri ght_pr oduct • nums[i] 1 
: = 20 • 1 : 
= 20 
I 
-- -------------- -------------
--- ---------- ----------------I 
1 res[i] = res[!] • right_product 
I 
= 2 * 20 I . 
I = 48 
I 
I I 
1 right_product = right_product • nums[i ] 1 
I I 
I • 20 • 3 I 
= 60 
· 1 
I 
------- ------- ------- --- -----
------------------- -~--------
f res[i] = res[i ] * ri ght_product 
= 1 • 60 I 
I • 60 ' I I 
, right_product = right_product • nums[i] 1 
: =60 • 2. : 
I = 120 
I I 
-----------------------------
def product_array_wi t hout_curr ent_element( nums: List[int]) -> Li st[int] : 
n = len(nums) 
res = [1] * n 
# Popula t e the output with the r unni ng l eft product . 
Product Array Without Current Element I 187 
L. 
for i in range(l1 n): 
res[i] a res[i - 1] • nums[i - 1) 
# Multiply the output with the running right product, from right to 
# left. 
right_product = 1 
for i in range(n - 11 -11 -1): 
res[i] •• right_product 
right_product •• nums[i] 
return res 
Complexity Analysis 
Time complexity : The time complexity o~ product_array_without_current_element is O(n) 
because we iterate over the nums array twice . 
Space complexity: The space complexity is 0(1). The res array is not included in the space com­
plexity analysis. 
188 I Chapter 10. Prefix Sums 
Ill 
Trees 
,Introduction to Trees 
A tree is a hierarchical data structure composed of nodes, where each node connects to one or 
more child nodes. Each node in a tree contains the data it stores (val) and references to its child 
nodes. The most common type of tree is a binary tree, in which each node connects to up to two 
children: a left child and a right child. 
node 
A 8 8 
node.left node.right 
Below is the implementation of the TreeNode class: 
class TreeNode: 
def _init_(self, val): 
self.val= val 
self.left= None 
self.right= None 
Terminology: 
• Parent: a node with one or more children. 
• Child: a node that has a parent. 
• Subtree: a tree formed by a node and its descendants. 
• Path: a single, continuous sequence of nodes connected by edges. 
• Depth: the number of edges from the root to a given node. 
Attributes of a tree: 
• Root: the topmost node of the tree and the only node without a parent. 
• Intermediate node: a node with a parent node and at least one child. 
• Leaf: a node with no children. 
• Edge: the connection between two nodes. Trees usually have directed edges, meaning the 
I 189 
I.; 
edges only point from parent to child. 
• Height: the length of the longest path from the root to a leaf.
1 
rparent 
path froe 
node 2 tlo 
node 6 
. . .. . root 
/ 
2/ 
root node' node's 
left cllt height • 3 btrte 
: ' ' 
leaf nodes 
In the following discussions, we primarily focus on binary trees. 
Tree Traversals 
Depth-first search (DFS) 
DFS is a method for exploring all nodes of a tree by starting at the root and moving as far down a 
branch as possible, before backtracking to explore other branches. 
DFS is typically implemented recursively, following a structure similar to the code snippet below: 
def dfs(node: TreeNode): 
if node is None: 
return 
process(node) # Process the current node. 
dfs(node.left) # Traverse the left subtree. 
dfs(node.right) # Traverse the right subtree. 
The above recursive implementation follows the order of preorder traversal. Two other common 
DFS traversal techniques include inorder traversal and postorder traversal. Here's how they differ: 
Some ?ources _may define the_ ~eight of a tree ~ifferently. In t_his.book, we use a definition that makes~ 
recursive algorithms more lntuttive. Here, the he, ght of a tree with Just one node is considered 1. 
190 I Chapter 11. Trees 
Preorder traversal lnorder traversal Postorder traversal 
- process(node) - dfs(node.left) - dfs(node.left) 
- dfs (node. left) 
- dfs(node.right) 
- process(node) 1 - dfs(node.right) 
- dfs(node.right) 1 - process(node) 
OFS has many use cases and is the most common choice for tree traversal. 
• Preorder traversal is the most common type of DFS traversal. It's also used when we need to 
process the root node of each subtree before its children. 
• lnorder traversal is used when we want to process the nodes of a tree from left to right 
• Postorder traversal is the least frequently used traversal method, but is important when each 
node's subtrees must be processed before their root 
The problems in this chapter explore the use cases of DFS in more detail, providing practical ex­
amples of when and how to apply these traversal methods. 
Breadtih-first search (BFS) 
BFS traverses the nodes of a tree level by level. It processes the nodes at the present level before 
moving on to nodes at the next depth level. 
BFS is typically implemented iteratively using a queue, and the reason for this will become clear 
as we explore the problems in this chapter. The basic structure of BFS is reflected in the following 
code snippet: 
def bfs(root: TreeNode): 
if root is None: 
return 
queue= deque([root]) 
while queue: 
node= queue.popleft() 
process(node) # Process the current node. 
if node.left: 
# Add the left child to the queue. 
queue.append(node.left) 
if node. right: 
# Add the right child to the queue. 
queue.append(node.right) 
BFS is commonly used to find the shortest path to a specific destination in a tree, or to process the 
tree level by level. When it's important to know the specific level of each node during traversal, 
we use a variant of BFS called level-order traversal, which is discussed in detail in this chapter. 
Complexity breakdown 
Introduction to Trees I 191 
J 
Below, n denotes the number of nodes in the tree, and h denotes the height of the tree. 
Operation Time j Space j Description 
I OFS visits each node, resulting in an O(n) time complexity. 
I 
The space complexity is determined by the maximum depth 
of the recursive call stack, which can be as deep as the 
DFS O(n) O(h) , height of the tree, h. In the worst case, the height of the tree 
' is n. In a balanced tree whose height is minimized, the height 
1 of the tree is approximately log(n). 
BFS O(n) O(n) 
: BFS visits each node, resulting in an O(n) time complexity. 
J The space complexity is determined by the maximum 
' number of nodes stored in the queue at any time. In the 
: worst case, the queue can store the entire bottom level of 
; the tree, which could contain around n/2 nodes. 
Real-world Example 
file systems: In many operating systems. the file system is organized as a hierarchical tree struc­
ture. The root directory is the root of the tree, and every file or folder in the system is a node. 
Folders can have subfolders or files as child nodes, and this structure allows for efficient organi• 
zation, navigation, and retrieval of files. When you browse through folders on a computer, you're 
essentially navigating a tree structure . 
Chapter Outline 
( Tr:es) . . . ... -······ ............. --····------····-.................. --.. , . . 
,- - ' 
DFS 
- Invert Binary Tree 
- Balanced Binary Tree Validation 
- Binary Search Tree Validation 
- Lowest C0111110n Ancestor 
- Build Binary Tree From Preorder and 
Inorder Traversals 
- Maximum Sum of a Continuous Path in a 
Binary Tree 
- Binary Tree S'(11111etry (BONUS PDF) 
- Kth Smallest Number in a Binary Sear.ch 
Tree (BONUS PDF) 
- Serialize and ioeserialize a Binary 
Tree (BONUS PDF) , _____________ _____________ ___ ___ , 
v , 
' 
-- -------, 
: BFS 
1 - Rightmost Nodes of a Binary Tree 
I 
, - Widest Binary Tree Level 
- Binary Tree Columns (BONUS PDF) 
I 
I 
I 
I 
I 
I 
~ I 
--- ---- --- --- -------------·' 
Note that some of the problems listed under DFS can be solved using BFS or other traversal alg • 
rithms, too. The same applies to the problems under BFS. 
0 
192 I Chapter 11. Trees 
Invert Binary Tree 
Invert a binary tree and return its root. When a binary tree is Inverted, it becomes the 
mirror image of itself. 
Example: 
► 
Intuition - Recursive 
To invert a binary tree is to essentially 'flip' the tree along a vertical axis, as visualized below: 
To understand how we invert a binary tree algorithmically, let's focus on how the positions of nodes 
change after the inversion. For example, pay attention to nodes 8 and 9 in the above tree. After 
the tree is inverted, we see that they've swapped places relative to their parent node: 
The key observation is that this swap of the left and right child happens to each node in the binary 
tree during inversion. 
It's also important to note that when a left child node moves to the right all nodes under it move 
as well, and the same happens when a right child moves to the left. In other words, we swap the 
left subtree and the right subtree of each node. This indicates we're not just swapping the left and 
right node values, but the nodes themselves. 
Invert Binary Tree I 193 
swap node.left 
and node.right 
& t ·nvert a binary tree we swap the left and right children of every node. Now, let's There,ore. o 1 • d · explore a tree traversal algorithm that allows us to o this. 
Depth-first search 
t t gy is to visit every node in the binary tree and swap its left and right children. There's no 
Our s ra e . . h d Th" I tre particular order in which we need to v1s1t t e no es. 1s means we can emp oy any e traversal 
algorithm. as long as every node is visited. 
Let's tackle this problem recursively using ~FS. After swapping_ the le~ and righ~ children ~f the root 
node, we recursively call our invert function on the left and nght children to invert their subtrees 
as well. 
Implementation - Recursive 
d f invert_binary_tree_recursive(root: TreeNode) - > TreeNode: 
e # Base case : If the node is null, there ' s nothing to invert. 
if not root : 
return None 
# swap the left and right subtrees of the current node. 
root.left, root . right= root.right, root.left 
# Recursively invert the left and r i ght subtrees. 
invert_binary_tree_recursive(root.left) 
invert_binary_tree_recursive(root . right) 
return root 
Complexity Analysis 
Time complexity: The time complexity of invert_binary_tree_recursive is O(n), wherende­
notes the number of nodes in the tree. This is because the algorithm traverses each node of the 
binary tree exactly once. 
Space complexity: The space complexity is O(n) due to the space taken up by the recursive can 
stack , which can grow as large as the height of the binary tree. The largest possi1ble height of a 
binary tree is n. 
Intuition - Iterative 
As a starting point, we can try developing an iterative DFS solution by using the recursive DFS 
solution as a reference . In the recursive solution , each time a call is made to the left or rightchffd, 
it's added to a recu rsive call stack. 
Ultimately, the recursive call stack is a stack, which means we can use a stack to mimic the recur• 
approach . Let's try using a stack on the following tree . Start by adding the root node to the s: 
194 I Chapter 11. Trees 
w stack 
The top of the stack contains the root node, node 5. Let's pop it off so we can swap its left and 
right subtrees : 
-----node= stack.pop 
--------~--------------' I 
, swap node.left and node.right , 
l_ - - - - - - - - - - - - - - - - - - - - - _ , 
After the swap, let's add node S's left and right children to the stack so their subtrees can be 
inverted in future iterations: 
stack 
push node. right 
push node.left 
The node at the top of the stack is now node 1, which we should pop off to swap its left and right 
subtrees and add its children to the stack: 
-+-':t-+---t-4node = stack.pop 
0 
stack 
0 
© 
0 
stack 
1• I 
~ swap node. left and node. right , 
I I 
---- ---- ---------------
push node.right 
push node.left 
Invert Binary Tree I 19 5 
-
We repeat the above process of iteratively swapping left and right subtrees until the stack is empty, 
indicating that all nodes have been processed. 
def invert_binary_tree_iterative(root: TreeNode) ·> TreeNode: 
if not root: 
return None 
stack'"' [root] 
while stack : 
node= stack.pop() 
# Swap the left and right subtrees of the current node. 
node . left, node.right= node.right, node.left 
# Push the left and right subtrees onto the stack. 
if node.left: 
stack.append(node . left) 
if node . right: 
stack.append{node.right) 
return root 
Complexity Analysis 
Time complexity: The time complexity of invert_binary_tree_iterative is O(n) because it 
processes each node in the binary tree exactly once. 
Space complexity: The space complexity is O(n) due to the space taken up by the stack, which can 
grow as large as the height of the binary tree. The largest possible height of a binary tree is n. 
Interview Tip 
,-- ----------- -- ---- ---------- -- -------------- ---------- -----------
11 
\ 
Tip: Use a stack to convert a recursive solution to an iterative one. 
•◊ I 
A common follow-up an interviewer may ask is to solve a problem iteratively rather than re­
cursively . This approach is particularly useful when the tree's height can be large, and we want 
to avoid potential stack overflow errors . For example, this could happen in Python, where the 
maximum recursion depth is set to 1000 by default. It's useful to understand that a stack can 
often be used to transform recursive solutions into iterative ones . 
---- ---- ----- ----- --------- ------------ ----- ---------------------} 
196 I Chapter 11. Trees 
Balanced Binary Tree Validation 
Determine if a bi_nary !ree is height-balanced, meaning no node's left subtree and right 
subtree have a height difference greater than 1. 
Example: 
---imbalanced: 
left subtree height. e 
.i right subtree height = 2 
' ·' 
I Output: False 
Intuition 
For a binary tree to be balanced, all its subtrees would need to be balanced too. This implies that 
the height difference between the left and right subtrees of each node should be at most 1. A 
difference greater than 1 indicates a height imbalance. 
This suggests we need a way to determine the heights of the left and right subtrees at each node 
in order to evaluate if the subtree rooting from that node is balanced or not 
A key insight is that the height of a tree is equal to the depth of Its deepest subtree, plus 1, to 
include the tree's root node. 
I 
height= 1 + max(left_height, right_height) , 
c 1 + max(2, 1) 
1 
- 3 
The above formula reveals a recursive relationship, where we can recursively determine the heights 
of the left and right subtrees to calculate the height of the current subtree. The base case of the 
recursion would be returning O upon encountering a null node, since they have a height of 0. 
The diagram below displays the heights returned from the left and right children of each node, and 
shows how we determine if a subtree is imbalanced. This highlights the recursive process, where 
values bubble up from the bottom and make their way up to the root node. At each node, we also 
evaluate whether that node represents a height-balanced subtree. This reveals an imbalance at 
node 7: 
Balan.ced Binary Tree Validation I 197 
left_he i ght • 0, right_height • 2 
: ~ height difference .. 2 > 1 ---+ iltbalanced 
7 <· -,,2 
I , 
H er: there's a flaw in only returning the subtree 's height at each node: upon detecting node 
owev ' · tu ·ts h · h ·t d Th 
7 . . balanced, all we did about this was re rn I e1g t to I s parent no e. is consequently 
,s ,m 'ts parent node (node 5) could be mistakenly considered balanced. 
means 1 
A ·mportant thing to remember is that if one subtree is imbalanced , the entire tree Is consldeftd 
1,;~alanced. This means ~ode 5 should also be ma~ked ~s imb~lanced. We can fix this by returning 
_ 1 upon encountering an imbalanced node, essentially informing parent nodes of this Imbalance: 
3 .,_-1 ,,- ·) 5 ,-- ... , 
• • • r--+ imbalanced 
7 <-. ' .2 
' ' 
. 
I 
To finalize our answer, we return false if the root node of the binary tree returns -1, and true 
otherwise . 
Implementation 
def balanced_binary_tree_validation(root: TreeNode) -> bool: 
return get_height_imbalance(root) I• -1 
def get_height_imbalance(node : TreeNode) -> int: 
# Base case: if the node is null , its height is e, 
if not node : 
return 0 
# Recursively get the height of th e l eft and right subtrees . If 
# either subtree is imbalanced, propagate -1 up the tree. 
left_height = get_height_imbalance(node . left) 
right_height = get_height_imbalance(node.right) 
if left_height == -1 or right_height =~ -1: 
return •1 
# If the current node ' s subt ree is imbal anced 
# (height difference> 1), return -1. 
if abs(left_height • right_height) > 1: 
return -1 
198 I Chapter 11. Trees 
I l 
l 
# Return the height of the current subtree. 
return 1 + max(left_heightj right_height) 
Complexity Analysis 
Time complexity: The time complexity of balanced_binary_tree_validation is O(n). where ,a, 
denotes the number of nodes in the tree. This is because it'recursively traverses each node of the 
tree once. 
Space complexity: The space complexity is O(n) due to the space taken up by the recursive call 
stack, which can grow as large as the height of the binary tree. The largest possible height of a 
binary tree is n. 
Balanced Binary Tree Validation I 199 
I 
'j 
I 
Rightmost Nodes of a Binary Tree 
R t t • •ng the values of the rightmost nodes at each level of a binary tree. e um an array con am, 
Example: 
I Output [1, 3, 6, 11] 
Intuition 
At first glance, the solution to this problem mi~ht seem
1 
as simple as trav~rsi ng t~e rightmost branch 
of the tree until we reach a leaf node. But this doesn t work. Why not. Consider the tree below. 
We see that traversing just the rightmost branch results in missing the rightmost node at the fourth 
level of the tree: 
,-... 
' 
··-
' ' ' \ output: [ 1 3 6] 
I 
I 
I 
I , , 
'expected output: [ 1 3 6 11] 
~missing 
This means we need to consider the entire tree to attain the correct output, and not just a single 
branch. What would be useful is a way to traverse the tree level by level, allowing us to identify 
and retrieve the last (i.e., rightmost) node at each level. 
We know BFS traverses nodes level by level. However, standard BFS doesn't provide explicit mark­
ers for when one level ends and another begins. In contrast. there is a type of BFS traversal that 
allows us to process one level at a time. This algorithm is called level-order traversal. 
level-order traversal 
The core idea of level-order traversal is that at any level of the tree, the children of the nodes at 
~hat l~vel comprise the next level. This means the children of level l's nodes make up level 2, and 
hkew~se, the children of level 2's nodes make up level 3, and so on. To see how this works, consider 
the binary tree below, with the BFS queue initialized with the tree's root node: 
200 I Chapter 11. Trees 
queue • [ Q)] 
We know level 1 consists of only the root node. So, the chi'ldren of the root make up the nodes of 
the second level. Let's pop the root node off and then add. its children to the queue: 
Level 1 : 
, ' , ' , . 
push push 
node . left node. right 
queue= [ ¢ l ! 
node= queue.pop 
Since we've removed the only level 1 node from the queue and added its children, the queue now 
only contains the nodes of level 2. Therefore, the size of the queue currently corresponds to the 
number of nodes in level 2. 
Level 2: 
, 
I ' ' 
queue= [ @ 
--------- ---- -----------' I 1 siz.e of queue = size of level 2 , 
'----- - ' - -- - -- - - - --·----- - -' 
The current queue size is 2, indicating the second level has 2 nodes. So, let's pop off the next 2 
nodes in the queue and add their children to the queue: 
Level 2: . 
I \ \ 
I \ \ 
I \ 
0 queue• [ ¢ 
node= queue.pop 
push push 
node.left node.right 
l l ,-, ,-, 
14 I I 5 I ] ,_ , ' -, 
Rightmost Nodes of a Binary Tree I 201 
Level 2: 
, ' , ' . . 
queue= [ cp 
node= queue.pop 
push 
node.left 
l ,-, 
I 6 I ) ,_, 
After the two nodes on the second level have been popped off the queue, the remaining nodes in 
the queue represent the third level. 
Level 3: 
I ' ' 
I ' ' \ . 
queue= [ 0 0 
' -----. , size of queue • size of level 3 , 
,_ - - - - -- - - - - - - - - -----_. --_, 
The size of the queue is 3, meaning that to process the third level, we must process the next 3 nodes. 
To summarize this process, we st.a~ by placing th: root n?de in the queue, ~here the root node 
represents the first level. Then, begm BFS by entering a wh 1le-loop that continues until the queue 
is empty, meaning all nodes in the tree have been visited. For level-order traversal: 
1. Determine the level size: Collect the current size of the queue (level_size) to find the num­
ber of nodes in the current level. Initially, the queue will only contain the root node, indicating 
the first level is of size 1. 
2. Process the current level: For each node at this level, pop it from the queue and add itschl-
dren to the queue. 
After processing all nodes of the current level, the queue contains all the nodes of the next levei 
Repeat steps 1 and 2 to process the next level. When the queue is empty, all levels have be~ 
processed. 
Once we know how to traverse the tree level by level, the rightmost node at each level is obtained 
by collecting that level's last node: 
202 I Chapter 11. Trees 
Level 1: 
Level 2: res• [ 1 3 6 11] 
Level 3: 
Level 4: 
Implementation 
def rightmost_nodes_of_a_binary_tree(root: TreeNode) -> List[int]: 
if not root : 
return [] 
res = [] 
queue~ deque([root]) 
while queue: 
level_size = len(queue) 
# Add all the non- null child nodes of the current level to the 
# queue. 
for i in range(level_size) : 
node= queue. popleft() 
if node. left : 
queue. append(node. left) 
if node.right: 
queue. append(node.right) 
# Record this level's last node to the result array. 
if i == level_size - 1: 
res.append(node.val) 
return res 
Complexity Analysis 
Time complexity: The time complexity of rightmost_nodes_of _a_binary_tree is O(n), where n 
denotes the number of nodes in the tree. This is because we process each node of the tree once 
during the level-order traversal. 
Space complexity: The space complexity is O(n) due to the space taken up by the queue. The 
queue's size will grow as large as the level with the most nodes. In the worst case, this occurs at 
the final level when all the last-level nodes are non-null, totaling approximately n/2 nodes. Note 
that the res array does not contribute to the -space complexity. 
Rightmost Nodes of a Binary Tree I 203 
Widest Binary Tree Level 
Return the width of the widest level in a binary tree, where the width of a level is defmed as the distance between its leftmost and rightmost non-null nodes. 
Example: 
7 
I Output: 7 
Intuition 
Let's first understand how width is denned in a binary tree. An important distinction to make~ that the width of a level is not necessarily ,equivalent to the number of nodes in tnat level. 
width .. 1 
number of nodes s 1 
width= 2 
number of nodes= 2 
width = 4 
number of nodes= 3 
,-, I',.., 
lrulJ I lrull 1 ,_, , _,. width• 7 
number of nodes .. 4 
7 
As we can see, the null nodes between the leftmost and rightmost nodes are considered In tlie width, as well. 
Think about a data structure in which determining the width or distance between two elernellts is simple, such as an array, where the distance of two elements can be obtained by the diff~ between their indexes. If our binary tree also has indexes, it would similarly be possible to 0~ 
the width between two nodes at a level. Let's explore a method to assign an index to each node. 
Indexing a binary tree 
Below, we see how indexes can be assigned at each node, starting with index O for the root "Ode: 
204 I Chapter 11. Trees 
,· , ,ru1.1, '_, s 
' ' ' ' ,--, , .. , 
I ,ull I I nw.l 
' - 'U , _, 
6 
width• (9 - 8) + 1 
• 1 
width• (2 - 1) + 1 
• 2 
width• (6 - 3) + 1 
,. 4 
width• (13 - 7) + 1 
• 7 
These indexes enable us to calculate the width of a level using rightmost_index -
leftmost_index + 1, as shown in the diagram above. Note, the indexes at the null nodes are 
added only for visualization. 
But how can we set up something like this? The key observation is that each node's index can be 
determined from its parent's index. We can derive the following relationship for any node at index 
i: 
• Its left child will be at index 2*i + 1. 
• Its right child will be at index 2*i + 2. 
Now, we just need a way to traverse each level of the tree to determine the width at individual 
tevels, allowing us to obtain the width of the widest level in the tree. We can use level-order 
traversal for this. 
Level-order .traversal 
If you're unfamiliar with the level-order traversal algorithm, study the Rightmost Nodes of a Binary 
Tree problem before continuing . 
Remember, level-order traversal utilizes a queue to process the binary tree nodes. In this problem, 
whenever we push a node into this queue, we also push its respective index along with it, to know 
which index it's associated with . 
The width of a level can be calculated using rightm :ost_index - leftrnost_index + 1. To per­
form this calculation, we need the index of the first (leftmost) and last (rightmost) nodes of that 
level. Here's how we obtain these indexes: 
• Set leftmost_index to the index at the first node of the level. 
• Start rightmost_inde x at the same point as leftmost_index and update it as we traverse 
the level. This way, it will eventually be set to the last index after traversing the level. 
. 
/ .. 
rroll • 
't • I 
I \ 
\ 
..., .. 
/ ' , ' 11"i.1ll.1 irw.11 ,_.,. ,_.1 
As we calculate the width at each level, we keep track of the largest width using max_width , rep-
Widest Binary Tree Lev.el I 205 
resenting the width of the widest level in the binary tree. 
Implementation 
def widest_binary_tree_level(root: TreeNode) -> int: 
if not root : 
return 0 
max_width .. 0 
queue= deque([(root, 0)]) # Stores (node, index) pairs . 
while queue: 
level size .. len(queue) 
# set-the 'leftmost_index' to the index of the first node in 
# this level . Start 'rightmost_index• at the same point as 
# 'leftmost_index' and update it as we traverse the level, 
# eventually positioning it at the last node. 
leftmost_index = queue[0][1] 
rightmo~t_index 9 l@ftmost_ind@x 
# Process all nodes at the current level. 
for_ in range(level_size): 
node, i = queue.popleft() 
if node.left: 
queue.append((node.left, 2*i + 1)) 
if node.right: 
queue.append((node.right, 2*i + 2)) 
rightmost_index = i 
max_width = max(max_width, rightmost_index - leftmost_index + l) 
return max_width 
Complexity Analysis 
Time comp.lexity: The time complexity of widest_binary_tree_level is O(n), where n denotes 
the number of nodes in the tree. This is because we process each node once during level-order 
traversal. 
Space complexity: The space complexity is O(n) due to the space taken up by the queue. Th 
queue's size will grow as large as the level with the most nodes. In the worst case, this occurs~ 
the last level when all the last-level nodes are non-null, totaling approximately n/2 nodes. 
206 I Chapter 11. Trees 
Binary Search Tree Validation 
Verify whether a bf nary tree Is a valid binary search tree (BSTI. A BST is a binary tree where 
each node meets the following criteria : 
• A node's left subtree c;ontains only nodes of lower values than the node's value. 
• A node's right subtree conta ins only nodes of greater val'ues than the node's value. 
Example: 
! Output: F-alse 
Explanation: This tree has Mo violations of the BST criter ia: 
• Node S's left subtree contains node 6, ar;id node 6's value is greater than 5. 
• Node 7 has a left child with the same value of 7. 
Intuition 
A BST maintains a logically sorted order of values by complying with the criter ia specified in the 
problem descripti on. That is, the left subtree of a node with value x must consist of values less 
than x, and its right subtree must consist of values strictly greater than x. 
al l left s ubtree val ues < x < all right subtree values 
In addition, all nodes in the left and right subtrees of the above diagram must follow these criteria, 
too. 
Since evaluating subtrees is important in determining if a tree is a BST, let's try a recursive DFS 
approach to solve this problem. Consider this example: 
Binary Search Tree Validation I 207 
There's nothing to assess at the root node because it can contain any value. So, let's have a look at its children . Here's how we assess these nodes based on the BST rules: 
• All nodes to the left of node 5 should be less than 5. So, when we make a recursive call to its left child, we pass in an upper bound of 5. 
• All nodes to the right of node 5 should be greater than 5. So, when we make a recursive cal to its right child, we pass in a lower bound of 5. 
is_within_bounds(node.left, 
lower_bound = 
upper_bound == 
is_wi thin_bounds (node. right, 
, lower_bound = s, 
'\ upper _bound = +oo) 
\ ..., 
Let's now consider node 2. It satisfies its specified lower and upper bounds of -oo and 5, respec. tively. So, let's verify its subtrees. Applying the same logic as before, node 2's left child should have an upper bound of 2, while its right child should have a lower bound of 2 . 
is_within_bounds( 
node.left, 
lower_bound = -•, 
upper _bound :; 2 ) 
. ..r":i) 
--- '--'--------- ----is_within_bounds( ,-S. - ... , node. right, )-J, 
\ ' , lower_bound = 2, / \ 
upper bound == S ) /~ (,,,-.,J , - ' .. /) J ..._., ,_ 
Above, we see that node 6 violates its expected upper bound of 5 (since 6 > 5). This violation indicates we're dealing with an invalid binary tree. Note, node 6 has an upper bound of S because it's a left descendant of node 5. 
We now have a strategy for our DFS function, is_within_bounds(node, lower_bound, upper _bound): 
1. Check if the node. val falls between lower _bound and upper _bound. If it does, continue to the next step. If not, the tree is an invalid BST: return false. 
2. Call is_within_bounds on the left child with an updated upper bound set to the currert node's value: is_within_bounds(node. left, lower _bound, node.val) . 
3. Call is_within_bounds on the right child with an updated lower bound set to the current node's value: is_within_bounds(node. right, node. val, upper _bound). 
4. If both recursive calls return true, then the current node's subtree is a valid BST: return true. 
A minor optimization to make here is to check if the value we get from the recursive callatstep2 is false. If it's false, we don't have to perform step 3 and can just return false straight away, as we already know this tree isn't a BST. 
Implementation 
def binary_search_tree_validation(root : TreeNode) -> bool: 
# Start validation at the root node. The root node can contain any 
208 I Chapter 11. Trees 
# value, so set the initial tower and upper bounds to -infinity and 
# +infinity, respectively. 
return is_within_bounds(root, float('-inf ' ). float('inf')) 
def is_within_bounds(no ,de: Tre.eNode, 
lower_bound : int, upper_bound: int) -> bool: 
# Base case : if the node is null, it sa ·tisfies the BST condition . 
if not nqde : 
return True 
# If the current node's value is not within the valid bounds, this 
# tree is not a valid BST. 
if not lower_bound <node.val< upper_bound: 
return False 
# If the left subtree isn't a BST, this tree isn't a BST. 
if not is_within_bounds (node. left, lower _bound, node, val): 
return False 
# Otherwise, return true if the right subtree is also a BST. 
return is_within_bounds(node.right, node . val , upper_bound) 
Complexity Analysis 
Time complexity: The time complexity of binary _search_ tree_ validation is O(n), where n de· 
notes the number of nodes in the tree . This is because we process each node recursively at most 
once. 
Sp,ace complexity: The space complexity is O(n) due to the space tak,en up by the recursive call 
stack, which can grow as large as the height of the binary tree. The largest possi1ble height of a 
binary tree is n. 
Detailed Recursive Demonstration 
You may be curious how recursion works for problems like this. When we make a recursive DFS 
call in the middle of the code, how is the program able to return to this code and continue running 
the rest of it, after this recursive call finishes? This problem provides an exc-ellent opportunity to 
demonstrate how this is possible . 
The answer is that recursion makes use of a recursive call stack to manage each instance of a 
recursive function call. To illustrate this, we'll revisit the binary tree example discussed earlier, 
stepp ing through the recursive calls for t he first few nodes . We'll also display the recursive call 
stack to help track the state of each call more clearly. 
The first DFS call is made to the root node, which is given a lower and upper bound of - oo and +oo, 
respectively: 
Binary Search Tree Validation I 209 
➔ is_within_bounds(@,-oo,+eo) 
recursive cal stack 
' - -. , lower_bound < 5 < upper_bound 1 
t (•oo) (+oo) ' 
---- --- -------- --- -----
We see that node 5 satisfies its specified lower and upper bounds . 
At each node, after we confirm that its value falls within its expected lower and upper bounds, we 
make a recursive call to its left child before any right children are processed: 
➔ is_with1n_bounds(Q),-oo, 5) 
is_within_bounds(@,-oo,+eo) 
recursive call stack 
--------~- --------- ----1 I 
1 lower _bound < 2 < upper _bound , 
I (•oo) (5) I 
- --- --- -- - --- - ---- -- - -_, 
➔ is_within_bounds(@, ➔0, 2) 
is_within_bounds(@ , ➔0, 5) 
is_within_bounds(@,-,..,) 
recursive call stack 
f - - ---- - - , 
1 lower _bound <· l < upper _bound , 
I (-oo) (2) I ________ _ ___________ __ J 
After processing node 1, which has no children, recursion naturally progresses back to the recursive 
call to node 2, which is now at the top of the stack: 
➔ is_within_bounds(@,--, S) 
is_within_bounds( @, -eo,+oo) 
' recursive call stack 
Continuing from where we left off at this instance, it now processes its right child by making a 
recursive call to it: 
210 I Chapter 11. Trees 
➔ is_within_bounds(@, 2, 5) 
is_wi thin_bounds <@, -oo, 5) 
is_within_bounds(@,-,+•) 
recursive call stack 
------- ---------- --------, lower bound< 6 < upper bound 
- t -<2 > invalid (S) 
Once we reach node 6, the algorithm no,tices that its value violates its expected upper bou,nd. As 
such, it returns false. 
In this DFS solution, the recursion starts at the root node, but values start being returned from 
the leaf nodes and bubble upwards to their parent nodes. Below is a diagram showing how the 
boolean result at each node moves up from the leaf nodes to the root: 
-oo<l<2 2<6H 
invalid 
, - - > return False , , 
5<7P 
invalid 
7<9(+ 00 
Note that nodes 5, 2, and 7 return false because, while their values fall within their bounds, at least 
one node in their subtrees does not. 
Binary Searth Tree Validation I 211 
Lowest Common Ancestor 
Return the lowest common ancestor (LCA) of two nodes, p and q, in a binary tree. The LCA is defined as the lowest node that has both p and q as descendants. A node can be considered an ancestor of itself. 
Example: 
Constraints: 
• The tree contains at least two nodes. 
• All node values are unique . 
• p and q represent different nodes in the tree . 
Intuition 
One strategy to solve this problem is to traverse each node in the tree and evaluate whether the current node at any point is the LCA of p and q. To make this evaluation, it's crucial to know the conditions a node needs to meet to be the LCA 
Let's start by discussing where p or q would need to be for the current node to be at least an ancestor of both. 
Identifying when the current node is an ancestor of p and q 
Consider the following binary tree. Let's explore where p and q would need to be for node 3 to be an ancestor. 
Node 3 is only an ancestor of p and q when both nodes are in node 3's subtree. If they were anywhere else, they would not be descendants of node 3. 
212 I Chapter 11. Trees 
node 3 1s an ancestor if : both p and q 
,a;oe in this subtree 
Now, let's examine the conditions in which a node is the lowest common ancestor of p and q. 
Identifying when the current node is the LCA of p and q 
Let's identiify where in the subtr ee p and q should be to qualify node 3 as the lowest ancestor of 
them both. 
If rode 3 is the LCA, 
where are p and q? 
-one at the right subtree - one at node 3 
-one at the left subtree - one at the left subtree 
LCA LCA 
-one at node 3 
-one at the right subtree 
LCA 
As we can see above, there are three possible cases where node 3 is the LCA. This is because in 
ea,ch case, there isn't a node lower than node 3 tha.t contains both p and q as descendants, making 
node 3 the LCA 
Note that if both p and q were in just one of node 3's subtrees (e.g., the left subtree), node 3 would 
not be the LCA because there would be a node lower in the left subtree that's an ancestor of both 
p and q: 
p q 
What can we derive from these observations? In the three cases where the current node is the 
LCA, p and q were found in exactly two of the following three locations: 
• The current node itself. 
• The current node's left subtree. 
Lowest Common Ancestor I 213 
• The current node's right subtree. 
This indicates that by traversing the tree and checking if p and q are present in two of these loca­tions for each node, we can effectively identify the LCA. 
Depth-first search 
Recursive DFS is well-suited for traversal in this probl em, as it enables us to recursively check each node's left and right subtrees to determine it they contain p or q. 
In the implementation, we can assess the existence of p and q in the three locations previously mentioned, by attaining the following three boolean variables at each node: 
• node_is_p_or_q • (node =• p or node E a q) 
• left_contains_p_or_q = dfs(node.left) 
• right_contains_p_or_q = dfs(node . right) 
Again, two of these variables need to be true for the current node to be the LCA. 
Return statement 
Whenever we make a recursive DFS call, such as dfs (node. left), we expect that call to retum true if the subtree rooting from node . left contains p or q. This means the return statement of our OFS function should return true if either p or q exists anywhere in the current subtree. 
To do this, we return true If any of the above three variables are true, as this would indicate either p or q is somewher e in the current subtree. 
The diagram below shows how the boolean values returned from each node's left and right subtrees help to identify the LCA: 
Implementation 
Note, this implementation uses a global variable because it leads to a more readable solution. How­ever, it's important to confirm with your interviewer that global variables are acceptable. If not You may need to adjust the solution to avoid using them, such as passing the variable as an argument, or finding an alternative approach. 
def lowest_common_ancestor(root : TreeNode, 
p: TreeNode, q: TreeNode) - > TreeNode: 
dfs(root, p, q) 
return lea 
214 I Chapter 11. Trees 
def dfs(node: TreeNode, p: TreeNode, q: TreeNode) -> bool: 
global lea 
# Base case: a null node is neither 'p' nor 'q'. 
if not node: 
return False 
node_is_p_or_q =node== p or mode •:sq 
# Recursively determine if the left and right subtrees contain 'p' 
# or 'q'. 
left_contains_p_or_q = dfs(node.left, p, q) 
right_contains_p_or_q = dfs(node . right, p, q) 
# If two of the above three variables are true, the current node is 
# the LCA. 
if ( 
) : 
node_is_p_or_q 
+ left_contains_p_or_q 
+ right_contains_p_or_q 
=:s 2 
lea= node 
# Return true if the current subtree contains 'p' or 'q'. 
return ( 
) 
node_is_p_or_q 
or left_contains_p_or_q 
or right_contains_p_or_q 
Complexity Analysis 
Time complexity: The time complexity of lowest_common_ancestor is O(n), where n denotes the 
number of nodes in the tree. This is because the algorithm traverses each node of the tree once. 
Space complexity: The space complexity is O{n) due to the space taken up by the recursive call 
stack, which can grow as large as the height of the binary tree. The largest possible height of a 
binary tree is n. 
Lowest Common Ancestor I 215 
Build a Binary Tree From Preorder and lnorder 
Traversals 
Construct a binary tree using arrays of values obtained after a preorder traversal and an inorder traversal of the tree. 
Example: 
Input preorder = [S, 9, 2, 3, 4, 7], inorder = [2, 9, s, 4, 3, 7] 
Constraints: 
• The tree consists of unique values. 
Intuition 
The first question that might come to mind is why both the preorder and inorder arrays are needed to solve this problem. Can't we just use one of them? The reason is that each individual traversal order could represent multiple possible trees. For example. below are some trees that correspond to the following inorder traversal: 
inorder • [ 2 9 5 4 3 7 ] 
If one traversal array isn't enough. it might be possible to build the tree using an additional traversal array as a reference point , to help identify how each node should be placed. 
The root node 
Whatever our approach, we initially need a way to access the root node since the root node~ necessary to construct the rest of the tree. 
To identify where the root node is, let's first remind ourselves how nodes are processed during each traversal algorithm. 
216 I Chapter 11. Trees 
Preorder traversal: lnorder traversal: 
1. Process the current node. 1. Process the left subtree. 
2. Process the left subtree. 2. Process the current node. 
3. Process the right subtree. 3. Process the right subtree. 
Notice that during preorder traversal, the current node is processed before its subtrees. From this. 
we can infer that preorder traversal processes the root node first. meaning the first value In the 
preorder array Is the value of the root node. 
With this established, let's find a method to build the rest of the tree. 
Building the tree 
Consider the preorder and inorder traversal arrays below and the corresponding binary tree: 
preorder = [ S 9 2 3 4 7] 
inorder = [ 2 9 5 4 3 7] 
As mentioned above, we know the first value of the preorder array, 5, is the value of the root node. 
I ritl 
preorder • [ s 9 2 3 4 7] 
0 
Now the question is, what node should be placed next? The preorder array alone isn't enough to 
determine this. So, we should consult the inorder array. 
lnorder traversal first visits a node's left subtree before processing the node itself, so we can deduce 
that all values in the inorder array to the left of S are part of its left subtree. Similarly, all values to 
the right of S in the inorder array belong to its right subtree: 
node S's node S's 
left subtree right subtree 
in order = [ ' 2 _:'.?) 5 G ·..l,_ 7) ] 
i 
Now what? With the root node placed, we have two subtrees to build: node S's left and right 
subtrees. 
If we build the tree starting with the already-created root node, followed by the left subtree and 
then the right subtree, we're effectively building the tree using preorder traversal. This is useful 
Build a Binary Tree From Preorder and lnorder Traversals I 217 
because we happen to have an array of values from a preorder traversal, which means we knoW 
the· exact order in which the nodes should be created. 
I 
As we're building th.e tree using, preorder traversal, the next node to be created at any point will 
be the next value lirl the preorder array. This means we can iterate through the preorder array 
to place each new node. 
Based on this, we know the next node fo be placed will have a value of 9. But how do we know if 
node 9 is a left child or a risht child of 5? 
l preor-der .. [ 5 9 2 3 4 7 ] 
0 0 , ' ' 
, 
OR ' , 
' 
® © 
This is where the inorder array comes in, as it helps us determine the structure of the tree. Cohsider 
the left subtree: 
• When we want to build the left subtree of a node, we look at the part of the inorder array that 
corresponds to the left subtree. In our example, this is the subarray [2, 9). 
• If this subarray is not empty, we proceed to build the left subtree, sta•rting with node 9. 
• If this subarray is empty, it means there is no left subtree, so the current node's left child is 
null. 
inorder ~ [ 2 9 S 4 3 7 ] 
7 left subarray not empty 
---+ left subtree exists 
c:: 
right subarray not empty 
~ right subtree exists 
The same logic applies to the right subtree: we only build it if its ~orresponding inorder subarray 
isn't empty. 
Now, let's devise a strategy for our algorithm. To utilize the two traversal arrays, we can assign a 
pointer to each: 
• A preorder _index points to the value of the current subtree's root node. Once this node is 
created, increment preorder _index so it points to the value of the next node to be created. 
• An inorder _index is used to determine the position of the same value in the inorder array. 
We can find the index of this value by searching through the lnorder array. 
lpreorder_indexJ 
A 
l 
preorder = [ 5 9 2 3 4 7 ] 
inorder _index 
[ 2 I 9] (4,3,7] 
inorder = [ 2 9> 5 4 3 7 1 
At each recursive call, once these indexes are obtained, we: 
1. Create the current node using the value pointed at by preorder _inde x. 
218 I Chapter 11. Trees 
2. Increment preorder _in"ex so it points to the value of the next node to be created. 
3. Make a recursive call to build the current node's left and right subtrees: 
• Pass in the subarray inorder[ 0, inorder _index ~ 1] to build the left subtree . 
• Pass in the subarray inorder[inordeir _inde-x + 1, n - 1) to build the right subtree. 
Optimization - left and right pointers 
One inefficiency of the above approach is that we extract entire s,ub-arrays out of the inorder array 
whenever we make a recursiv:e call, which takes O(n) time each time we do this, where n denotes 
the length of each input array. A more efficient apptoach is to define the range of eaclrt inorder 
subarray using le~ and right pointers. Specifically: 
• The left subtree contains the values in the range [left, inorder _index - 1]. 
• The right subtree contains the values in the range [-inorder _index + 1, right]. 
(preorder index) 
l preorder = [ S 9 2 3 4 7] 
!leftl[inorder 
-r l 
index J _[ ri!ht J 
inorder ~ [ 2 9\ s 
4.t; 
.. -----~J le,t J [rift} 
inorder 
,' '...,--'-- - ~ 
inorder = [ 2 9 s (4: __ 3 7 ) ] 
This allows us to define subarrays by just moving pointers, as opposed to creating completely new 
subarrays. 
Optimization - hash map 
At each node, it's necessary to set inorder _index to the position of the same value pointed at by 
preorder _index. Performing a linear search for this value would take O(n) time for each node. 
Instead, we can us•e a hash map to store the inorder array values and their indexes, allowing us to 
retrieve any value's index from the inorder array in 0(1) time. 
tmptementation 
preorder_index = 0 
inorder_indexes_map = {} 
def build_binary_tree(preorder: List(int], inorder: List[int]) · > 
TreeNode: 
global inorder_indexes_map 
# Populate the hash map with the inorder values and their indexes. 
for i, val in enumerate(inorder): 
inorder_indexes_map[val] = i 
# Build tne tree and return its root node. 
return build_subtree(0, len(inorder) - 1, preord~r, inorder) 
Build a Binary Tree From Preorder and lnorder Traversals I 219 
de~ build_subtree(left: int, right: int, preorder: List[int], inorder: List[int]) -> TreeNode: 
global preorder_index, inorder_indexes_map 
# Base case: if no el ements are in this range, return None. 
if left > right : 
return None 
val= preorder[preorder_index] 
# Set • in order _index• to the index of the same value pointed at by 
# ' preorder _index' . 
inorder_index = inorder_indexes_map[val) 
node= TreeNode(val) 
# Advance 'preorder_index • s o it points to th e value of the next 
# node to be creat ed . 
preorder_index += 1 
# Build the left and right subtrees and connect them to the current 
# node. 
node.left= build_subtree( 
left~ inorder_index - 1, preorder, inorder 
) 
node . right= build_subtree( 
inorder_index + l, right, preorder, inorder 
) 
return node 
Complexity Analysis 
Time complexity: The time complexity of build_binary _ tree is O(n), as it makes one call to the build_subtree function, which recursively traverses each element in the preorder and inorder 
arrays once, resulting in an O(n) runtime. 
Space complexity: The space complexity is O(n) due to the space taken up by the recursive can 
stack, which can grow as large as the height of the binary tree. The largest possible height of a binary tree is n. The hash map inorder _indexes_map also takes up O(n) space. 
220 I Chapter 11. Trees 
Maximum Sum of a Continuous Path in a Binary 
Tree 
Return the ma,<imum sum of a continuous path in a binary tree. A path is defined by the 
following cha'racteristics: 
• Consists of a seque.nce of nodes that can begin and end at any node in the tree 
• Each consecutive pair of nodes in the sequence is connected by an edge 
• The path must be a single continuous sequence of nodes th~t doesn't split into multiple 
p~ths 
Example: 
J Output: 30 
Constraints: 
• The tree· contains at least one node. 
1lntuition 
sum= 9 + 8 + 7 + 6 
= 30 
Let's fir.st understand what a path is in a binary tree. An important thing to note is that all paths 
have a root node. Consider the following binary tree: 
Every path that exists in this tree has a corresponding root node, as shown i11 the three examples 
below: 
Maximum Sum of a Continuous Path in a Binary Tree I 221 
Inversely, this means that every node in the tree is the root of some path(s). For example, node 7 
in the tree below is the root of four paths. The largest sum rooting from node 7 is 13: 
7 
So, to find the maximum path sum, we calculate the maximum sum rooting from each node ~nd 
return the largest of these sums. 
Calculating the maximum path sum at any node 
Let's try adopting a recursive strategy for this, Consider the root node of our example. The rnax• 
lmum sum of a path rooting from node 5 involves the maximum gain we can attain from Its left 
subtree and its right subtree. 1 
I 
222 I Chapter 11. Trees 
max path sum rooting from node S 
= 5 + (max f~om left)+ (max from right) 
Which sums do we exped node S's left and right subtrees to return? Consider what happens when 
the maximum path sums of these subtrees are returned to node 5: 
maximum path 
of left subtree 
(sum= 2) 
maximum path at node S 
(sum• s + 2 + 30,. 37) 
) 
maximui:n pat h 
\ 
of right subtree 
(sum= 30) 
/ not a path 
As we can see, when we received the maximum path sum from a recursive call made to node 8, we 
received the sum of a path with multiple branches. This results in an invalid path formed at node 
5. 
Below, we can see what we actually want. The sums of the two paths returned here correctly give 
us the maximum path sum rooting from node 5: 
Maximum Sum of a Continuous Path in a Binary Tree I 223 
maximum path at node (sum• 5 + 2 + 21 • 28) 
(sum,. 21) 
The difference between the valid and invalid paths above lies in the type of path returned by the recursive call to node 8. We can see this difference clearly in the diagram below. 
• In the left diagram below, an invalid path is formed at node 5 because at node 8, we retum node S's maximum path sum, which is from a path with two branches. 
• In the right diagram, a valid path is formed at node 5 because we return the largest sum of a path with a single branch. 
at node 8: 
returning node S's (--- maximum path sum: ' ,\ return = 30X 
I / ' ~ , 
returning the correct 
(- - - path sum with only one '\branch 
return= 21 ✓ 
This observation highlights that we can't just return the maximum path sum of a node, So, let's have a closer look at which path sum we should return, instead. 
Identifying the value returned during recursion 
Consider node 8 from the above example. The maximum path sum rooting from node 8 is 30. We know from the discussion above that we can't just return this maximum path sum value: 
224 I Chapter 11. Trees 
5 ,---- max_sum =node.val+ left_sum + right_sum 
.,,,, \ = 8 + 9 + 13 
, ,, • = 30 
node return max_sum X 
We know we need to make sure we return a single, continuous path from node 8. This would 
mean returning a path with node 8 as an end point, which leaves us with two main choices for 
values we could return: 
return node.val+ left sum 
<----, = 17 -
\ 
/ \ 
,~ ~ 
nod 
7 
6 -3 
return node.val+ right_sum 
_(---. , = 21 
\ 
' 
Between the above two paths, we just return whichever of their sums is larger. Therefore, our 
return statement is: 
I return node.val+ max(left_sum, right_sum) 
Now that we're getting single continuous path s1ums from the left and right subtrees, the maximum 
path sum rooting from a node can be calculated using node. val + left_sum + right_sum. This 
is done separately from the return statement. 
The maximum path sum of the entire tree is found by keeping track of the largest path sum formed 
at every node. 
Handling negative path sums 
One final thing to note is that we shouldn't include the values of left_sum or right_sum if either 
is negative, as they wouldn't contribute to a maximum sum. We can do this by setting their values 
too if they're negative, which is the same as excluding the left or right path from the sum. 
Implementation 
max_sum = float (' -inf'} , 
def max_path_sum(root : TreeNode} -> int: 
global max_sum 
max_p.ath_sum_helper( root} 
return max_sum 
def max_path_sum_helper(node: TreeNode} -> int: 
Maximum Sum of a Continuous Path in a Binary Tree I 225 
global max_sum 
# Base case : null nodes have no path sum . 
if not node : 
return 0 
# Collect the maximum gain we can attain from the left and right 
# subtrees, setting them to 0 if they're negative. 
left_sum • max(max_path_sum_helper(node.left), 0) 
right_sum = max(max_path_sum_helper(node.right) , 0) 
# Update the overall maximum path sum if the current path sum is 
II larger. 
max_sum = max(max_sum, node.val+ left_sum + right_sum) 
# Return the maximum sum of a singl e, continuous path with the 
# curr ent node as an endpoint. 
return node . val+ max(left_sum, right_sum) 
Complexity Analysis 
Time complexity: The time complexity of max_path_sum is O(n) . where n denotes the number of 
nodes in the tree. This is because it traverses each node of the tree once . 
Space complexity: The space complexity is O(n) due to the space taken up by the recursive call 
stack , which can grow as large as the height of the binary tree. The largest possible height of a 
bina,ry tree is n. 
226 I Chapter 11. Trees 
m 
Tries 
Introduction to Tries 
Tries, also known as prefix trees, are specialized tree-like data structures that efficiently store 
strings by taking advantage of shared prefixes. 
To understand how a trie works, consider the string "internet". We can store this string as a se­
quence of connected nodes, where each node represents a character in the string: 
Let's say we also want to store the word "interface•. Instead of creating a separate sequence of 
nodes, we take advantage of their common prefix "inter•. Both words can share the nodes for 
"inter", and the remainder of "interface" can branch out froms node 'r': 
This is, in essence, how a trie works : by allowing words to reuse existing nodes based on shared 
prefixes, it efficiently stores strings in a way that minimizes redundancy . 
TrieNode 
There are two attributes each TrieNode should have. 
1. Children: Each TrieNode has a data structure to store references to its child nodes. A hash map 
is typically used for this, with a character as the key and its corresponding child node as the value. 
node.children 
I a I 
@ 
I b I 
@ 
IC. 
© 
char child node 
Sometimes, an array Is used instead of a hash map if the possible characters of words in the trie 
I 221 
-
are limited and known in advance. For exampie, if they only contain lowercase English letters, an 
array of size 26 can be used, instead. 
2. End of word indicator: Each TrieNode needs an attribute to indicate whether it marks the end 
of a word. This can be done in two ways: 
• A boolean attribute (is_word) to confirm if the node is the end of a word. 
• A string variable (word) that stores the word itself at the node. This is usually used if we also 
want to know the specific word that ends at this node. 
Trie structure 
This is an example of a trie that's been populated by inserting the words "intern et•, "interface•, 
"byte•, "bytes•, "dog", and "dig". Every word represented by the trie branches out of a root TrieNode, 
which does not represent any character. 
Below is the time complexity breakdown for trie operations involving a word of length k: 
Operation I Complexity I Description 
Insert I O(k) 
Search O(k) 
Search prefix / O(k) 
Delete I O(k) 
: Insert a word into the trie. 
, Search for a word in the trie. 
Check if any word in the trie starts with a given prefix. 
Delete a word from the trie 
The implementation deta,ils of most of these functions are discussed in detail in the Design a Trie 
228 I Chapter 12. Tries 
problem. 
When to use tries 
The primary use of a trie is to handle efficient prefix searches. If an interview problem asks you 
to find all strings that share a common prefix, a trie is likely the ideal data structure. Tries are 
also useful for word validation, allowing us to quickly verify the existence of words within a set 
of strings. They also help optim ize data storage by reducing redundancy through shared prefixes 
among strings. 
Real-world Example 
Autocomplete: When you start typing a word, some systems use a trie to quickly suggest possible 
completions. Each node in the trie represents a character, and as you type, the system traverses 
the trie based on the input characters. This allows the system to efficiently retrieve all possible 
words or phrases that start with the entered prefix, enabling fast autocomplete suggestions. 
Chapter Outline 
( Tr!es) 
' .................................................................... . ' ' v 
,--------------------------------, 
: 111pl.ellentation : 
: - Design a Trie 
: - Insert and Search Words with Wil.dcall'ds 
I 
, _________________ ____ __ _________ , 
,- - ---- -- ----- --- ---- --, 
I I 
1 Traversal • I I 
, - Find Al.l Words on a Board , 
I I 
,_ --- --- --------- ---- -_, 
Introduction to Tries I 229 
Design a Trie 
Des'ign and implement a trie data structure that supports the following operations: 
• insert(word: str) -> None: Inserts a word into the trle. 
• search(word: str) -> bot>l: Retumstrueifawordexistslnthetrie,andfalselfnot. 
• has_prefix(prefix: str) -> bool: Returns true if the trie contains a word with 
the given prefix, and false if not 
Example: 
• Input: (insert("top"), insert("bye"), has_prefix("to"), search("to"), 
insert("to"), search("to")J 
01:1tput: (True, False, True] 
Explanation: 
irisert("top") 
insert("bye") 
has_prefix("to") 
search("to") 
insert("to") 
search,( "to .. ) 
,Constraints: 
# trie has: "top" 
# trie has: "top" and "bye" 
# prefix "to" exists in the string "top": return True 
# trie does not contain the word "to": return False 
# trie has: "top", "bye", and "to" 
# trie contains the word "to": return True 
• The words and prefixes consist only of lowercase EngUsh letters. 
• The length of each word and prefix is at least one character. 
l1ntuition 
Let's define a TrieNode using the same definition introduced in the introduction . In this imple­
mentation , the is_word attribute will be used to indicate whether a TrieNode marks the end of a 
word. 
Initializing the trie 
To initialize the trie, we define the root TrieNode in the constructor. All words inserted into the 
trie will branch out from this root node. 
Inserting a word into the trie 
The insert function builds the trie word by word. What makes a trie useful is that it reduces re­
dundancy by reusing existing nodes when possible. For example, if we insert Mbyte" when •bye• 
already exists in the trie, these two words should share the nodes that make up the prefix "by" to 
saive.space. This is an important point that will shape our implementation of this function. 
To understand the insertion logic, let's walk through an example. Consider inserting the word "byte• 
into the trie bel_ow. 
230 I Chapter 12. Tries 
We first check if 'b', the first letter of the string, exists as a child of the root node by querying the 
hash map containing its children. In this case, it does,. So, move to node 'b': 
insert("byte"): 
--: 
is~word ,. True 
: 'b' is a child of the current node : 
: -+ l"lode = i'IOd,e. children [ 'b' ] , 
---~------- ------------ ---
e ··1 
is_word = True 
Now consider the second letter, 'y'. Similarly, node 'y' exists as a child of node 'b', so let's move to 
node 'y': 
I I 
, 'y' is a child of the current node , 
: ~node: node . children('y'] 
Now consider the next letter, 't'. Since node 't' doesn't exist as a child of node 'y', we need to create 
it and add it to node 'y's .chitdren hash map. Then, we can move to this newly created node 't': 
Design a Trie I 231 
-- --- - ---------- - ----- --- --- -. : 't' is not a child of the current node 1 
1 
--+ node. child 'ren [ • t' ] • TrieNode () ; t 
' -¼ node • node. children [ 't' ] : 
~------------- ---------------
y ~ .. 
····0 e, ··, t 
I 
is_word • True 
The last letter is 'e', which doesn't exist as a child of node 't'. So, let's create node 'e' and add it to 
node 't's children: 
-- -- --- - --- --- -- -- ----- -- -- - -, ; 'e' 1s not a child of the current node , 
: ~ node.children['e'] = TrieNode() 1 
' --+ node me node. children [ 'e' ] 
' ... ----- ---- _._ ----- - ------ --- --
' ' 
0 
Now that we've reached the end of the word, we should set the is_word attribute of node 'e! to 
true, indicati'ng that it marks the end of a word. 
e --, 
I 
is_word • True 
----------------. 
: node.is word • True , , - ' -- --------- --- ---
~ --j 
is_word • True 
Searching for a word 
Searching for a word involves the same strategy as insertion, where we move node by node down 
the trie. The two main differences are: 
1. If a node correspondf ng to the current character in the word isn't found at any point, we return 
false because this would indicate the word doesn't exist in the trie. 
2. After traversing all characters of the search term, we return true only If the final node's is _word 
attribute is true. 
232 I Chapter 12. Tries 
,- - --- -- . f_ return node.b_word _: 
., 
! 
_lilOrd • T 
e --! 
15_word • True 
Searching for a prefix 
The logic for finding a prefix is nearly identical to the logic discussed above for the search function. 
The only difference is after successfully traversing all characters in our search term , we can just 
return true without checking the fmc1I node's is_word attribute , as a prefix doesn't need to end at 
the end of a word. 
has_prefix("by"): 
Implementation 
This is the implementation of the TrieNode class. 
class TrieNode : 
def _init_(self): 
self.children={} 
self.is_word = False 
This is the implementation of the Trie class. 
class Trie: 
def _init _ (self): 
self.root= TrieNode() 
def insert(self, word: str) -> None: 
' -- -, 
1 return True , 
' ' 
e --, 
is_word • True 
Design a Trie I 233 
• 
node= self.root 
for c in word: 
# For each charQcter in the word, if it'~ not a child of 
# the current node, create a new TrieNode for that 
# character . 
if c not in mode.children: 
node . children[c] • TrieNode() 
node a node.children[c] 
# Mark the last node as the end of a word. 
node . is_word = True 
def search(self, word: str) -> bool : 
node= self.root 
for c in word:. 
# For each character in the word, if it's not a child of 
# the current node , the word doesn't exist in the Trie. 
if c not in node.children : 
return False 
node= node.children[c] 
# Return whether the current node is marked as the end of the 
# word. 
return node.is_word 
def has_preTiX(self, prefix: str) -> bool : 
node= self.root 
for c in prefix: 
if c not in node.children : 
returri False 
node= node.children(c] 
# Once we've traversed the nodes corresponding to each 
# character in the prefix , return True. 
return True 
Complexity Analysis 
Time complexity: 
• The time complexity of insert is O(k), where k is the length of the word being inserted. This Is 
because we traverse through or insert up to k nodes into the trie in each iteration . 
• The time complexity of search and has_prefix is O(k) because we search through at most k 
characters in the trie. 
Space complexity: 
• The space complexity of insert is O(k) because in the worst case, the inserted word doesn't 
share any prefix with words alr:eady in the trie . In this case, k new nodes are created. 
• The space complexity of search and has_prefix is O(J) because no additional space Is used 
to traverse the search term in the trie. 
234 I Chapter 12. Tries 
Insert and Search Words with Wildcards 
Design and implement a data structure that supports the following operations: 
• insert(word: str) -> None: Inserts a word into the data structure. 
• search.(word: str) -> bool: Returns true if a word exists in the data structure and 
false if not. The worcl may contain wildcards ( • . •) t.hat can represent any letter. 
Example: 
Input: [insert("band"), insert("rat''), search("ra. "), 
insert("ran"), search(" . an")] 
search("b •• "), 
Output (True, False, True] 
Explanation: 
insert("band") 
insert("rat") 
search("ra.") 
searcfl("b. • ") 
insert("ran") 
search(".an") 
Constraints: 
# data structure has: "band" 
# data structure has: "band" ~nd "rat" 
# "ra. • matches" rat": return True 
# no three-letter word starting with 'b' in the data structure : 
return False 
# data structure has: "band" , "rat", and "ran'' 
#".an" matches "ran": return True 
• Words will only contain lowercase Engl,ish letters and (' . ') characters. 
Intuition 
The requirements of this data structure closely resemble those of a trie, as it needs to facilitate 
the insertion and search of words. What makes this p-roblem unique is the requirement to support 
wildcards ('. ') in searches. Let's learn how we would need to modify our trie functions to support 
wildcards. 
Inserting a word Into the trie 
The requirements for in,sertion in this problem match the requirements in a traditional trie. So, let's 
use the same implementation of insert as in the Design a Trie problem. 
Searching with wildcards 
What does it mean to encounter a wildcard? Consider the following trie: 
Insert and Search Words with Wildcards, I 235 
I 
If we perform a search for •ra.•. we know we can traverse down nodes 'r' and 'a' until we reach 
the wildcard character. Since the last letter is a wildcard, it could represent any letter. So, as 
long as there exists a node branching out from 'a' that represents the end of a word (i.e., has 
is_word == True) , the word •ra.• exists in the trie. In this case, both nodes 't' and 'n' meet the 
requirements of this wildcard: 
search("ra."): 
t-: n-: 
is_word • 
0
True is_word ·• True 
Now, let's say we perform a search for •.an•. Since the first character is a wildcard, we need to 
cover all branches starting from every node representing the first character in the trie. This means 
starting a search from each child node of the root. We can do this by recursively calling the search 
function on these nodes, passing in the substring "an• because this substring contains the remaining 
characters to be searched for. 
236 I Chapter 12. Tries 
search(".an"): 
n - -, 
I 
I 
! 
is_word ■ True is_word " True 
Notice the nodes forming the string "ban• will not satisfy the search term because node 'n' does 
not mark the end of a word. 
so, at any point in the search, we need to handle two scenarios: 
1. When we encounter a letter, we proceed to the child of the current node that corresponds 
with this letter in the trie. 
2. When we encounter a wildcard, we explore all child nodes, as the'. ' may match any character. 
We can perform a recursive call for each child node to search for the remainder of the word. 
This strategy for handling wildcards allows us to search every possible branch for a word that 
matches the search term. As soon as we find one branch that represents a word matching the 
search term, we return true. 
Implementation 
In this implementation, we use a helper function (search_helper) for searching because we need 
to pass in two extra parameters at each recursive call: 
1. An index that defines the start of the remaining substring that needs to be searched. We 
pass in an index instead because passing in the substring itself would necessitate creating that 
substring, which would take linear time for each recursive call. 
2. The TrieNode we're starting the search from. This ensures we don't restart each recursive call 
from the root node. 
class InsertAndSearchWordsWi thWildcards : 
def _init_(self): 
self . root= TrieNode() 
def insert(self, word: str) -> None: 
node= self . root 
for c in word: 
if c not in node.children: 
node. chil dren[c] = TrieNode() 
node= node.children[c] 
node. is_word = True 
def search(self, word: str) -> bool : 
Insert and Search Words with Wildcards I 237 
# Start searching from the root of the trie. return self.search_helper(0, word, self.root) 
def search_helper(self, word_index: int, word: str, 
node: TrieNode) -> bool: 
for i in range(word_index, len(word)): 
c = word[!] 
# If a wildcard character is encountered, recursively 
# search for the rest of the word from each child node. if C :r:s I I. 
for child in node.children.values(): 
# If a match is found, return true . 
if self . search_helper(i + 1, word, child) : 
return True 
return False 
elif c in node.children: 
node= node . children[c] 
else : 
return False 
# After processing the last character, return true if we"ve 
# reached the end of a word. 
return node.is word 
Complexity Analysis 
Time complexity: 
• The time complexity of insert is O(k), where k denotes the length of the word being inserted. This is because we traverse through or insert up to k nodes into the trie in each iteration. 
• The time complexity of search is: 
• O(k) when word contains no wildcards. because we search through at most k characters in the trie. 
• 0(26k) in the worst case, when word contains only wildcards. For each wildcard, we po· tentially need to explore up to 26 different characters (one for each lowercase English 
letter). With k wildcards, approximately 26k recursive calls are made. 
Space complexity: 
• The space complexity of insert is O(k) because in the worst case, the inserted word doesn't 
share a prefix with words already in the trie. In this case, k new nodes are created. 
• The space complexity of search is: 
• 0(1) when word contains no wildcards. 
• O(k) in the worst case when word contains only wildcards due to the space taken up by 
the recursive can stack, which can grow up to k in size. 
238 I Chapter 12. Tries 
Find All Words on a Board 
Given a 2D board of characters and an array of words , find all the words in the array that 
can be formed by tracing a path through adjacent cells in the board . Adjacent cells are those 
which horizontally or vertically neighbor each other. We can't use the same cell more than 
once for a single word . 
Example: 
L .Y s b y s b y s 
r It .. e I r ., t e 
I 
r ~ e -
a i n a i n a · 1 .... n a I i .. n 
- -
Input : board = [ [ ' b' , 'y' , 's' ] , [ ' r ' , 't' , 'e ' ] , ( ' a', · i' , 'n ' ] ] , 
words= ["byte", "bytes", "rat", " rain .. , "trait " , "train"] 
Output : ( " byte", "bytes", "rain" , "train"] 
Intuition 
There are many layers to this problem, so let's start by considering a simpler version where we're 
only required to search for one word on the board . 
Simplified problem : words array contains one word 
With only one word to find , a stra ightforwa rd approach is to iterate through each cell of the board. 
If any cell contains the first letter of the word, perform a DFS from that cell in all four directions 
(left, right, up, down) to find the rest of the word. This process involves backtracking from a cell 
when we cannot find the next letter of the word in any of its adjacent cells. The process continues 
until the word is found , or we can no longer find any more l'etters on the board . 
word= "stare" 
s t a ,.r 
r a V i ' . ' , no 'e' in adjacent cells , 
I I 
e m z f 
__,. backtrack: 
~ t ... a r 
r a V i 
,·- - - - --' -- -- - ---. , no 'r' in adjacent cells • 
,_ -- -- - - - - - -- --- - - - -· 
e m z f 
Find All Words on a Board I 239 
--. backtrack: 
s t a r 
r al V i 
,- - - - -- - -. 
:_f_o~~d- ~t_l _: 
:~ m z f 
If you're not familiar with backtracking, it might be useful to review the Backtracking chapter before 
continuing with this problem. 
Original problem - words array contains multiple words 
The above approach works well for one word, but repeating this process for every word in the array is quite expensive. Let's devise a way to make our search more efficient Consider the following 
board: 
b y s 
r t e 
a i n 
Let's say the words array contains the words •byte• and •bytes". Once we've found "byte•, we'd 
ideally like to extend the search by just one more cell to also find the word •bytes": 
L y s 
J\ 
r t eJ ~ 
a i n 
However, with our initial algorithm , we'd need to restart the search entirely to find •bytes." This is 
quite inefficient. What we want is a data structure that allows us to efficiently search words with 
shared prefixes, allowing us to find multiple words without restarting the search for each of them. 
This is where the trie data structure comes into play, as it is excellent for managing prefixes. 
let's begin creating the trie by inserting each word from the provided words array: 
240 I Chapter 12. Tries 
word• "rat• 
n ··, . . . 
word • "train" 
In this chapter's introduction. we discussed two options to mark the end of a word in a TrieNode. 
Here, we use the word attribute instead of is_word to determine if a TrieNode represents the end 
of a word, and to know which specific word has ended. This will be important later. 
Let's now use this trie to search for words over the board. We do this by seeing if any paths in the 
trie correspond with any paths on the board: 
y s 
t 
a i n 
word • •bytes• word = •trait• word = •train • 
FindAIIWordsona Board I 241 
a 1 n 
word • •bytes• word • •trait" 
Similarly to how we used backtracking to search through the board when looking for a single word, 
we can also use backtracking here. Let's have a closer look at how this works. 
Backtracking using a trie 
The first step is similar to what was discussed earlier: we go through the board until we find a cell 
whose character matches any of the root node's children in the trie, representing the first letter of a word. 
As soon as we start going through the board, we notice that the top-left of the board, cell (0, 0), 
contains the character 'b', which is a child of the trie's root node. 
b y s 
r t e 
a 1 n 
We can initiate DFS starting from this cell to see if the board contains the words formed by any of 
the paths branching from node 'b'. 
Checking through the adjacent cells of cell 'b', we notice that one contains 'y', which corresponds 
to a child of node 'b'. So, let's make a DFS call to this cell to continue looking for the rest of this trie path on the board. 
242 I Chapter 12. Tries 
b- f-+y s 
I 
r t e 
0 0 
a i n 
➔ 
"bytes• 
We continue this process until no more trie nodes can be found at an adjacent cell on the board. 
When this happens , we backtrack to the previous cell on the board to explore a different path. 
If we ever reach a node that represents the end of the word (i.e., contains a non-null word attribute) , 
we can record that word in our output : 
b -r 
I s b y s b y 5 ~. 
,&, I 
r t e r t- +e r t e 
a i n a i n a i n. 
s ···: 
"bytes• "bytes" -4 add to 'res ', 
As shown, we found two words on the board from the DFS call that started at cell (0, 0). Now, we 
restart this process for any other cells on the board that match the character of one of the root 
node's children. 
One important aspect of this backtracking approach is keeping track of visited cells as we explore 
the board. Without this, we might revisit a cell unintentionally. For example, when exploring both 
children of node 'i', we could end up revisiting cell 't': 
Find All Words on a Board I 243 
b y s 
r t 
b y s 
X 
i /' a 
visit 't' 
r t e 
< 
' t' was pre viously visited 
i n visit 'n' 
~ b y s 
r t e 
la i .. n 
The remedy for this is to either keep track of visited cells using a hash set, or k 
in place by changing the visited cell to a special character (like '#') as we travers 
eep track of them 
e: 
b y s b 
# # e visit 'n' ----------,) # 
,, . 
·trait" 
#-r 1 
"tri in" 
n # 
This shouldn't be a permanent change to the board. So, we should undo this ch 
each recursive call, as demonstrated in the following code snippet 
def dfs(r, c, board, node): 
temp= board[r][c] 
board[r](c] = '#' # Mark as visited . 
for next_r, next_c in adjacent_cells: 
if board[next_r][next_c] in node . children : 
dfs( 
next_r, 
next_c, 
board, 
) 
node . children[board[next_r][next_c]] 
board[r][c] = temp # Mark as unvisited . 
Now, let's walk through this process in detail. 
244 I Chapter 12. Tries 
y s 
# e 
#- ➔ n 
ange at the end of 
-· 
I 
For each cell on the board that matches a character of one of the root node's children, make a 
recursive OFS call to that cell, passing in the corresponding node. At each of these DFS calls: 
1. Check if the current node represents the end of a word. If it does, add that word to the output. 
2. Mark the current cell as visited by setting the cell to '#'. 
3. Recursively explore all adjacent cells that correspond with a child of the current TrieNode. 
4. Backtrack by reverting the cell back to its original character (i.e., marking it as unvisited). 
Handling multipre occurrences of the same word on the board 
We need to be aware of the risk of adding duplicate words to the output. as the board may contain 
the same word in multiple locations. Remember that we use the word attribute on each TrieNode 
to check if it represents the end of a word. After recording a word in our output, we can set that 
node's word attribute to null, ensuring we cannot record the same word again. 
Implementation 
This is the implementation of the TrieNode class. 
class TrieNode: 
def _init_(self): 
self.children={} 
self. word = N'one 
This is the implementation of the solution. 
def find_all_words_on_a_board(board: List[List[str]], 
words: List[str]) -> List[str]: 
root= TrieNode() 
# Insert every word into the trie. 
for word in words: 
node= root 
for char in word: 
if char not in node.children: 
node.children[char] = TrieNode() 
node= node.children[char] 
node.word= word 
res ::: [] 
# Start a DFS call from each cell of the board that contains a 
# child of the root node, which represents the first letter of a 
# word in the trie. 
for r in range(len{board)): 
for c in range{len(board[0])): 
if board[r][c] in root.children: 
dfs{board, r, c, root.children[board[r][c]], res) 
return res 
def dfs{board: List[List[str]], r: int, c: int, 
node: TrieNode, res: List[str]) -> None: 
# If the current node represents the end of a word, add the word to 
# the result. 
Find All Words on a Board I 245 
if node.word: 
res.append(node.word) 
# Ensure the current word is only added once. 
node.word c None 
temp c board[r][c] 
# Mark the current cell as visited. 
board[r][c] • '#' 
# Explore all adjacent cells that correspond with a child of the # current TrieNode. 
dirs .. ((-1, 0), (1, 0), (0, -1.), (0, 1)] 
ford in dirs: 
next_r, next_c = r + d(0], c + d[l] 
if (is_within_bounds{next_r, next_c, board) and board[next_r][next_c] in node.children): 
dfs( 
) 
board, next_r, next_c, 
node.children[board[next_r][next_c]], 
res 
# Backtrack by reverting the cell back to its original character. board[r][c] = temp 
def is_within_bounds(r : int, c: int, board: List[str]) -> bool: return 0 <= r < len(board) and 0 <= c < len{board[0]) 
Complexity Analysis 
Time complexity: The time complexity of find_all_words_on _a_board is O(N · L + m · n • 3L) where N denotes the number of words in the words array, L denotes the length of the longest word, and m · n denotes the size of the board. Here's why: 
• To build the trie, we insert each word from the input array into it, with each word containing a maximum of L characters. This takes O(N • L) time. 
• Then, in the main search process, we perform a DFS for each of them· n cells on the board. Each DFS call takes 0(3L) time because, at each point in the DFS, we make up to 3 recursive calls: one for each of the 3 adjacent cells (this excludes the cell we came from). This is repeated for, at most, the length of the longest word, L. 
Therefore, the overall time complexity is O(N . L) + m. n . 0{3L) = O(N • L + m · n · 3L). 
Space complexity: The space complexity is O(N • L). Here's why: 
• The trie has a space complexity of O(N. L). In the worst case, if all words have unique prefixes, we store every character of every word in the trie. Each word attribute stored at the end of a path in the trie takes O(L) space, and with N words. This contributes an additional O(N • L) space. 
• The maximum depth of the recursive call stack is L. 
Therefore, the overall space complexity is O(N. L) + O(L) = O(N • L). 
246 I Chapter 12. Tries 
m 
Graphs 
Introduction to Graphs 
A graph is a data struct,ure composed of nodes (vertices) connected by edges. Graphs are used to 
model relationships, where the edges define the relationships. 
Below is the implementation of the GraphNode class: 
class GraphNode: 
def _init_(self, val): 
self . val= val 
self . neighbors=[] 
Terminology: 
• Adjacent node/neighbor: two nodes are adjacent if there's an edge connecting them. 
• Degree: the number of edges connected to a node. 
• Path: a sequence of nodes connected by edges. 
Attributes: 
, , , 
''neighbors 
of node e ,,. 
path fr0t11 node 
3 to node 4 
• Directed vs. undirected: in a directed graph, edges have a direction associated with them. 
• Weighted vs. unweighted: in a weighted graph, edges have a weight associated with them, 
such as distance or cost. 
• Cyclic vs. acyclic: A cyclic graph contains at least one cycle, which is a path that starts and 
ends at the same node. 
I 247 
-
cyclic: 
~ 
2 
0 
Representations 
In some problems, you might not be given the graph directly. In these situations, it's usually nec-essary to create your own representation of the graph. The two most common representations to choose from are an adjacency list and an adjacency matrix. 
In an adjacency Hst, the neighbors of each node are stored as a list. Adjacency lists can be im­plemented using a hash map, where the key represents the node, and Its corresponding value represents the list of that node's neighbors. 
In an adjacency matrix, the graph is represented as a 20 matrix where matrix( i] [j] indicates an edge between nodes i and j . 
adjacenc)' list: adjacency matrix: 
8 l 2 3 • 
0 [ 1 2 3 ] e a 1 1 1 0 
1 C e 1 l 1 0 0 0 0 
2 [ 0 3 4 ] 2 1 0 0 1 1 
3 [ 0 2 ] 3 1 0 1 0 0 
4 [ 2 1 4 0 0 1 0 0 
node r.eighbors 
Adjacency lists are the most common choice for most implementations. They are preferred when representing sparse graphs and when we need to iterate over all the neighbors of a node efficiently. 
Adjacency matrices are preferred when representing dense graphs, and frequent checks are needed for the existence of specific edges. 
Traversals 
The primary graph traversal techniques are DFS and BFS, both of which have similar use cases when they're used on trees. 
When traversing a graph, it might also be necessary to keep track of visited nodes using a data structure such as a hash set, to ensure each node is only visited once. 
DFS is typically implemented recursively, as demonstrated in the code snippet below: 
def dfs{node: GraphNode, visited: Set[GraphNode]): 
visited.add(node) 
process(node) 
for neighbor in node.neighbors: 
248 I Chapter 13. Graphs 
if neighbor not in visited: 
dfs(neighbor, visited) 
BFS ls typically implemented iteratively, as demonstrated in the code snippet below: 
def bfs(node: GraphNode): 
visited = set() 
queue= deque([node]) 
while queue: 
node= queue.popleft() 
if node not in visited: 
visited.add(node) 
process(node) 
for neighbor in node.neighbors : 
queue.append{neighbor) 
Both OFS and BFS have a time complexity of O(n + e), where n denotes the number of nodes and e 
denotes the number of edges. This is because during traversal, each node is visited once, and each 
edge is explored once . They both also share a space complexity of O(n). For DFS, this is due to the 
space taken up by the recursive call stack, and for BFS, it's due to the space taken up by the queue . 
Real-world Example 
Social networks : Users of social media sites like Linkedln are typically represented as nodes , and 
connections or friendsh ips between users are represented as edges. The graph structure allows 
platforms to analyze relationships, suggest new connections, and identify gr,oups or communities 
within their networks. 
Chapter Outline 
(Graphs) • ' ' .................................... ________________ ....... --· .... ---·· -----... . 
' ' ' ' . . 
~ . ~ 
,----- --- ----, 
I 
,--------------- ------------, I I 
DFS : BFS I 
, - Graph Deep Copy , - Matrix Infection 
: - Shortest Transformation Sequence - Count Isl.ands 
- Bipartite Graph Validation 
I I , ___________________________ , 
- Longest Increasing Path 
I I 
,_ - - - - - - - - - - - - - - - - - - - - - _1 
. . 
' . ..... -----· -· ........ ········~---· .... ··-····--........... . . ' . . . . 
~ ~ 
,--------- - ----------, 
I I ' . ,--------------, 
I I 
1 Dijkstra's Atgorithlll • 
I 
• . : 
• Topologicat Sort 1 
I I 
I - Shortest Path (BONUS PDF) . 
' ' . 
, - Prequisites • 
I I I I , _____ __ ________________ , 
' 
, ______________ , 
~ 
,- ---- --- ---------- ----- -, 
I I 
I iUnion-Find : 
: - Herging Co11111Unities 
: - Connect the Dots (BONUS PDF) 
I 
,_ -------- ------ ------ --_, 
Introduction to Graphs I 249 
Graph Deep Copy 
Given a reference to a node within an undirected graph, create a deep copy (clone) ~f the 
graph. The copied graph must be completely independent of the original one. This means 
you need to make new nodes for the copied graph instead of reusing any nodes from the 
original graph. 
Example: 
Original Graph: Cloned Graph: 
Constraints: 
• The value of each node is unique. 
All nodes are deep copies: 
no references to the 
original graph. 
• Every node in the graph is reachable from the given node. 
llntu:ition 
Our strategy for this problem is to traverse the original graph and create the deep copy during the 
traversal, effectively cloning each node while we traverse. Any traversal method will suffice for 
this strategy. In this explanation, we'll use DFS. 
Traversing the graph 
Start by defining exactly what we want our DFS function to do. When we call DFS on the input 
node, we expect it to create a deep copy of that node and all its neighbors. Let's break down this 
process. 
The first thing our function will do is create a copy of its input node: 
dfs(@): 
~ 
cloned_node 
,-, 
I 0 I ,_, 
Next, we want to ensure this cloned node is connected to a clone of all its neighbors, mirroring the 
original node's neighbors. To achieve this, we'll call the DFS function on each of the original node's 
neighbors: 
250 I Chapter 13. Graphs 
~ 
~ 
~ 
cloned_node 
,-, G) 
1 0 ► ---dfs( 1 ) ,., 
dfs(@) 
Each of these DFS instances will also do the same thing by creating a clone of their input node and 
returning it when it has been connected to its neighbors: 
cloned_node 
,-, 0 , 0 ► ---dfs( 1 ) 
'·' 
dfs{(D) 4 returns .' i '• ,_, 
I ,-, 4 returns • 2 , ,_, 
In pseudocode, this is what the process lo.oks like: 
dfs(node): 
cloned_node = new GraphNode(node) 
for neighbor in node.neighbors: 
cloned_neighbor = dfs(neighbor) 
cloned_node.neighbors.add(cloned_neighbor) 
return cloned_node 
One more thing we should be mindful of is the possibility of cloning nodes that have already been 
cloned. 
Handling previously-cloned nodes 
Consider node 2 in the following graph and cloned graphs. Its neighbors are nodes 0, 1, and 3. 
Let's say nodes O and 1 have already been clo,ned, but not node 3: 
To link the cloned node 2 to its neighbors, we perform a DFS call to node 0, node 1, and node 3: 
dfs(@) ,· dfsc(D> 
I I 
I 
I 
1 cloned_nodeH ., 2 "►
1
- - - • df s cfi\ > ,_, \.:) 
Since cloned copies of nodes O and 1 already exist, our DFS function should retum these previously 
created nodes, instead of creating new ones: 
GraphDeepCopy I 251 
l 
• 
l- p~reviously create d""nodes -~1 _.. ,--· - .,. - --· -\ -" - ,-, ~returns(C:!:•) ~returns(•,!,') 
dfs(@) ,· dfs((D) • 
I , , 
.:. ,' 0 (cloned nodeH .' 2 ";. - - - •dfs ( 3 ) , , I . 
- 4 returns(.'3'.) .. _, 
- /- ~ \ ne~ nod~) 
We can manage this by using a hash map where each original node is a key, and the corresponding cloned node is the value. This way, whenever we perform a DFS call on a node, we first check if it already has a clone in our hash map. If it does, we just return the existing clone. If it doesn't, we create a new clone and add it to the hash map. 
Implementation 
def graph_deep_copy(node: GraphNode) -> GraphNode= if not node: 
return None 
return dfs(node) 
def dfs(node: GraphNode, clone_map = {}) -> GraphNode: # If this node was already cloned, then return this previously # cloned node. 
if node in clone_map: 
return clone_map[node] 
# Clone the current node. 
cloned_node = GraphNode(node.val) 
# Store the current clone to ensure it doesn't need to be created # again in future DFS calls. 
clone_map[node] = cloned_node 
# Iterate through the neighbors of the current node to connect # their clones to the current cloned node . for neighbor in node.neighbors: 
cloned_neighbor = dfs(neighbor, clone_map) cloned_node.neighbors.append(cloned_neighbor) 
return cloned_node 
Complexity Analysis 
Time complexity: The time complexity of graph_deep_copy is O(n + e) because we traverse through and create a clone of all n nodes of the original graph, and traverse e edges during DFS. 
Space complexity: The space complexity is O(n) due to the space taken up by the recursive call stack. which can grow as large as n. In addition, the clone_map hash map stores a key-value pair for each of the n nodes. 
252 I Chapter 13. Graphs 
Count Islands 
Given a binary matrix representing ts as land and Os as water, return the number of islands. 
An island is formed by connecting adjacent lands 4-directionaHy (up, down, left, and right). 
Example: 
island 
1 1 1 1 0 1 0 
1 
1 1 I 0 i 0 island 
- -4----,---- -
I ' 
0 1 0 1 1 , 1 . ___... - -
0 0 1 0 1 1 
I 
Input: matrix = ((1, 1, 0, 0), (1, 1, 0, 0], [0,. 0, 1, 1), (0, 0, e, 1)1 
Output : 2 
Intuition 
Before determining how to find all the islands in a matrix, let's consider an input that contains only 
one island. 
Matrix with just one island 
Consider the following matrix containing one island: 
0 1 2 3 
0 0 , 0 1 0 
1 l _i_: I 1~ 
2 0 1 1 0 0 
I 
3 0 I 0 I 0 : 0 
When we iterate through the matrix starting from the top le.ft, the first land cell we encounter is 
cell (O, 2). From here, we'd like to find the rest of the island. 
The key observation is that we should be able to access every land cell on the same island by 
moving horizontally or vertically through neighboring land cells. This means that all 1s forming an 
island are connected either directly or indirectly through adjacent 1s. Conceptually, this is similar 
to a graph, where each cell is a node, and each connection to an adjacent cell is an edge: 
0 1 2 3 
0 010 110 
:-:r: :~ 
--.-
3 0 j 0 0i0 
Count Islands I 253 
This demonstrates that we can identify the rest of the island by performing a graph traversal algo­rithm. Most traversal algorithms will suit this purpose. In this explanation, we'll use DFS. 
Depth-first search . , For each cell we visit during the traversal, we need to mark that cell as visited to ensure its not visited again. There are two ways to do this: 
1. Use a separate data structure, such as a hash set, to keep track of the coordinates of visited cells. 
2. Modify the matrix by changing the value of a visited cell from 1 to -1. ensuring it doesn't get revisited. 
We'll proceed with the second option because it doesn 't require the use of extra space. 
Now, let's begin DFS traversal. Mark the first cell , (0, 2), as visited by modifying its value to ·1. Then, continue exploring by calling DFS on any neighboring land cells. Here, the only neighboring land cell is cell (1, 2): 
0 1 2 3 
0 0 a - 1 0 
.,I, 
1 1 1 1 a 
2 0 1 0 0 
3 0 0 e a 
From cell (1, 2). we similarly mark it as visited and explore its neighboring land cells . Again, there's only one neighboring land cell: (1, 1). So, let's make a recursive DFS call to it: 
0 1 2 3 
0 e e - 1 0 
1 1 1~ - 1 0 
2 0 1 0 0 
3 0 0 0 0 
/ From cell (1, 1), mark it as visited and explore both of its neighboring land cells. Let's cohtinue , exploring from cell (1, O) first : 
0 1 2 3 
0 0 0 -1 0 
1 1~ - 1 -1 0 
----- -
2 0 1 0 0 
-----
3 0 0 e f) 
254 I Chapter 13. Graphs 
At (1, O), there's no neighboring land. So, the recursive process naturally goes back to cell (1, 1) to 
continue exploring any other neighboring land cells: 
0 1 2 3 
0 0 t 0 -1 i 0 ___ ! ___ , -
1 -11-1 -1 , 0 ------.--! 
2 0 1 1 0 t 0 
3 000fe 
0 1 2 3 
0 0 I e -1 i 0 
-- •--L.. - _.;.. __ 
I • 
1 -1 -1 -1 1 0 
___,_ ,I, -j-
2 0 1 1 e , e - -· - ·1-
3 0 : 0 , 0 , 0 
We've now finished exploring this island: 
e 1 2 3 
e e e -1 0 
1 -1 -1 -1 0 
2 0 -1 0 0 
3 0 0 0 0 
With this island comp.letely explored, let's increment a variable count to indicate that one new 
island has been found. Now, let's consider the main problem where there could be multiple islands 
in the matrix. 
Matrix with mul,tiple islands 
We can identify all islands using the following steps: 
1. Search through the matrix, starting from cell (0, 0), until we find a land cell. 
2. Upon encountering a land cell, explore its island using DFS, marking each land cell we en­
counter as visited (-1) to avoid visiting them again. 
3. Increment count by 1, indicating the discovery of the island we just explored. 
4. Keep searching the matrix for any unvisited land cells. When we find one, repeat steps 2 to 4. 
Count Islands I 255 
explore the island 
,'"count • 1 
explore the island 
count= 2 
I 
' I 
"" 1 1 0 0 
-
I 
0 ,' 
t 
-1 , -1 I 0 0,. 
-0- ~ ' 1t•'~ 
I I - 1 - 1 , 0 0 
- 1 l - 1
1
0 o 
0 .j 0 1:1:-1 -
1 1 0 0 
0 0 1 1 
0 0 0 1 0 0 0 1 0 , 0 0 -1 
all islands explored 
Implementation 
To traverse the matrix 4-directionally, we can use an array of direction vectors: 
f dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)] 
Each pair in the array represents the changes needed to move one step in a specific direction: 
def count_islands(matrix : List[List[int]]) -> int: 
if not matrix: 
return 0 
count= 0 
for r in range(len(matrix)): 
for c ) n range(len(matrix(0))): 
# If a land cell is found, perform DFS to explore the full 
# island, and include this island in our count. 
if matrix[r][c] == 1: 
return count 
dfs(r, c, matrix) 
count += 1 
def dfs(r: int, c: int, matrix: List[List[int]]) -> None: 
# Mark the current land cell as visited. 
matrix[r][c] = -1 
# Define direction vectors for up, down , left, a_nd right . 
dirs = ((-1, 0), (1, 0), (0, -1), (0, 1)) 
# Recursively call DFS on each neighboring land cell to continue 
# exploring this island. 
ford in dirs: 
next_r, next_c = r + d[0], c + d{l] 
if (is_within_bounds(next_r, next_c, matrix) 
and matrix[next _r][next_c) == 1): 
dfs(next_r, next_c, matrix) 
def is_within_bounds(r : int, c: int, matrix: List[List[int]]) •> bool: 
return 0 <= r < len(matrix) and e <= c < len(matrix[0 }) 
Complexity Analysis 
Time complexity: The time complexity of count_islands is O(m•n), where m denotes the number 
of rows and n denotes the number of columns. This is because each cell of the matrix Is visited 
256 I Chapter 13. Graphs 
at most twice : once when searching for land cells in the count_islands function. and up to one 
more time during DFS. 
Space complexity: The space complexity is O(m · n) mostly due to the recursive call stack during 
DFS, which can grow up tom · n in size. 
Interview Tip 
----- --------- ---- - -- ----- ------ ---------- ----------- ' I 
Tip: Check with an interviewer if modifications to the input are acceptable. -◊: 
During DFS, we marked cells as visited by modifying the input directly . However, in some 
situations , input modification may not be desirable. As such, it's worth confirming this with : 
the interv jewer before making in-place modifications to the input : 
----------- ------------- ------- ------ -------- ------- --------------
~ 
Count Islands I 257 
- ~~--------------------- - -
Matrix Infection 
You are given a matrix where each cell is either: 
0: Empty 
1: Uninfected 
2: Infected 
---------
With each passing second, every infected cell (2) infects its uninfected neighboring cells (1) that are 4-directionally adjacent Determine the number of seconds required for all uninfected cells to become infected. If this is impossible, return -1. 
Example: 
second 0 
1 1 1 0 1 
e e 2 1 0 
0 1 1 0 0 
second 1 
1 
~ 0 2 I 2 
1 
0 
1 2 1 0 e 
second 2 
242 
0 1 2 
2.L 2 ; 
0 
2 
0 
secon_d.,..3_ 
2 2 0 
---+ 00 22 
0 2 2 0 
I Input matrix = [[l, 1, 1, 0], [0, e, 2, 11, [0, 1, 1 .. 0]] I Output: 3 
Intuition 
Let's begin tackling this problem by considering a simple case where the initial matrix contains only one infected cell. 
Matrix with one infected cell 
Consider the following matrix, containing just one 2: 
1 1 1 0 
0 0 2 1 
0 1 1 0 
An observation is that each infected (2) and uninfected (1) cell can be considered as nodes in a graph, where edges exist between cells that are 4-directionally adjacent. Therefore, we can visu­alize these cells as a connected graph: 
1 1 1 0 
0 0 2 1 
0 1 1 0 
This helps us think about this problem as a graph traversal problem. Which traversal algorithm will allow us to simulate the infection process? To find out, let's observe how cells get infected each 
258 I Chapter 13. Graphs 
second. 
After the first second, the adjacent uninfected neighbors of the first infected cell become infected. 
These cells. are a distance of 1 away from the initially infected cell: 
©--©-@dist • 1 
~-~ dist a 1 
y7® 
©-@dist= 1 
1 1 I. · 2 0 
"'· 
' 0 0 2-~2 . 
I 
"" 0 1 2 ·· 0 :1 
One second later, the neighbors of the most recently infected cells get infected. These cells are a 
distance of 2 from the initial infected cell: 
dist= 2 
1 :f'il ··} .. ,J,.~;,r -2 0 ©-® 
0 0 2 2 
. , 
0 :· 21 ,.. 2 0 ..... ~ 
dist= 2 
0 
As we can see, the outward expansion from the initially infected cell is similar to how level-order 
traversal works in a tree, where each level represents nodes that are at a specific distance from the 
initially infected node. 
So, let's perform a level-order traversal to infect cells, starting at the infected cell. Each level that 
gets traversed corresponds to 1-second passing in the infection process. 
second 0 
1 1 1 0 
0 0 2 1 
0 1 1 0 
second 1 
1 1 2 0 
+ I 
0 0 2 -f+ 2 
I 
"' 0 1 2 0 
~second 1 
~ 
¢-Qt 1 
(.;\_____/:;'\Second 1 
~ · 
Matrix Infection I 259 
second 2 second 2 
1 . 2 ◄ - 2 .. 0 ©--0 
0 0 2 2 
,;. . ... second 2 0 ~-~ -2 0 .. 
® 
second 3 second 3 
2 0 ® 
0 0 2 2 
0 · 2 2 0 
Regarding the implementation of this traversal, we know that level-order traversal is a modified version of BFS. So, we use a queue to implement this traversal. If you're unfamiliar with how this works, review the Rightmost Nodes of a Binary Tree problem from the Tree chapter, which imple­ments a level-order traversal on a binary tree. 
Now, let's consider how we would handle a matrix which initially contains multiple infected cells. 
Matrix with multiple infected cells 
Consider the following example and its corresponding graph visualization: 
1 2 1 0 1 
1 0 0 1 1 
1 2 0 0 2 
In this example, multiple cells are initially infected, meaning there are multiple cells at level O of the traversal. 
To handle this, we use a pattern known as multi-source BFS. Instead of adding just one cell to the queue before performing level-order traversal, we add every initially infected cell to the queue. This way, the traversal starts with all initially infected cells as level 0, allowing the infection process to begin simultaneously from multiple starting points: 
0 1 2 3 4 
0 1 2 1 0 1 
1 I 
1 0 0 1 1 queue=[(~, 1) (2, 1) (2, 4)] 
2 1 2 0 0 2 
When we start with multiple cells in the queue, we can see what the level order process looks like: 
260 I Chapter 13. Graphs 
L _ - --- -----
second 
1 2 1 
1 0 0 
1 2 0 
second 
2 2 
1 0 0 
2 2 0 
2 2 0 
0 
0 1 
1 1 
0 2 
1 
0 1 
1 2 
0 2 
2 
2 
second 1 second 1 
~0 
~ second 1 
second 2 
cp----0-0 0 
@se.cond 2 ®i A ,....... second 2 
~ 2 
Unreachable uninfected cells 
It's important to keep in mind that it's not always possible to infect all uninfected cells. We could 
encounter situations where it's impossible to reach an uninfected cell, such as in the following 
example: 
er this will nev 
be infected -
1 
0 
➔ 1 
2 1 
0 0 
0 0 
One way to account for this is to search through the matrix after level-order traversal and check 
if any 1s remain. However, there's a cleaner way to accomplish this. First in the loop w here we 
search for all the level O infected cells, we can also count how many ls there are: 
0 1 
0 1 2 
1 0 0 
2 1 0 
2 
1 
0 
0 
queue= [(0, 1)] 
ones= 3 
Then, as we perform the level-order traversal, we can decrement this count for each uninfected 
Matrix Infection I 261 
cell we infect This way, the value of this count after the traversal will represent the number of cells that remained uninfected. We return -1 if this count is greater than 0 : 
e 1 2 
e 2+ -2- +2 
1 0 0 0 
,-- -- - --- - -, , ones• 1 > 0 , 
:_-. return -1 _: 
2 1 0 0 
Implementation 
def matrix_infection(matrix : List[list[int]]) - > int : dirs = [( -1, 0), (1, 0), (0, -1), (0, 1)) 
queue = deque() 
ones = seconds= 0 
# Count th e total number of uni nfect ed cells and add each infected 
# cell to the queue to represent level B of the l evel-order 
# trav ersal. 
for r in range(len(matrix)): 
for c in range(len(matrix[0])) : 
if matrix[r][c] == 1: 
ones+= 1 
elif matrix[r ) [c) == 2: 
queue.append((r, c)) 
# Use level -order trav ersal to determine how l ong it takes to 
# infect the uninf ected cells . 
while queue and ones> 0: 
# 1 second passes with eac~ level of the matri x that ' s explored. seconds+= 1 
for_ in range(len(queue)): 
r, c = queue.popleft() 
# Inf ect any neighb oring ls and add the m to th e queue to be 
# processed in the next level. 
ford in dirs : 
next_r, next_c = r + d(0], c + d[l] 
if (is_within_bounds(next_r, next_c, matrix) 
and matrix{next _r][next_c] •= 1): 
matrix[next_r][next_c] = 2 
ones-= 1 
queue.append((next_r, next_c)) 
# If there are still uninfected cells left , r etu rn -1. Otherwise, 
# return th e time passed . 
return seconds if ones == 0 else -1 
def is_within_bounds(r : int, c: int, matrix : List[List[int]]) -> bool: return 0 <= r < len(matrix) and 0 <• c < len(matrix(0]} 
262 I Chapter 13. Graphs 
Complexity Analysis 
Time· complexity: The time complexity of matrix_infection is O(m • n), where m denotes the 
number of rows, and n denotes the number of columns. This is because in the worst case, every 
cell in the matrix is explored during level~order traversal. 
Space complexity: The space complexity is O(m · n), primarily due to the queue, which can store 
up to, m • n cells. 
Matrix Infection I 263 
-
Bipartite Graph Validation 
Given an undirected graph, determine if it's bipartite . A graph is bipartite if the nodes can be colored in one of two colors, so that no two adjacent nodes are the same color. 
The input is presented as an adjacency list, where graph [ i] is a list of all nodes adjacent to node i. 
Example: 
Q: blue 
Q: orange 
\ Input graph .. [[1, 4], [0, 2], [l], [4] , [0, 31) 
1 Output : True 
Intuition 
Befor.e diving into a solution, let's first understand what makes a graph bipartite . If the nodes of a graph can be divided into two distinct sets, with the edges only running between nodes from different sets, then the graph is bipartite . We can visually rearrange the nodes of the following graph to demonstrate this: 
set 1: set 2: 
With a graph that isn't bipartite , it's impossible to arrange the nodes this way without an edge existing between two nodes of the same set: 
264 I Chapter 13. Graphs 
set 1: set 2: 
set 1: 
no way to avoid 
an edge between two 
nodes of the same set. 
' • • I 
I 
To determine if a graph is bipartite, we can use graph coloring, where we attempt to color one set 
of nodes with one color, and the other set of nodes with another color, while ensuring no adjacent 
nodes share the same color. Let's explore this idea. 
Graph coloring 
Let's use blue and orange in our coloring process. One potential strategy is: for each node we color 
blue, color all of its neighbors orange, and vice versa. Most traversal algorithms allow us to color 
neighboring nodes in this way. In this explanation, we use DFS. 
Let's try applying this coloring process to the example below and see how it works: 
Q: blue 
G: orange 
Q : uncolored 
Using DFS, we explore the neighbors of node 0, starting with node 1. All of its neighbors need to 
be colored orange, so let's make a DFS call to node 1 to color it orange: 
Bipartite Graph Validation I 265 
Let's continue doing this for the next few nodes in the DFS process: 
Above , we encountered an issue. We needed to color node 4 blue, but one of node 4's neighbors. node 0, is also colored blue . This means the graph cannot be colored using our graph coloring strategy . In other words , the graph is not bipartite . 
We now have a strategy to confirm if a graph is bipartite using the two-coloring technique. But how can we be sure that it always works? We've been coloring adjacent nodes in alternating colors from the beginning of the DFS. This means if we encounter a situation where two adjacent nodes are the same color, it means there 's no way to color the graph differently, since we've been following the rule of using different colors for neighboring nodes all along. 
Handling multiple components 
Keep in mind the input isn't necessarily a graph that's fully connected. It could be a graph with multiple components , such as this: 
As such, we need to ensure we color all components of the graph by calling DFS on every uncolored node: 
dfs(0): 
If we can confirm that all components can be colored using two colors, the graph ls bipartite. How­ever, if any of these components cannot be colored this way, the graph is not bipartite. 
266 I Chapter 13. Graphs 
----------
Implementation 
In this implementation, we color the nodes blue and orange using ttie numbers 1 and -1 to represent 
these colors, respectively. To keep track of each node's color. we use an array called colors, 
initialized with all Os, where 0 represents an unvisited node, As we explore the graph using DFS, 
we update the colors array by setting each node to either 1 (blue) or-1 (orange). 
de-f bipartite_graph_valida ,tion{graph: List[List[int]J) -> bool: 
colors= (0) * len(graph) 
# Determine if each graph component is bipartite. 
for i in range(len(graph)): 
if colors[i) == 0 and not dfs(i, 1, graph, colors): 
return False 
retur-n True 
def dfs(node: int, color: int, graph: List[List[int]], 
colors: List[int]) -> bool: 
colors[node] = color 
for neighbor in graph[node]: 
# If the current neighbo •r has the same color as the current 
# node , the graph is not pipartite. 
if colors[neighbor] == color: 
return False 
# If the current neighbor is not colored, color it with the 
# other color and continue the DFS. 
if (colors[neighbor] == 0 
and not dfs(neighbor, -color, graph, colors)): 
return False 
return True 
Complexity Analysis 
Time compl'exity: The time complexity of bipartite_graph_validation is O(n + e) where n de­
notes the number of nodes and e denotes the number of edges. Thirs is because we explore all 
nodes in the graph and traverse across e edges during DFS. 
Space complexity: The space complexity is O(n) due to the space taken up by the recursive call 
stack, which can grow as large as n. In addition, the colors array also contributes O(n) space. 
Bipartite Graph Validation I 26 7 
Longest Increasing Path 
Find the longest strictly increasing path in a matrix of positive integers. A path is a sequ~nce of cells where each one is 4-directionally adjacent (up, down, left, or right) to the previOUS one. 
Example: 
2 7 9 2 
I Output: 5 
Intuition 
In this problem, we're tasked with finding the longest strictly increasing path. Note, •strictly" means the path cannot include any two cells of equal value. 
From any cell, we can move to a neighboring cell if that neighbor has a larger value than the current cell. We can map this relationship between cells as nodes in a graph, with edges representing moves from one cell to a higher-value neighboring cell: 
0 1 2 
0 1 5 8 
1 3 4 4 
2 7 9 2 
Upon closer inspection, we notice this is a directed acyclic graph (DAG). Let's break down what this means: 
1. The graph is directed because we can go from a smaller cell to a larger one, but not the other way around. 
2. The graph is acyclic because it's not possible to return to a smaller, previous value in the path because the path only extends to larger cells. 
This highlights that finding the longest increasing path in a matrix is effectively the same as finding the longest path in a DAG. 
268 I Chapter 13. Graphs 
-
0 1 
0 (1'' ,5 
I 
1 b . ~4 1 4 
2 7 9 2 
With this in mind, let's figure out how to traverse the matrix. 
Traversing the matrix 
One strategy is to nnd the length of the longest path that starts at each cell and return the maximum 
of these lengths. To do this, we need a way to explore all paths which extend from each cell, and 
return the longest one. Many traversal algorithms allow us to do this. In this explanation, we use 
DFS since it has a slightly simpler implementation for finding the longest path. 
Let's see how this works over an example. Start by performing DFS at the first cell, (0, 0): 
dfs{0,0) : 
0 1 2 
0 '1. 5 8 
1 3 4 4 
2 7 9 2 
To determine the longest path starting from this cell, we need to explore its higher-value neigh­
boring cells. By making a DFS call to each of these larger neighbors, we can find the lengths of the 
paths that start from them: 
dfs(0,1) 
0 1 2 
0 :1} -1➔ 5 8 
I 
+ 
dfs(1,0) 1 3 4 4 
2 7 9 2 
The largest path starting at cell (0, 0) will be equal to whichever of these DFS calls returns a larger 
path, plus 1 to include cell (0, O) itself . 
Note that since this matrix resembles a DAG, we don't need to mark cells as visited, since it's not 
possible to cycle back to previou sly visited cells. 
The pseudocode for finding the length of the longest path starting at a given cell is provided below: 
def dfs(cell): 
Longest Increasing Path I 269 
r 
max_path = 1 
for each neighbor of the current cell: 
if value of neighbor> value of cell: 
max_path = max(max_path, dfs(neighbo~) + 1) return max_path 
To get the final result we just need to call DFS for every cell in the matrix, lengths of the longest paths starting from each cell. The maximum of these I 
ensuring we find the 
engths is equal to the length of the longest increasing path . 
he same cell multiple An important thing to notice is that it's possible for DFS to be called on t times. We can see this below , where we call DFS on cell (2, 1) on three diffe rent occasions: 
dfs{0,2): dfs{l.tl): dfs(2,2) . . 
0 1 2 0 1 2 0 1 2 
0 1 s 8 0 1 s 8 0 1 5 8 .,. 
1 3 4 4 1 3 '4 4 1 3 4 4 .,. 
0 ) -1+ 9 2 2 2 
+ 
7 9 2 2 7 9 
' 
f~ ,2, 
d to calculate it again After we first calculate the longest path starting at a certain cell, we don't nee for that cell. This suggests we should use memoization : by storing the DFS can just return the saved result whenever a DFS call is made to that cell agai 
Implementation 
def longest _increasing_path(matrix: List[List[int]]) -> if not matrix: 
return 0 
res= 0 
m, n = len(matrix), 
memo= [[0] • n for 
# Find t he longest 
# maximum of these 
# path . 
for r in range(m): 
len(matrix[0]) 
_ in range(m)] 
increasing path 
is equal to the 
starting at each 
overall longest i 
for c in range(n) : 
res = max(res, dfs(r, c, matrix, memo)) return res 
def dfs(r: int, c: int, matrix: List[List[int]J, 
memo: List[List[int]]) -> int: 
if memo [ r ][ c ] I = 0 : 
return memo[r][c] 
max_path = l 
dirs = ((-1, 0), (1, 0), (0, -1), (0, 1)] 
result of each eel~ we 
n. 
int: 
cell. The 
ncreasing 
# The longest path starting at the current cell is eq 
# longest path of its larger neighboring cells, plus 
uat 
1. 
to the 
270 I Chapter 13. Graphs 
:~ 
I 
I 
I, 
ford in dirs: 
next_r, next_c m r + d[0), c + d[l] 
if (is_within_bounds(next_r, next_c, matrix) 
and matrix[next_r][next_c] > matrix[r][c]): 
max_path = max(max_path,, 
1 + dfs(next_r, next_c, matrix, memo)) 
memo[r](c] = max_path 
return max_path 
def is_within_bounds(r: int, c: int, matrix: List[List[int]]} -> bool: 
return 0 <= r < len(matrix} and 0 <= c < len(matrix[0]) 
Complexity Analysis 
Time comple)(ity: The time complexity of longe st_in c reasing_path is O(m. n) where m denotes 
the number of rows, and n denotes the number of columns. This is because each cell of the matrix 
is visited at most twice: once in the longest_increasing_path function, and during DFS where 
each cell is visited at most once due to memoization. 
Space complexity: The space complexity ls O(m · n) primarily due to the recursive call stack during 
DFS, and the memoization table, both of which can grow to m • n in size. 
Longest Increasing Path I 271 
r 
Shortest Transformation Sequence 
Given two words. start and end, and a dictionary containing an array of words, return the length of the shortest transformation sequence to transform start to end. A transforma• tion sequence Is a series of words in which: 
• Each word differs from the preceding word by exactly one letter. 
• Each word in the sequence exists in the dictionary . 
lf no such transformation sequence exists, return 0. 
Example: 
r e d ~ r a d ~ r a t . -. h a t ~ h ·· 1 t 
1 
Input start • "red", end • "hit", . dictionary• ("red", I "rod", "rad", "rat", "hit", "bad", "bat"] 
I Output 5 
Constraints: 
• All words are the same length . 
• All words contain only lowercase English letters . 
• The dictionary contains no duplicate words. 
Intuition 
"bed"• "hat"• 
In a transformation sequence, each transformation involves changing one letter of a word to get another word. Consider the following example : 
start = "red". end = "hit" 
dictionary= [ "red" "bed" "hat· "rod" •rad" "rat" "hit" "bad" •bat•] 
We know our transformation sequence should start with the word •red•, but how can we Identify subsequent words in the sequence? The words that could immediately follow •red• are •bed•, •racr, or •rod•. since each differs from •red• by one letter: 
Similarly, we can make a direct connection between each word and its one-letter-off neighbors: 
212 I Chapter 13. Graphs 
This structure resembles a graph, indicating that finding the shortest transformation sequence in­
volves finding the shortest path in this graph from the start node ("red"') to the end node ("hit"): 
Finding the shortest path 
shortest path 
~ shortest transformation 
sequence 
When tasked with a graph problem that involves finding the shortest path between two nodes, 
BFS should come to mind. From the start node, BFS works by exploring all neighbors at a distance 
of 1 from the start node, followed by exploring nodes at a distance of 2, and so on. This means 
that once we find the end node, we've reached it via the shortest possible distance. 
So, let's use level-order traversal, a variant of BFS, to find the shortest path in this graph, where 
each level we traverse represents nodes that are a specific distance from the start node: 
2 
Shortest Transformation Sequence I 273 
As we can see, we managed to find the end node via the shortest path. To return the length of this path, we return dist, plus 1, to include the start node. If you're unfamiliar with how level-order traversal works, review the Matrix Infection problem in this chapter . 
Note that during traversal, we need to ensure we don't revisit previously traversed strings. By storing the visited strings in a hash set. we can quickly check if a string was already visited 
Now, let's figure out how to build the above graph . 
Building the graph 
We can represent the graph as an adjacency list. where each word has a list of all of its neighboring words : 
graph: 
"red": [ "bed", "rad", "rod" ] 
"bed": [ "red", "bad" ] 
"hat": [ "rat", "bat", "hit" ] 
"hit" : [ "hat" ] 
The challenge here is finding each word's neighbors . Consider the word •red•. One way we can identify all words that are one letter different from •red• is to generate all possible words by chang• ing each letter in '"red" to every other letter in the alphabet. For each of these generated words, we check if it exists in the dictionary . If it does, it's a neighbor ot •red•: 
red 
~ _ed r _d re_ 
~ aed 4 rad 4 rea 
4 bed 4 reb 
4 c;d 4rod 4 rec ... 
4 zed 4rzd 4 rez 
274 I Chapter 13. Graphs 
To make checking the dictionary more efficient, we can store the words from the dictionary in a 
hash set, enabling us to verify the existence of a word in constant time. 
Note that before we build the graph, it's important to check if star-tor end exists in the dictionary. 
If either is missing, we can return 0, since each word in the sequence needs to be in the dictionary. 
Space optimization 
The purpose of the above adjacency list Is to facilitate graph traversal. However, we can avoid 
building it altogether by leveraging the fact that each word in the dictionary is only visited once 
during the BFS traversal, indicating we only ever need access to the neighbors of each word once. 
If we had a way to generate each word's neighbors when needed during BFS traversal, we could 
avoid creating the adjacency list, and save some space that would otherwise be taken up by il 
Implementation 
def shor-test_tr-ansfor-mation_sequence(star-t: str-, end: str, 
dictionary : List[str]) - > int: 
dictionary_set = set(dictionary) 
if start not in dictionary_set or end not in dictionary_set: 
return 0 
if start == end : 
return 1 
lower_case_alphabet = 'abcdefghijklmnopqrstuvwxyz' 
queue= deque([start]) 
visited= . set([start]) 
dist = 0 
# Use level-order traversal to find the shortest path from the 
# start word to the end word. 
while queue: 
for_ in range(len(queue)): 
curr_word = queue . popleft() 
# If we found the end word, we ' ve reached it via the 
# shortest path. 
if curr_word == end : 
r,eturn dist + 1 
# Generate all possible words that have a one-letter 
# difference to the current word. 
for i in range(len(curr_word)) : 
for c in lower_case_alphabet : 
next_word = curr_word[:i] + c + curr_word[i+l:] 
# If 'ne xt_word' exists in the dictionary, it's a 
# neighbor of the current word. If unvisited, add it 
# to the queue to be processed in the next level. 
if (next_word in dictionary_set 
and next_word not in visited): 
visited.add{next_word) 
queue . append(next_word) 
dist += 1 
# If there is no way to reach the end node, then no path exists. 
return 0 
Shortest Transformation Sequence I 275 
Complexity Analysis 
Time complexity : The time comp lexity of shorte st_ trans-formation_sequence is O(n·L2). where n denotes the number of words in the dictionary , and L denotes the length of a word. Here's why: 
• Creating a hash set containing all the words in the dictionary takes O(n · L) time, because hashing each of then words takes O(L) time . 
• Level-order traversal processes at most n words from the dictionary. At each of these words, we generate up to 26 . L transformations , and it takes O(L) time to check if a transformation exists in the visited and dictionary set hash sets, and to enqueue it. This means level-- 2 • order traversal takes approximately O(n · 26 · L · L) = O(n · L ) time. 
Therefore, the overall time comple xity is O(n • L) + O(n • L2) = O(n · L2 ) . 
Space complexity: The space complex ity is O(n • L), taken up by the dictionary_set hash set, the visited hash set, and the queue. 
Optimization - Bidirectional Traversal 
An important observation is that we don't necessarily need to begin level-order traversal at the start word: we can also start a search at the end word. In fact. we can combine these by performing them simultaneously to find the shortest path . This is known as bidirectional BFS, or in this case, bidirectional level-order traversal. 
When we perform two searches, one from start and one from end, the idea is that they will meet in the middle if a path between these two words exists. If a path doesn't exist, the searches will never meet, indicating that a transformation sequence does not exist. This optimization allows us to identify the shortest distance more quickly . We can see in the example below that regular level­order traversal ends up traversing through more nodes than in the bidirectional traversal, while also requiring 4 iterations instead of 2. 
Level-order traversal: Bidirectional level-order traversal: 
level 4 
To simulate this process, we alternate between the two level-order traversals and progress through each search one level at a time: 
276 I Chapter 13. Graphs 
• start traversal : progress one level in the traversal that started from the start node. 
• End traversal: progress one level in the traversal that started from the end node. 
we alternate between these two steps until a node visited in one search has already been visited 
in the other search, indicating that the traversals have met. Here's what this alternating process 
looks like: 
star t traversal: 
- -- - - - -- --- -I 
1 level_start +a 1 , 1 _ __ __ __ _____ _ 
start travers al : 
- -- -- - -- - I 
' level start+= 1 1 
'--- -=---- -- -- -
level_start = 2 
level_end = l 
end traversal : 
( - - - - - - - - - - - I 
1 level_end +• 1 1 _ ___ ..,. _____ _ 
end traversal : .- - -- - -- -- - - - -- --- - - - - - - - - - - -, level end +• 1 
•traversals have met I 
: -+ return level_start + level_end + 1 : 
-------------------- --------
level_start = 2 
To check if a node has already been visited by the other traversal, we can query the visited hash 
set used by the other traversal. If a word exists in the visited hash set of the other traversal, we 
know the searches have met. 
Implementation - Bidirectional Traversal 
def shortest_transformation_sequence_optimized( 
start: str, end: str, dictionary: List[str]) -> int: 
dictionary_set = set(dictiona ry) 
if start not in dictionary_set or end not in dictionary_set: 
return 0 
Shortest Transformation Sequence I 277 
if start•• end: 
return 1 
start_queue = deque([start]) 
start_visited s {start} 
end_queue • deque([end]) 
end_visited = {end} 
level start= level_end = 0 
# Perform a level - order traversal from the start word and another # from the end word. 
while start_queue and end_queue: 
# Explore the next level of the traversal that starts from ~e # start word. If it meets the other traversal, the shortest H path between 'start' and •end ' has been found. level _start +• 1 
if explore_level( 
start_queue, start_visited, end_visited, dictionary_set ) : 
return level_start + level_end + 1 
# Explore the next level of the traversal that starts from the # end word. 
level_end += 1 
if explore_level( 
end_queue, end_visited, start_visited, dictionary_set ) : 
return level_start + level_end + 1 
# If the Traversals never met , then no path exists . return 0 
# This function explores the next level in the level-order traversal # and checks if two sea r ches meet. 
def explore_level(queue, visited, other_visited, 
dictionary_set) -> bool : lower_case_alphabet = 'abcdefghijklmnopqrstuvwxyz' 
for_ in range(len(queue)): 
current_word = queue.popleft() 
for i in range(len(current_word}): 
for c in lower_case_alphabet: 
next_word = current _word[ : i] + c + current_word[i + 1:) 
# If •ne xt_word' has been visited during the other 
# traversal, it means both searches have met . if next_word in other_visited: 
return True 
if (next_word in dictionary_set 
and next_word not in visited): 
visited.add(next_word) 
queue.append(next_word) 
# If no word has been visited by the other traversal, the searches # have not met yet . 
return False 
278 I Chapter 13. Graphs 
Complexity Analysis 
Time complexity: The time complexity of shortest_transformation_sequence_optimized is 
O(n . L2), since we're performing two level-order traversals. Note that this is more efficient in 
practice since there are potentially fewer nodes to traverse when using bidirectional traversal. 
Space complexity: The space complexity is O(n · L), taken up by the dictionary_set hash set, 
both visited hash sets, and both queues . 
Shortest Transformation Sequence I 279 
Merging Communities 
There are n people numbered from O to n - 1, with each person initially belonging to a separate community . When two people from different communities connect, their communities merge into a single community . 
Your goal is to write two functions: 
• connect(x: int, y: int) -> None: Connects person x with person y and merges their communities . 
• get_community_size(x : int) -> int: Returns the size of the community which person x belongs to. 
Example: 
connect(0, 1): 
connect(1, 2): 
get_community_size(3): 1 
get_community_size(0): 3 
connect(3, 4): 
get_community_size(4): 2 
0 
0 
Input: n = 5, [connect(e, 1), connect(l, 2), get_community_size(3), get_community_size(0), connect(3, 4), get_community_size(4)] Output: [1, 3, 2) 
Intuition 
In this problem, we start with n individuals, each in their own separate community . As we connect pairs of individuals, their respective communities merge. The challenge is to efficiently manage these connections and quickly determine the size of the community for any given individual. 
This is where the Union-Find data structure, also known as the Disjoint Set Union (DSU) data struc­ture , comes in. Union-Find consists of two operations: 
• Union: takes two elements from different sets and makes them part of the same set 
• Find: determines what set an element belongs to. 
In the context of this problem, the union operation can be used to merge the communities of two people, while the find operation can be used to determine which community a person belongs to. To make this work, we need a way to represent each community. For example, let's say there are 5 people, with persons O and 1 in one community, and persons 2, 3, and 4 in another: 
280 I Chapter 13. Graphs 
® 
0 
00 
© 
One way to distinguish between them is to designate a representative for each community. Let's 
assign person Oas the representative of the left community, and person 2 as the representative of 
the right community. We can represent these communities as a graph, where each community is 
a connected component, and each person in a community points to their representative: 
This can be reflected using a parent array, where parent [i] stores the parent of person i. This 
parent array is discussed later. 
Now that we have a way to represent communities, let's discuss how the union and find functions 
would work in more detail. 
Union 
Consider the previous example of 5 people. Let's say we want to connect persons 1 and 4 (i.e .• 
union(l, 4)): 
We first need to identify their repr'esentatives so we know which communities these two people 
be:long to. We can use the find function for this, which will be discussed later: 
\ •: :iod(l~ ~•p_y: :iod(<) 
Before merging these communities, we need to pick one of the two current representatives as the 
representative of the merged community . For now, let's just pick person 0. 
From here, one strategy is to connect everyone in the second community directly to person 0: 
This would require individually setting the parent of all these people to person 0, which can be 
quite expensive if the community has many people. A more efficient strategy is to just connect the 
representative of this community, person 2, to person O. 
Merging Communities I 281 
In code, this is done by setting the parent of rep_y to be rep_x (parent[rep_y] • rep_x): 
This way, everyone originally in the second community is indirectly connected to person 0, making person O the representative of all nodes. 
Note that if rep_x and rep_y are the same person, then they belong to the same community, in which case we don't need to merge anything . 
Find 
The find function should return the representative of the community a person is in: 
find(0) _ = 0 , ' 
'--\ 
find{2) = 2 , -, 
'--~!, ~ 
~- find(3) = 2 
· 4 
find(l) = 0 find(4) = 2 
At this point, it's important to note the difference between a parent and a representative: 
• A representative is the person who represents the community . This is effectively the "root' node of the community . 
• A parent of a person is the node that person is pointing to. 
For example, in the community below, we see that person O's parent is person 1, whereas person O's representative is person 2: 
parent of 
per soo 0 representative 
~ )~fD 
We can implement the find (x) function by traversing x's parent chain until we reach the repre­sentative. The representative is the person whose parent is themse lves, so we can identify them by checking if the current person is their own parent The code snippet for this is provided below. 
def find(x: int) -> int: 
# If x is equal to its parent 1 we found th e re presentative . if x == parent[x]: 
return x 
# Otherwis e , continu e traver sing through x's parent chain . return find(parent[x]) 
Now we've discussed both the union and the find function , let's discuss what optimizations can be made to them . 
Union by size 
Recall that before merging two communities. we need to pick someone to represent the merged 
282 I Chapter 13. Graphs 
community. Our choice is between rep_x and rep_y . Is one a better choice than the other? Con­
sider the following two communities: 
rep_y 
© 
ch 
Let's see what the difference is when we pick rep _x to be the representative versus picking r-ep _y: 
choose rep_x: rep_x choose rep_y: 
0 
~~ 5 
As we can see, when we choose a representative from one of two communities, the people in the 
other community have a longer distance to their new representative, with the distance increased 
by 1. Therefore, it's better to pick the representative from the larger community, so that only the 
people from the smaller community are impacted by this adjusted distance . 
This optimization requires a way to determine the size of a community . We can do this using a size 
array, where size[i] is the size of the community represented by person i. The code for this can 
be seen below: 
def union(x: int, y: int) -> None: 
rep_x, rep_y = find(x), find(y) 
if rep _x I= rep_y: 
# If 'rep _x' represents a larger community, connect 'rep_y's 
# community to it. 
if size[rep_x] > size[rep_y] : 
parent[rep_y] = rep_x 
size[rep_x] += size[rep_y) 
# If 'rep _y' r epre sent s a larger community, or both communities 
# are of the same size, connect ' rep_x's community to it . 
else: 
parent[rep_x] = rep_y 
size[rep _y] += size[rep_x] 
A similar optimization to union by size is union by rank, which optimizes the union function in a 
very similar way (1]. 
Note that the size array makes the implementation of get_community_size(x) quite straight­
forward: we just return the size of x's representative (i.e., return size[ find(x) ]). 
Path compression 
Merging Communities I 283 
There's another major optimization that can be made . Consider the following community, with person O as the representative . The further down we go in this diagram, the further awa'f the people are from the representative. We can see this for persons 3 and 6, for example: 
rep 
find(parent[l]) ,- - - ->0, <- - '-, find(parent[4)) 
• • . . 
-- -> 1 4 <- -, find(parent[2)),' •, find(parent[S]) 
-- ) find(parent[3)) ,'' 
find(3) 
<- -' -, find(parent[6]) 
I 
find(6) 
What's important to realize is that performing find ( 3) and find ( 6) will not only return the rep­resentative to persons 3 and 6, but it will also cause it to be returned by all the other nodes in their parent chains because this is a recursive function: 
rep 
--->le' <---, ~ ' 
I • • \ I I \ \ . , \ ' 
- --} 1 _,, .... _ 4 <-- .. ,' , return 0 . ', 
I 
I 
<-.. 'return 0 return 
This means every person in their parent chains also knows their representative is person 0. So, if we update the parent of each of these people to person O in the find function, all the nodes in this chain will connect to the representative . This technique is known as path compression. and It allows us to flatten the graph: 
rep 
~~ 
The code for this optimization is provided below: 
def find{x: int) -> int: 
if x == parent[x]: 
return x 
# Path compression : updates the repres entative of x, flattening 
# the strvcture of the community as we go. 
parent[x] = find(parent[x)) 
return parent[x] 
284 I Chapter 13. Graphs 
This path compression optimization allows us to restructure the graph at every find call, effectively 
reducing the distance between people and their representative, and making future find calls more 
efficient. 
Implementation 
Below is the implementation of the Union-Find data structure. 
class UnionFind: 
def _init_(self, size: int): 
self.parent= [i for i in range(size)] 
self.size= [1] * size 
def union(self, x: int~ y: int) -> None: 
rep_x, rep_y = self.find(x), self.find(y) 
if rep_x I= rep_y: 
# If 'rep_x' represents a larger community, connect 
# 'rep_y's community to it. 
if self.size[rep_x] > self.size[rep_y]: 
self.parent[rep_y] = rep_x 
self.size[rep_x] += self.size[rep_y] 
# Otherwise, connect 'rep_x•s community to 'rep_y •. 
else: 
self.parent[rep_x] = rep_y 
self.s .ize[rep_y) += self . size[rep_x] 
def find(self, x: int) -> int: 
if x == self.parent(x]: 
return x 
# Path compression . 
self.parent[x] = self.find(self.parent[x]) 
return self . parent[x] 
def get _size(self, x: int) -> int: 
return self.size[self.find(x)] 
Below is the implementation of the main problem using the above Union-Find data structure: 
class MergingCommunities: 
def _init_(self, n: int): 
self.uf = UnionFind(n) 
def connect(self, x: int, y: int) -> None: 
self.uf.union(x, y) 
def get_community_size(self, x~ int) -> int: 
return self.uf.get_size(x) 
Complexity Analysis 
TJme comp'lexlty: Let's break down the time complexity of the Union-Find functions: 
Merging Communities I 285 
• With the path compre .ssion and union by size optimizations , find has a time complexity of 
amortized 0(1) 1 because the branches of the graph become very short over time, making the 
function effectively constant-time in most cases . 
• Since union just uses the find function twice , it also has a time complexity of amortized o(li 
• Since get_size just uses the find function once, it also has a time complexity of amortized 
0(1) . 
Therefore, the time complexities of connect and get_community_size are both amortizedO(l~ 
The time complexity of the constructor is O(n) because we initialize two arrays of size n when 
creating the UnionFind object. 
Space complexity: The space complexity is O(n) because the Union-Find data structure has two 
arrays of size n: parent and size. The space taken up by the recursive call stack is amortizedO(t) 
since the branches of the graph become very short over time , resulting in fewer recursive calls 
made to the find function. 
References 
[11 Disjoint-set data structure: https:/ /en.wikipedia.org/wiki/Disjoint-set_data_structure 
We can also write the time complexity here as O(a(n)), where a(n) is the inverse Ackermann function, which grows 
extremely slowly but is not perfectly constant. 
286 I Chapter 13. Graphs 
Prerequisites 
Given an integer n representing the number of courses labeled from O to n - 1, and an 
array of prerequisite pairs, determine if it's possible to enroll in all courses. 
Each prerequisite Is represented as a pair [a, b], indicating that course a must be taken 
before course b. 
Example: 
I 
Input n = 3, prerequisites= [[8, 1], [1, 2], (2, 1]] 
Output: False 
Explanation: Course 1 cannot be taken without first completing course 2, and vice versa. 
Constraints: 
• For any prerequisite [a, b], a will not equal b. 
Intuition 
Our goal is to check if enrollment into all courses is possible. Let's start by identifying which situ­
ations make enrollment impossible. 
Consider a simple case where there are just two courses. A scenario where enrollment into all 
courses is impossible occurs when each course is a prerequisite to the other. as graphically repre­
sented below: 
prerequisites= [[0,1] [1,0]] 
~ 
Here are a couple of impossible enrollment scenarios that could occur with prerequisites for three 
courses: 
prerequisites= [[0,1] [1,2] [2,1]] prerequisites= [[2,0] [0,1] [1,2]] 
~ 
What do we notice about these cases and their graphical representations? They both have a circular 
relationship: a cycle. This highlights that it's impossible to enroll in all courses if there exists a 
circular dependency between courses. In other words, there must not be a cycle in the graphical 
representation of the courses for complete enrollment to be possible. 
Another thing to note Is that the first courses which can be completed are those without prereq­
uisites. In the graphical representation, such a course would have no directed arrows pointing at 
Prerequisites I 287 
them. Let's refer to the number of directed edges incoming to a node as the In-degree of tttatnode. 
In the example below, each node's in-degree is displayed at the top right: 
prerequisites~ [[0,1) (0,2) (3,2] (1,4), [2,4], [4,5]] 
0--1 
~~ ~~ 
Courses O and 3 have an in-degree of 0. So, let's complete them first and remove them from the graph. By doing this, we reduce the number of prerequisites for courses 1 and 2. Course l's indegr,ee then decreases by 1, and course 2's indegree decreases by 2: 
----► ~~-~ 
~~ 
Now, courses 1 and 2 have an in-degree of 0, which means we can enroll in them and remove them from the graph. Observe what happens when we continue the process of removing courses with an in-degree of O from the graph : 
~~-~~ ~~ 
e 1 e 
----► ~ 0 ----► ® 
By the end of this process, no courses remain, indicating it's possible to enroll in all courses. 
Now. consider an example with a cyclic dependency: 
prerequisites= [(0,1] [0,2] [3,2] [1,4] [2,4] [4,5] (5,2]] 
2 1 
4 5 
~ 3 
~ 2 
Let's follow the same steps of removing courses with an in-degree of 0: 
e (i)1 e 
~2 1 ~ 2 1 
~ ef-0-9 ·--► ef~ 
1 l 
·--► ,.v©--j) 
~(-
Here, there is no way to progress because there aren't any courses with an in-degree of 0. When this happens, and there are still unvisited courses, a cyclic dependency exists, meaning enrolment is impossible. 
288 I Chapter 13. Graphs 
Now, let's identify a way to simulate the above process algorithmically. 
Topological sort 
The process we described above is essentially topological sorting , where ve1rtices of a graph are 
sorted in such a way that for every directed edge u ➔ v, node u com~s before node v in the ordering 
of the topological sort. 
An algorithm designed to perform topological sort is Kahn's algorithm. Let's see how we can use 
it to solve this problem . 
The first step of Kahn's algorithm is to determine the in-degree of each course. This can be achieved 
by counting the number of times ea.ch course appears as a dependent in the prerequ isite pairs: for 
a pair [a, b], course b depends on course a, so course b's in-degree is incremented by one: 
e 1 
1 
~ 0~-, ~0 
prere quisites= [[0,'~~ 
in_degrees = (0 1 2 
8 l 2 
[1,~J [2;4] (4.S]] 
\/? 
0 2 1] 
3 4 5 
Now, we want to process all the courses with an in-degree of O first We can add these courses to 
a queue to be processed: 
2 1 in_degre ,es = ~f 1 2 t8l 2 1] 
~0 
l 2 ,a, 4 5 
e 2 queue= [0 3] 
3 2 
To begin processing, pop the first course from the queue: course 0. Then, for each course that has 
course O as a prerequisite (i.e., courses pointed to by course O), reduce their in-degree by one: 
in_degrees = [0 .!0 Al 0 2 1] 
0 1 2 3 4 , 
queue = [,0' 3] 
If any of the courses have an in-degree of O after being decremented , add them to the queue. 
Course 1 now has an in-degree of 0, so we add it to the queue: 
Prerequisites 1 289 
in_degrees • fO ,. 
queue• [3 1] 
e 
1 
1 
J 
e 
) 
2 
• 
1) 
s 
We can continue the above process until the queue Is empty. Indicating that there aren't any fflOrl courses w ith an in-degree of 0 . 
• If we\/e processed all n courses. enrollment to all cours<?s Is possible. 
• If we couldn't process all n courses . a cycle was found. indicating enrollment to all counesls impossible. 
Implementation 
def prerequ1s1tes(n: int, prerequisites : list[List[int))) •> bool: graph• defaultdict(llst) 
in_degrees • ( 0) • n 
# Represent tne gropD as on adjacency 11st and rec ord the in• # degree of each course. 
for prerequisite. course in prerequisites: 
graph(prerequisite).append(course) 
1n_degrees[course) +• 1 
queue • deque () 
# Add all courses •1th on in-degree of 8 to the queue. for 1 in range(n): 
if 1n_degrees[ll •• e : 
queue . append(!) 
enrolled_courses • e 
# Perfora topological sort . while queue: 
node • queue . popleft() 
enrolled_courses +• 1 
for neig hbor in graph(node] : 
1n_degrees [ ne1ghbor] -• 1. 
ti If the in-degree of a neigh boring course beco11es 6, add I It to the Queue. 
if ln_degrees[neighbor) •• 0: 
queue.append(neighbor) 
# Retorr, true if 111·e ' we successfully enrolled in all courses. return enrolled _courses s• n 
Complexity Analysis 
Time complexity: The time comple xity of prerequisites is O(n + t), where t denotes the number of edges derived from the prerequisites array. Here's why: 
• Creating the adjacency list and recording the in-degrees takes O(e) time because we iterate through each prerequisite once. 
• Adding all courses with in~degree O to the queue bkes O(n) time because we check the in. degree of each course once. 
290 I Chapter 13. Graphs 
• Performing Kahn's algorithm takes O(n + e) time because each course and prerequisite is pro­
cessed at most once during the traversal. 
Space complexity: The space complexity is O(n + e), since the adjacency list takes up O(n +e) space, 
while the in_degrees array and queue each take up O(n) space. 
P~uisites I 291 
292 I Chapter 13. Graphs 
m 
Backtracking 
Introduction to Backtracking 
Imagine you're stuck at an intersection point in a maze, and you know one of the three routes 
ahead leads to the exit: 
YOU 
..---A-(-___J; L~ C 
lll['~ _ ___, 
8 intersection 1 
However, you're not sure which route to take. To find the exit, you decide to try each option one 
by one, starting with option A. As you walk through passage A, you encounter a new intersection 
containing two more routes, D and E: 
D~ 
! intersection 2 
E 
You try option D, but it leads to a dead end. So, you backtrack to the second intersection polnt: 
I 293 
----- ~C l 
B 
J, ..------' 
B 
~ 
l backtrack ! 
E E 
Next, you try option E, but it also leads to a dead end, so you backtrack to the second junction point After concluding that neither path Dor E works, you backtrack again to the first intersection point 
.---Ir~--' ~ C 
1r---__J 
B 
,--_ __ _, ~ 
C 
1~__, 
8 
t1 
backtrack 
Having determined that path A doesn't lead to the exit. you move on to path B and discover that it leads to the exit: 
:1~( ...-----. ,-------' 
B 
L-'==:F ound a way out ! 
294 I Chapter 14. Backtracking 
This brute force process of testing all possible paths and backtracking upon failure is called 'back· 
tracking: 
State space tree 
In backtracking, the state space tree, also known as the decision tree, is a conceptual tree con· 
structed by considering every possible decision that can be made at each point in a process. 
for example, here's how we would represent the state space tree for the maze scenario: 
intersection 1 
intersection 2 exit dead end 
~ 
dead end dead end 
Here's a simplified explanation of a state space tree: 
• Edges: Each edge represents a possible decision, move, or action. 
• Root node: The root node represents the initial state or position before any decisions are 
made. 
• Intermediate nodes: Nodes representing partially completed states or intermediate positions. 
• Leaf nodes: The leaf nodes represent complete or invalid solutions. 
• Path: A path from the root to any leaf node represents a sequence of decisions that lead to a 
complete or invalid solution. 
Drawing out the state space tree for a problem helps to visualize the entire solution space, and all 
possible decisions. In addition, it's a great way to understand how the algorithm works. By figuring 
out how to traverse this tree, we essentially create the backtracking algorithm. 
Backtracking algorithm 
Traversing the state space tree is typically done using recursive OFS. Let's discuss how it's imple­
mented at a high level. 
Termination condition: Define the condition that specifies when a path shou'ld end. This condition 
should define when we've found a valid and/or invalid solution. 
Iterate through decisions: Iterate through every possible decision at the current node, which con· 
tains the current state of the problem. For each decision: 
1. Make that decision and update the current state accordingly. 
2. Recursively explore all paths that branch from this updated state by calling the DFS function 
on this state. 
3. Backtrack by undoing the decision we made and reverting the state. 
Below is a crude template for backtracking: 
def dfs (state): 
# Termination condition. 
if meets_termination_condition(state): 
Introduction to Backtracking I 295 
process_solution(state) 
return 
# Explore each possible decision that can be made at the current 
# state . 
for decision in possible_decisions(state) : 
make_decision(state, decision) 
dfs(state) 
undo_decision(state, decision) # Backtrack. 
Analyzing time complexity 
Analyzing the time complexity of backtracking algorithms involves understanding the branching 
factor and the depth of the state space tree: 
• Branching factor: The number of children each node has. It typically represents the maximum 
number of decisions that can be made for a given state. 
• Depth: The length of the deepest path in the state space tree. It corresponds to the number 
of decisions or steps required to reach a complete solution. 
The time complexity is often estimated as O(lf), where b denotes the branching factor and d de­
notes the depth. This is because in the worst case, every node at each level of the tree needs to 
be explored during a typical backtracking algorithm. 
When to use backtracking 
Backtracking is useful when we need to explore all possible solutions to a problem. For example, if 
we need to find all possible ways to arrange items, or generate all possible subsets, permutations, 
or combinations, backtracking can help to identify every possible solution. 
Real-world Example 
Al algorithms for games: backtracking is used in Al algorithms for games like chess and Go to 
explore possible moves and strategies. The programs examine each potential move, simulate the 
game's progression, and evaluate the outcome. If a move leads to an unfavorable position, the 
program will backtrack to the previous move and try alternative options, systematically exploring 
the game tree until it finds the optimal strategy. 
296 I Chapter 14. Backtracking 
Chapter Outline 
Backtracking 
-----·---· ---------------........................ . . . . . . . 
~ : ~ 
,------ --- - ------, ,- ... ---- -- -------- , 
I I 
I Permutations I 
! - Find Alt Permutations : 
I I 
, - N Queens , 
I f 
I I 
I 5ubsets I 
I I 
, • Find AU Subsets , 
I I 
,_ ----- --- ------_, , ___________________ , 
,------ - ------------- ---, 
I 
I CCllllbinations 
: • Combinations of Sum (BONUS PDF) 
: • Phone Keypad Combination (BONUS PDF) 
I 
~---------------------------- --' 
Introduction to Backtracking I 297 
t 
J 
f 
Find All Permutations 
Return all possible permutations of a given array of unique integers . They can be returned in any order. 
Example: 
J Input nums • (4., 5, 6] 
/ Output : ( ( 4, s, 6] , ( 4 , 6, s] , ( 5, 4, 6] , ( 5, 6, 4], ( 6, 4, 5] , ! (6, 5, 4]] 
Intuition 
Our task in this problem is quite straightforward: find all permutations of a given array. The~ word here is •au". To achieve this , we need an algorithm that generates each possible permutatioa one at a time. The technique that naturally fits this requirement is backtracking. As with anr backtracking solution . it's useful to first visualize the state space tree. 
State space tree 
Let's figure out how to build just one permutation . Consider the array [ 4, 5, 6]. We can stat by picking one number from this array for the first position of this permutation. For the seaJnd position, let's pick a different number. We can keep adding numbers like this until all thenumbeis from the array are used. To avoid reusing numbers , let's also keep track of the used numbers1J5it a hash set. 
nums = [4 s 6]: 
(], used = {} 
/_ 
[], used = {} /J,usld•O 
[4), used = {4} [4], used= {4} choose 1/ 
[4, 5], used= {4,5} 
(4], used = {4} 
/ 
[4,5], used= {4,5} 
choose 6 l 
[4,5,6], used • {4,S,6} 
one permutation found! 
Now that we've found one permutation . let's backtrack to find others . Start by removing the most recently added number, 6, bringing us back to [ 4, s]: 
298 I Chapter 14. Backtracking 
[], used • {} 
[4], used= {4} 
/ 
[4,S], used• {4,5} 
lT backtrack: remove 6 
[4,5,6] 
Are there any other numbers we can append to (4, SJ? Well. 6 is the only option at this point, 
which we already explored . So, let's backtrack again by removing 5, bringing us back to [ 4] : 
[], used 2 {) 
[4], used= {4} 
~acktrack: re110ve 5 
[4,5] 
li 
[4,S,6] 
Are there any numbers other than 5 we can add to [ 4] at this point? Yes, we can use 6, so let's 
add it and continue searching: 
[4], used= {4} 
~":hoose 6 
[], used = {} 
[4,5] [4,6], used= {4,6} 
11 
[4,5,6] 
Find All Permutations I 299 
· · · s I t' dd ·,t to [4 6] giving us another pemlJ-The only number we can use at this point 1s , so e s a , • tation: 
[], used = {} 
[4], used s: {4} 
,//"' (4,5] [4,6], used• {4,6} 
l T l choose 5 
[4,5,6] [4,6,5], used= {4,6,5} 
found another permutation! 
Following this backtracking process until we've explored all branches allows us to generate all per­mutations: 
[] 
[4] [S] [6] 
I\ I\ I\ [4,5] [4,6] [5,4] [5,6] [6,4] [6,5] 
l l l l l l [4,5,6] [4.,6,S] [S,4,6] [S,6,4] [6,4,5][6,S,4] 
Every time we reach a permutation (i.e., when the permutation we're building reaches a size of n, where n denotes the length of the input array), add it to our output. 
Traversing the state space tree 
Generating all permutations can be achieved by traversing the state space tree. 
Each node in this tree, except leaf nodes, represents a permutation candidate: a partially com­pleted permutation that we're building. The root node represents an empty permutation, and an element is added to each permutation candidate as we progress deeper into the tree. The leaf nodes represent completed permutations. 
Starting from the root node, we can traverse this tree using backtracking: 
1. Pick an unused number and add it to the current permutation candidate. Mark this number as used by adding it to the used hash set. 
2. Make a recursive call with this updated permutation candidate to explore its branches. 3. Backtrack: remove the last number we added to the current candidate array, and the used 
300 I Chapter 14. Backtracking 
hash set. 
Whenever a permutation candidate reaches the length of n, add it to our output. 
Implementation 
def find_all_permutations(nums: List[int]) -> List[List[int]]: 
res = [] 
backtrack(nums, [], set(), res) 
return res 
def backtrack(nums: List[int], candidate: List[int], used: Set[int], 
res: List[List[int]]) -> None: 
# If the current candidate is a complete permutation, add it to the 
# result . 
if len(candidate) == len(nums): 
res.append(candidate[:]) 
return 
for num in nums: 
if num not in used: 
# Add 'num' to the current permutation and mark it as used. 
candidate.append(num) 
used.add(num) 
# Recursively explore all branches using the updated 
# permutation candidate . 
backtrack(nums, candidate, used, res) 
# Backtrack by reversing the changes made. 
candidate. pop() 
used. remove(num) 
Complexity Analysis 
Time complexity: The time complexity of find_all_permutations is O(n • n!). Here's why: 
• Starting from the root, we recursively explore n candidates. 
• For each of these n candidates, we explore n-1 more candidates, then n- 2 more candidates, 
etc, until we have explored all permutations. This results in a total of n·(n- l)·(n-2) · ... · 1 = n! 
permutations. 
• For each of the n! permutations, we make a copy of it and add it to the output, which takes 
O(n) time. 
This results in a total time complexity of O(n!) • O(n) = O(n • n!). 
Space complexity: The space complexity is 0( n) because the maximum depth of the recursion tree 
is n. The algorithm also maintains the candidate and used data structures, both of which also 
contribute O(n) space. Note, the res array does not contribute to space complexity. 
Find All Permutations I 301 
Find All Subsets 
Return all possible subsets of a given set of unique integers. Each subset can be ordered In any way, and the subsets can be returned in any order. 
Example: 
I Input: nums = [ 4 • 5 • 6] 
I Output: [[] • [ 4] • [ 4 • 5]. [ 4. 5 • 6] • [ 4. 6] • [ 5] • [ 5. 6] • [ 6] 1 
Intuition 
The key intuition for solving this problem lies in understanding that each subset is formed by making a specific decision for every number in the input array: to include the number, or exclude It For example, from the array [ 4., s, 6], the subset [ 4. 6] is created by including 4, excluding S, and including 6. 
Let's have a look at what the state space tree looks like when makin.g this decision for every element 
State space tree 
Consider the input array [ 4. s. 6]. Let's start with the root node of the tree, which is an empty subset 
[] 
To figure out how we branch out from here, let's consider our decision of whether to include or exclude an element. Let's make this decision with the first element of the input array, 4: 
[] 
For each of these subsets, we repeat the process, branching out again based on the same choice for the second element: include or exclude it: 
[] 
[4] [] 
~ ~ [4,5] [4] [5] [] 
Finally, for the third element, we continue branching out for each ex is ting subset based on whether we include or exclude this element: 
302 I Chapter 14. Backtracking 
[] 
(4) 
~ 
[4,5) (4) 
[] 
~ 
[5] [] 
incl~l.6 
[4,5,6] [4,5] 
incl~l. 6 incl~l.6 ind~l.6 
[4,6] (4] [S,6] [5] [6] [] 
One important thing missing from this state space tree is a way to tell which element of the input 
array we're making a decision on at each node of the tree. We can use an index, i. for this: 
y 
nums=[4 5 6) 
y 
nums=[4 5 6) incl [ 4 ] e>Ccl lncl [ ] ucl 
~ ~ y 
nums=[4 5 6) [ 4, 5) [4) [5) (] 
y 
lnc[lii/'\.n:'cl inc[h/\,n:'cl inc~i] /\.m:i'cl incfn/\.n.:ixcl mns/ ~s(i] nuu~ ~[i] nuu[/ ~[i] nuas, ~[i] 
nums=[4 5 6) [4,5,6] (4,5] [4,6) (4) [5,6) [SJ (6) [] 
As shown, the final level of the tree (i.e., when i == n, where n denotes the length of the input 
array) contains all the subsets of the input array. We can add each of these subsets to our output 
To get to these subsets, we need to traverse the tree, and backtracking is great for this. 
Implementation 
def find_all_subsets(nums: List[int]) -> List[List[int]]: 
res= [] 
backtrack(0, [], nums, res) 
return res 
def backtrack(i: int, curr_subset: List[int], nums: List(int], 
res : List[List[int]]) -> None: 
# Base case: if all elements have been considered, add the 
# current subset to the output. 
if i == len(nums): 
res.append(curr_subset[:]) 
return 
# Include the current element and recursively explore all paths 
# that branch from this subset . 
Find All Subsets I 303 
curr_subset . append(nums[i]) 
backtrack(!+ 1, curr_subset, nums, res) 
# Exclude the current element and recursively explore all paths 
# that branch from this subset. 
curr_subset.pop() 
backtrack(!+ 1, curr_subset, nums, res) 
Complexity Analysis 
Time complexity: The time complexity of -find_all_subsets is O(n· 2n). This is because the state 
space tree has a depth of n and a branching factor of 2 since there are two decisions we make at each state. For each of the 2n subsets created, we make a copy of them and add the copy to the output, which takes O(n) time. This results in a total time complexity of O(n • 2n). 
Space complexity : The space complexity is O(n) because the maximum depth of the recursionttee is n. The algorithm also maintains the curr subset data structure which also contributes 0(11) - . space . Note, the res array does not contribute to space complexity. 
304 I Chapter 14. Backtracking 
N Queens 
There is a chessboard of size n x n. Your goal is to place n queens on the board such that 
no two queens attack each other. Return the number of distinct configurations where this 
Is possible. 
Example: 
w 
~ 
\ft 
I 
Input: n = 4 
Output: 2 
Intuition 
* * \ft 
w 
1, 
w 
Queens can move vertically, horizontally, and diagonally: 
- vertically 
- horizontally 
- diagonally 
So, it's only possible to place a queen on a square of the board when: 
• No other queen occupies the same row of that square. 
• No other queen occupies the same column of that square. 
• No other queen occupies either diagonal of that square. 
Based on this, let's identify a method for placing the queens. 
Placing the queens - backtracking 
A straightforward strategy is to place one queen on the board at a time, making sure each new 
queen is placed on a safe square where it can't be attacked, If we can no longer safely place a 
queen, it means one or more of the previously placed queens need to be repositioned. In this case, 
we backtrack by changing the position of the previous queen and trying again. 
To make backtracking more efficient, we can place each queen on a new row. This way, we don't 
have to worry about conflicts between queens on the same row, and only need to check for an 
opposing queen on the same column and along the diagonals of the square where the new queen 
Is placed. If a queen cannot be placed anywhere on this new row, we backtrack, reposition the 
previous row's queen, and then try again: 
N Queens I 305 
-------------------- --
try to place - <-+- -+ - ---1-­
a queen on 
this row. 
*-1.::::::::;:=~~~=• 
backtrack) ·--- * try again) 
All squares are attacked. So, backtrack and reposition the previous queen. 
can place 
queen here. 
A partial state space tree for this backtracking process is visualized below for n .. 4: 
a 
m 
ffi m 
w - - ~ -
' 
W ~ I W
1 
, I I 
~Ir~ e 
e e e 
fHB rn e 
WI 
~ ' 
e 
We're still left with some questions. In particular, how can we tell if a square is being attacked, and how exactly do we 'place' or 'remove' a queen? 
Detecting opposing queens 
One challenge in this problem is determining if a square is attacked by another queen. We could do a linear search across the row, column, and diagonals every time we want to place a new queen, 
306 I Chapter 14. Backtracking 
but this is quite inefficient. A key observation is that we don't necessarily need to know the exact 
positions of all the queens. We only need to know if there exists a queen in any given square's row, 
column, or diagonals. We can use hash sets to efficiently check for this. 
Note that we don't need a hash set for rows because we always place each queen on a different 
row. For columns, whenever we place a new queen on a square ( r , c), we can add that square's 
column id ( c) to a column hash set. 
What aibout diagonals? How can we determine which diagonal we're on? Since there are two types 
of diagonals, let's refer to the diagonal that goes from top-left to bottom-right as the 'diagonal', 
and the one that goes from top-right to bottom-left as the 'anti-diagonal'. Consider the following 
diagrams: 
Diagonals : Anti-diagonals: 
C C 
0 1 2 3 0 1 2 3 
0 0 
~ 1 1 
r r 
E 
2 2 
3 3 
r - C r + C 
The key observation here is that, for any square (r, c), its diagonal can be identified using the 
id r - c , and its anti-diagonal is identified using the id r + c. Similarly to how we keep track 
of column ids, we can use a diagonal and an anti-diagonal hash set to keep track of diagonal and 
anti-diagonal ids, respectively. 
Placing and removing a queen 
Now that we have a way to identify opposing queens, we know the action of 'placing' a queen 
means adding its column, diagonal, and anti-diagonal ids to their respective hash sets. Inversely, 
to remove a queen, we just remove those exact ids from the hash sets. 
Implementation 
Note, this implementation uses a global variable as it leads to a more readabl.e solution. However, 
it's important to confirm with your interviewer whether global variables are acceptable. 
res= 0 
def n_queens(n: int) - > int : 
dfs(0, set(), set(), set(), n) 
return res 
def dfs(r : int, diagonals_set: Set[int], anti_diagonals_set: Set[int], 
cols_set : Set[int], n: int)-> None: 
global res 
# Termination condition: If we have reached the end of the rows, 
# we' ve placed all 'n ' queens. 
N Queens I 307 
... ,-------- ---------
if r =• n: 
res+= 1 
return 
for c in range(n) : 
curr_diagonal = r - c 
curr_anti_diagonal • r + c 
# If there are queens on the current column, diagonal or 
# anti-diagonal , s kip this square . 
if (c in cols _ set or curr_diagonal in diagonals_set or 
curr_anti_diagonal in anti_diagonals _ set): 
continue 
# Place the queen by marking the current column, diagonal, and 
# anti-diagonal as oc cupi e d . 
cols_set.add(c) 
diagonals_set.add(curr_diagonal) 
anti_diagonals_set.add(curr_anti_diagonal) 
# Recur s ively move to the ne x t row to continue placing queens . dfs(r + 1, diagonals_set, anti _ diagonals _ set , cols_set, n) 
# Backtra ck by removing the current column , diagonal, and 
# anti-diagonal from the hash sets. 
cols_set . remove(c) 
diagonals_set.remove(curr_dia g onal) 
anti_diagonals _ set.remove(curr_anti _ diagonal) 
Complexity Analysis 
Time complexity: The time complexity of n_queens is O(n!). Here's why: 
• For the first queen, there are n choices for its position . 
• For the second queen, there are n - a choices for its position, where a denotes the numberot 
squares on the second row attacked by the first queen . 
• The third queen has n - b choices, where b denotes the number of squares on the third row 
attacked by the previous two queens, and b < a. 
• This process continues for subsequent queens, resulting in a total of n · (n - a) • (n - b) ..... 1 choices. Even though this doesn't exactly equate ton! (n · (n - 1) · (n - 2) · ... - 1). this trend 
approximately results in a factorial growth of the search space. 
~pace complexity: The space complexity is O(n) because the maximum depth of the recursion tree 
1s n. The hash sets also contribute to this space complexity because they each store up ton values. 
308 I Chapter 14. Backtracking 
m 
Dynamic Programming 
Introduction to Dynamic Programming 
Dynamic programming (DP) may seem daunting at first, but we'll break it down into manageable 
concepts and techniques. First. let's get an idea of what DP aims to do by considering the bigger 
pi'cture. 
Some problems can be broken down into subproblems, where each subproblem is a smaller version 
of the main problem. These subproblems may themselves be broken down into more subproblems 
as well. This isn't a foreign concept to us. Recursion is often used to solve problems like these, 
where we make recursive calls to solve each subproblem. 
However, in the recursive process, it's possible to generate and solve the same subproblem multiple 
times, which can be unnecessarily expensive. 
f(main_problem) 
solved before 
r' 
f(subproblem_a) ~.f ( subprobleii_b)'I 
~ 
:. f{sub~fOblemj, )) f(subproblem_c) 
/'... 
/ ' .•' , ... 
/'... 
/ ' .. ~ '•. 
/'... 
/ ' ··' ' • . 
DP is the antidote to this. It's a technique that stores solutions to each subproblem, so they can 
be reused when they're needed again. In other words, it's an efficient tool that ensures each sub­
problem Is solved at most one time. This can greatly increase the performance of an algorithm. 
The DP process 
DP is often perceived as challenging, but it follows a pretty consistent problem-solving process, 
best demonstrated with an example. First, we'I I briefly explain some key DP terms, and then dive 
into the Climbing Stairs problem to learn how to identify a DP problem and develop a DP solution. 
• Optimal substructure: the optimal solution to a problem can be constructed from the optimal 
solutions to its subproblems. 
, Overlapping s1ubproblems: if the same subproblems are solved repeatedly during the problem-
I 309 
I 
_J 
• 
solving process. 
• Recurrence relation: a formula that expresses the solution to the problem in terms of the solutions to its subproblems . 
• Base cases: the simplest instances of the problem where the solution is already known, with-out needing to be decompo .sed into more subproblems. 
The first two terms are essential attributes that a problem must have to be solvable using DP. The last two terms are essential components in every DP solution . These definitions may seem abstract now, but keep them in mind as they will become clearer in the context of a problem. 
Real-world Example 
Word segmentation: Search engines use DP in a process called "word segmentation: When users enter a search query without spaces , DP is employed to determine if white spaces can be added to form valid words. For example, given a query without spaces Uike "bestrestaurants"), DP checks all possible ways to insert spaces ("best restaurants: "best rest aunts") by solving each seament (subproblem) separately, and storing their solutions to avoid recalculation. 
Chapter Outline 
( Dynamic Programming) 
• . 
:···-········------ --------~----------·········-------·----·-- -· . v ,' ------, 
I 1D-IP 
I 
- CliJDbing Stairs 
- Minimunl Coin Combination 
- Neighborhood Burglary 
• Naximulll SUbarrav Sum 
~---------------------) 
: . 
I 2D•IP 
I 
- Matrix Pathwavs 
- Longest Palindrome in a String 
- Longest Co1m110n Sub$equence 
- 8/1 Knapsack 
I 
- Largest Square in an Array (BONUS POF) 
' --------------------------------
The n~ture of each D~ problem in this chapter is quite unique, but for simplicity, we've groul)ed them into two categories: one-dimensional DP (1 D-DP), and two-dimensional DP (20-DP). 
310 I Chapter 15. Dynamic Programming 
Climbing Stairs 
Determine the number of distinct ways to climb a staircase of n steps by taking either 1 or 
2 steps at a time. 
Example: 
I 
Input: n = 4 
Output: 5 
Intuition - Top-Down 
A brute force solution to this problem is to go through all possible combinations of moving 1 or 2 
steps up the stairs until reaching the top. How would we do this? Think about how to get to stair 
i: 
One thing we know for sure is that to reach step i, we need to reach it from either step i - 1, or 
step i • 2 since we can only climb 1 or 2 steps at a time: 
1-1 
i - 2 I 
I 
. 
This is all the information we need. If we want to know all the diifferent ways we,ca.n get to step i, 
we just need to know: 
1. The number of ways to get to step i - 1 ( climbing_stairs(i - 1) ). 
2. Thenumberofwaystogettostepi - 2 (climbing_stairs(i - 2)). 
This highlights that this problem has an optimal substructure where, in order to solve 
Climbing S~irs I 311 
climbing_stairs(n), we need the answers to two of its subproblems. We can translatethislDa recurrence relation: 
lclimbing_stairs(n) = climbing_stairs(n - 1) + climbing_stairs(n - 2) 
Let's first implement thi.s using recursion. 
To do this, we'll need to identify the base cases , which handle the simplest subproblems. The simplest versions of this problem occur when the number of steps is 1 or 2. If n equals 1, wernq 1 since the only way to reach step 1 is to climb 1 step. If n equals 2, return 2 since there are two ways to reach step 2. 
If we apply this recursive logic to a staircase of 6 steps, this is what the recursion tree would look like: 
'cs()' stands for climbing_stairs() cs(6) 
cs(S) 
~ 
cs(4) cs(3) 
~ A cs(3) cs(2) 
(base case) 
cs(2) cs(l) 
(base case) (base case) 
A 
cs(2) cs(l) 
(base case) ( base case) 
cs(4) 
~ 
cs(3) cs(Q 
A (base case) 
cs(2) cs(l) 
(base case) (base case) 
This solution is considered a top-down solution as it starts from the main problem, and recursivetf breaks it down into smaller subproblems as it progresses down the recursive tree. 
You may have noticed in the recursion tree that we do some repeated work by calling the same subproblem multiple times (e.g., c limbing_stairs ( 4) is called twice). This highlights the exis• tence of overlapping subproblems. This isn't a big issue for short staircases, but for a taller one with more steps, it can result in a lot of repeated calculations of subproblems we've already solved. This is where memoization comes into play. 
Memoization 
Storing the result of each subproblem the first time we solve it, then reusing these stored results when needed, is a technique known as memo ization. For example, after we calculate the subprob­lem of n = 3 (climbing_stairs(3}} for the first time, we don't need to calculate it again;we can just fetch the already-calculated result for n = 3. The same applies to n • 4. This greatly reduces the size of the recursion tree: 
312 I Chapter 15. Dynamic Programming 
•cs()• stands for clifflbing_stairs() cs(6) 
cs(S) cs(4) 
~ (alre~, solved) 
cs(4) cs(3) ,' 
~ ................. (alrea~/solved) ,,,',.",' 
cs(3) cs(2) .. __ ;! __________ ... -
(base case) ; ; 
... ., ....... __ _.,.,-""' 
------
cs(2) cs(l) 
(base case) (base case) 
we use a hash map for memoization to store the results of subproblems for constant-time access. 
For example, after calculating the result for the subproblem n = 3, we store the result in the hash 
map as a value, where the key is 3. 
As we can see, we've successfully implemented a DP solution using top-down memoization. We 
identified the subproblems, used them to create the recurrence relation, specified our base cases, 
and applied memoization to ensure each subproblem is solved only once. 
Implementation - Top-Down 
memo = {} 
def climbing_stairs_top_down(n : int) -> int : 
# Base cases: • With a 1-step staircase, there's only one way to 
# climb it. With a 2-step staircase, there are two ways to climb it. 
if n <= 2: 
return n 
if n in memo: 
return memo[n] 
# The number of ways to climb to then-th step is equal to the sum 
# of the number of ways to climb to step n - 1 and ton - 2. 
memo[n] = ( 
) 
climbing_stairs_top_down(n - 1) + 
climbing_stairs_top_down(n - 2) 
return memo[n] 
Complexity Analysis 
Time complexity: 
, Without memoization, the time complexity of climbing_stairs_top_down is 0(2'1) because 
the depth of the recursion tree is n, and its branching factor is 2 since we make 2 recursive 
calls at each point in the tree. 
, With memoization, we ensure each subproblem is solved only once. Since there are n possible 
subproblems (one for each step from step 1 to step n), the time complexity is O(n). 
Climbing Stairs I 313 
Space complexlty: The space complexity is O(n) due to the recursive call stack, which grows to a 
height of n. The memoization array also contr ibutes to the space occupied by storing n key-value 
pairs. 
Intuition - Bottom-Up 
Generally, any problem that can be solved using top-down memoization can also be solved using 
a bottom-up DP approach, where we translate the memoization array to a DP array. Let's explore 
how this works. 
Translating the memolzation array to a DP array 
Think about what each value in the DP array represents . We want this array to store the answers 
to our subproblems (i.e., dp(i] should store the number of ways we can reach step i). Now, 
remember that our memoization array stores the same thing. In other words, dp[i] and NIIIO[i] 
store the same result. 
In our top-down implementation, the memoization stores results like so: 
l memo(n] = climbing_stairs(n - 1) + climbing_stairs(n - 2) 
However, iftheresultsofclimbing_stairs(n - 1) and climbing_stairs(n - 2) were already 
calculated and memoized, this is what would actually be going on: 
l memo[n] = memo[n - 1] + memo[n - 2] 
Now that we have this tabular relationship for the memoization array, simply change 'memo' to 'dp': 
l dp(n] = dp(n - 1) + dp[n - 2] 
We call this a bottom-up solution because we need to calculate the solutions to smaller subprob­
lems before we can solve the larger ones . In other words , we "build up" to the main solution as 
opposed to the top-down solution, where we start with the main problem , n, and work our w~ down. 
Base cases 
Our base cases stay the same: the answers to dp[l] and dp[2] are 1 and 2, respectively . 
Return statement 
In our top-down solution, we return memo[ n]. Since there's a one-to-one relationship between the 
memoization array and the DP array, we can just return dp [ n] in our bottom -up solution. 
Implementation - Bottom-Up 
def climbing_stairs_bottom_up(n : int) -> int: 
if n <= 2 : 
return n 
dp = [0] * (n + 1) 
# Base cases. 
dp [1L dp[2] = 1, 2 
# Starting from step J, calculate the number of ways to reach each 
# step until t hen-th step . 
for i in range(3, n + 1): 
dp(i] = dp[i - 1) + dp[i - 2] 
return dp(n] 
314 I Chapter 15. Dynamic Programming 
Complexity Analysis 
Time complexity: The time complexity of climbing_stairs_bottom_up is O(n) as we Iterate 
through n elements of the DP array. 
Space complexity: The space complexity is O(n) due to the space taken up by the DP array, which 
contains n + 1 elements . 
Optimization - Bottom Up 
An important thing to notice is that in the DP solution, we only ever need to access the previous 
two values of the DP array (at i - 1 and 1 - 2) to calculate the current value (at i). This means 
we don't need to store the entire DP array. 
Instead, we can use two variables to keep track of the previous two values: 
• one_step_before : to store the value of dp[i - 1]. 
• two_steps_before: to store the value of dp(i - 2]. 
As we iterate through the steps , we update these two variables to always hold the values for 
the previous two steps. This approach retains the time complexity of O(n), while reducing space 
complexity to 0(1). The adjusted implementation is below: 
def climbing_stairs_bottom_up_optimized(n: int) - > int: 
if n <= 2 : 
return n 
# Set 'one_step _before' and 'two _steps_before' as the base cases. 
one_step_before, two_steps_before = 2, 1 
for i in range{3, n + 1): 
# Calculate the number of ways to reach the current step. 
current= one_step_before + two_steps_before 
# Update the values for the next iteration. 
two_steps_before = one_step_before 
one_step_before = current 
return one_step_before 
Interview Tip 
✓ -------------------------------------------------- - ---------------1 \ 
Tip: If you're having trouble coming up with the bottom-up solution, try starting '\/.· 
with the top-down solution. 
Designing a top-down solution first is often easier because we can first identify the recurrence 
, relation, and then apply memoization to optimize it. The bottom-up solution, on the other 
hand, requires considering both steps at the same time. In addition, a bottom-up solution 
starts by solving subproblems first, which can be less intuitive, whereas a top-down solution 
starts with the main problem before working downward. 
I 
I 
l 
Once you have a working top-down solution, you can translate it into a bottom-up solution as 
described in the intuition above. Over time, you'll get better at mapping a recurrence relation 
directly to a bottom-up tabular relation, allowing you to skip the top-down approach. 
~----------------- --------- ---------------------------------------' 
Climbing Stairs I 315 
Minimum Coin Combination 
· ·mum You are g;ven an array of coin values and a target amount of money. Return the m1n1 
number of coins needed to total the t~rget amount. If this isn't possible, return -1. You may 
assume there's an unlimited supply of each coin. 
Example 1: 
I 
Input coins = [1, 2, 3)., t.arget = S 
Output: 2 
Explanation: Use one 2-doHar coin and one 3-dollar coin to, make 5 dollars. 
Example 2: 
!
r Input coins "" ( 2, 4]. target .. s 
Output: -1 
Intuition - Top-Down 
In this problem. there's no restriction on the number of coins we can use, which makes a brute 
force approach that tries every possible coin combination impossible, due to the infinite number 
of possible combinations. This indicates the need for a more efficient method. 
Consider the example below: 
[1 2 3], target= 5 
If we use a 3-dollar coin from the array, then we'll only need 2 dollars more to make 5. This gives 
us a new target: find the fewest number of coins needed to make 2 dollars; 
use 
t 
[1 2 3], target= s ---. [1 2 3], target= 2 
This indicates we've identified subproblems within the main problem , where each subproblem re­
quires finding the fewest number of coins needed to make a smaller target. 
Each coin we use creates a new subproblem. For example, using a 1-dollar coin changes our target 
from 5 to 4 dollars. let's visualize how these smaller targets, representing new subproblems, are 
created after using each coin: 
target= S 
target= 4 target= 3 target= 2 
In extension, each of these subproblems can be solved by breaking them down into further sub· 
probtems: 
316 I Chapter 15: Dynamic Programming 
> 
target• 5 
tarset • 3 tarset • 2 
us~3 us~3 
target • 2 target • 1 tarset • e target • 1 target • e taraet • -1 
X 
A path that ends with a target of O means the coins used in that path add up to 5. If the target 
becomes negative, it means the path is invalid, so we should stop extending the path. 
We've observed how new subproblems are created, but haven't yet addressed how to attain the 
solutions to them. Remember, each subproblem needs to return the minimum number of coins 
needed to reach its target. 
Consider the main problem with a target of 5. To solve this, we first need to find the minimum 
number of coins needed to reach each of its three subproblems. The solution to the main problem 
is the smallest result among these subproblems, plus 1, to account for the coin used to create 
the subproblem. This highlights an optimal substructure in the problem, allowing us to define the 
following recurrence relation: 
l
ain_coin_combination(target) = 
coin1 e coins) 
1 + mi n{min_coin_combination{target - coin1 ) I 
ease case 
Naturally, we need a base case for this formula. The base case occurs when the target equals 0, 
which is the simplest version of this problem, as no coins are needed to meet the target In this 
case, we return 0. 
Memoization 
An important thing to notice is that we might end up solving the same subproblem multiple times. 
For instance, we calculate the subproblem target = 3 two times in the previous example: 
target• 4 
.. ~, 
,_!1r1et !. 3 • target • 2 target • 1 
. . • ,,, 
/1\ 
I I \ 
' . 
'•' , .. , 
,' I \ / t ', 
' : '. , : ' 
target• 5 
........ "target • 3 ./ 
~/h, 
target • 2 targe-t • 1 target • e . 
'•' ,' ' \ I I \ 
target• 2 
.. ~ . 
target • 1 target = e hrget • -1 
This highlights the existence of overlapping subproblems. Memoization improves our solution by 
storing the solutions to subproblems as they are computed, ensuring each subproblem is solved 
only once. This eliminates redundant calculations, and can significantly reduce the size of the 
recursion tree: 
Minimum Coin Combination I 317 
target:• 4 
.. ~. 
target • 3 target • 2 target • 1 
Implementation - Top-Down 
tar-get • 5 
u,se 2 
tar-get • 3 
(alr eady s olved ) 
tar-pt• l 
(already solwd) 
def min_coin_combination_top_down(coins: List[int], target : int) ·> int: res • top_down_dp(coins, target, {}) 
return - 1 if res=• float('inr') else res 
def top_down_dp(coins : List[int], target : int, 
memo: Dict[int, int]) - > int: 
# Base case : if the target is a, th en e coins are needed to reach II it. 
if target== 0: 
return 0 
if target in memo: 
return memo[target] 
# Initiali ze ' mi n_coin s' to a large number . min_coins = float( ' inf ' ) 
for coin in coins : 
# Avoid negative targets . 
if coin<= target: 
# Calculate the minimum number of coins needed if we use 
# the current coin . 
min_coins = min(mi n_coins, 
1 + top_down _dp(coins , target - coin, memo)) memo[target] = min_coins 
return memo[target] 
Complexity Analysis 
Time complexity: 
• Without memoization, the time complexity of min_coin_combination_top_down would be O(nbrgetfm), where n denotes the number of coins, and m denotes the smallest coin value. The recursion tree has a branch factor of n because we make a recursive call for up ton coins. The depth of the tree is target/m because in the worst case, we continually reduce the target value by the smallest coin. 
• With memoization, each subproblem is solved only once. Since there are at most target subproblems, and we iterate through all n coins for each subproblem, the time complexity is O(target • n). 
318 I Chapter 15. Dynamic Programming 
space complexity: The space complexity is O(target) because, while the maximum depth of the 
recursive call stack is only target/m, the memoizatio_n array stores up to target key-value pairs. 
Intuition - Bottom-Up 
Using the same technique discussed in the Climbing Stairs problem. we can convert our top-down 
solution to a botto_m-up one by translating the memoization array to a DP array. 
First, let's look at the value our memoization array stores, as shown in the following code snippet 
of the top-down implementation: 
for coin in coins: 
if coin<= target: 
min_coins = min(min_coins, 
1 + top_down_dp(coins, target - coin, memo)) 
memo[target] = min_coins 
Translating this to a DP array provides the following code: 
for coin in coins: 
if coin<= target: 
dp[target] == min(dp[target], 1 + dp[target - coin]) 
This code snippet only includes the calculation for one target value. In our top-down so'lution, 
this calculation is repeated for every target ,value from the initial target, down to the base case 
(target == 0). 
In the bottom-up solution, we need to reverse this order by starting with the base case and working 
our way up to the initial target value (hence the name "bottom-up"). This is necessary because our 
DP array calculation depends on the DP values of smaller targets. So, we need to calculate the 
answers for smaller targets first. This can be done using a for-loop from 1 to the target (starting 
at 1 since the base case of O is already set): 
fort in range(l, target+ 1): 
for coin in coins: 
if coin <= t: 
dp[t] = min(dp[t], 1 + dp[t - coin]) 
Once this Is done, the answer to the problem will be stored in dp [target]. 
Implementation - Bottom-Up 
def min_coin_combination_bottom_up(coins: List[int], 
target: int) -> int: 
# The DP array will store the minimum number of coins needed for 
# each amount. Set each element to a lar9e number initially. 
dp = [float('inf')] * (target+ 1) 
# Base case: if the target is 0, then O coins are needed. 
dp[0] = 0 
# Update the DP array for all target amounts greater than 0. 
Minimum Coin Combination I 319 
fort in range(1, target+ 1): 
for coin in coins : 
if coi n <• t : 
dp[t] • min(dp[t], 1 + dp[t - coin]) 
return dp[target] if dp[t a rget] I• float('inf ' ) else -1 
Complexity Analysis 
Time complexity: The time complexity of min_coin_combination_bottom_up is O(target · n) be­cause we loop through all n coins for each valu e between 1 and target. 
Space complexity: The space comple xity is O(target) due to the space occupied by the DP array, 
which is of size target + 1 . 
Interview Tip 
,--- ------------------- -- ------ ------- --------- ---- ----------------, I 
I 
Tip: When a proble m asks for the minimum or maximum of something , it might be a 
DP problem . 
If you spot keywords like 'minimum' , 'maximum', 'longest', or 'shortest' , in the problem descrip­
tion, cons ider whether a DP approach might be appropriate , as many DP problems involve 
, optimizing a certain value , such as finding the minimum cost, or longest sequence . 
' ------ -------- ------------ -------- ------------ --- -----------------
320 I Chapter 15. Dynamic Programming 
p 
Matrix Pathway ·s 
You are positioned at ·the top-left corner of a m x n matrix. and can only move downward 
or rightward through the matrix. Determjne the number of unique pathways you can take 
to reach the bottom-right corner of the matrix. 
Example: 
I 
Input: m = 3, 
Output: 6 
Constraints: 
• m, n ~ 1 
Intuition 
n = 3 
At each cell, we can either move right or move down. No matter which direction we choose at any 
point. it will always move us closer to the destination. This means we just need to keep moving 
either right or down until we can no longer do so, at which point we've reached the bottom-right 
corner. 
Let's think about this problem backward. Assume we have already reached the bottom-right corner. 
How did we get here? We know for certain we came from either the cell directly above, or the cell 
directly to the left of the current position. 
I 
~ 
- ~@ 
This is equally true for any cell on the matrix, which means a generalization can be made: the 
number of paths to any cell is equal to the sum of the number of paths to the cell above it and the 
cell to its left. 
Matrix Pathways I 321 
r-1,c 
r,c-1 r,c 
matrix_pathways(r, c) = matrix_pathways(r - 1, c) + matrix_pathways(r., c · 1) 
This demonstrates the exist,ence of subproblems. and that this problem has an optimal substruc­ture, where we need to solve two subproblems in order to solve the main problem. This makes this problem well-suited for DP. So, let's translate the above recurrence relation to a DP formula: 
J dp[r][c] = dp[r - l][c) + dp[r)[c - 11,wheredp(r][c] representsthetotalnumberof I paths that lead to cell ( r, c). 
Before populating the DP table. we need to know our base cases. 
Base cases 
We know dp[0] [0] should be 1 because there's only one path leading to cell (0, 0). 
What else do we know for certain? Since we can only move right or down. once we leave a row or column, we can never return to it because we can't move left or up. This means , for any cell in r;ow O or column 0, there's only one path to those cells: 
0 
0 •-r+ r -~ • I 
I I 
I 
I 
J, 
I 
I 
J, 
I I 
I 
@ J. ® 
Therefore, we can set all cells in row O and column O to 1 as the base cases. 
Problem-solving tip: another way to identify row O and column O as base cases is by examining the DP formula. Since we need the values from row r - 1 and column c - 1 to popufate dp(r][c), all values at r = 0 and c = 0 must be pre-populated before using the formula to avoid index out­of-bound errors. 
Populating the DP table 
Once the base cases are set. we can populate the remaining DP table, starting from cell (1, 1), using our DP formula (dp(r](c] = dp(r - l](c] + dp(r](c - 1]) : 
322 I Chapter 15. Dynamic Programming 
> 
0 1 2 3 0 1 2 3 
0 1 1 1 1 0 1 1 1 1 
1 1 1 1 2 3 4 
2 1 2 1 3 6 10 
3 1 3 1 4 1.0 20 
After we fill in the DP table, we can return dp[m • 1) [n - 1], which contains the number of paths 
to the bottom-right corner . 
Implementation 
def matrix_pathways(m: int, n : int) -> int: 
# Base cases: Set all cells in row 0 and column 0 to 1. We can 
# do this by initializing all cells in the DP table to 1 . 
dp ~ [(1] • n for_ in range(~)] 
# •fill in the r est of the DP table. 
for r in range(l, m): 
for c in range(l, n) : 
# Paths to cvrrent ce1l = paths from above+ pa~h s from 
II left . 
dp[r)[c) = dp[r - l][c] + dp[r][c - l] 
return dp[m - l][n - l] 
Complex·ity Analysis 
Time complexity: The time complexity of matrix_pathways is O(m • n) because each cell in the 
OP table is populated once. 
Space complexity: The space complexity is O(m · n) due to the DP table, which contains m · n 
elements. 
Optimization 
We can optimize our solution by understanding that, for each cell in the DP table, we only need to 
access the cells directly above it and to its left. 
dp[r-l)[c] 
'i, 
dp[rl[c-1)- ➔ dp[r][c] 
• To get the cell above it ( dp[ r - 1] [ c]), we only need access to the previous row. 
Matrix Pathways I 323 
• To get the cell to its Jett ( dp [ r J [ c - 1] ) , we just need to l~ok at the cell to the left of the current cell. which is in the same row we're currently populating. 
Therefore. we only need to maintain two rows : 
• prev_row: the previous row. 
• curr _row: the current row being populated . 
0 1 2 3 
0 1 1 l 1 
1 1 2 3 4 
prev_row: 2 1 3 6 10 
I I I 
curr_row: 3 
.J, ~ 
➔ + 1-I-+ - I-+ -
to calculate row 3, the - only other row we need is row 2. 
This effectively reduces the space complexity to O(n) because we now only need to maintain two arrays of size n. After populating the DP values for the current row, we'll need to make sure to update prev _row with the values from curr _row to prepare for the next iteration since the next row's previous row is the current row. Below is the optimized code: 
def matrix_pathways_optimized(m: int, n : int) - > int: 
# Initialize ' prev_row' as the DP values of row e, which are all ls, prev_row = [1) • n 
# Iterate through the matrix starting from row 1. for r in range(l, m): 
# Set the first cell of 'curr _ row' to 1 . This is done by # setting the entire row to 1 . 
curr_row = [1] ~ n 
for c in range(l, n) : 
# The number of unique pat:hs to the current cell is the su, # of th e paths from the eel l above it ( 'prev_row[ c) ') and # the cell to the left ('curr_row[c - 1)'). curr_row[c] = prev_row[c] + curr_row[c - 1] # Update 'prev_row' with 'curr _row' values for the next # iteration . 
prev_row = curr_row 
# The last element in ' prev_row' stores the result for the # bottom-right cell. 
return prev_row[n - 1] 
324 I Chapter 15. Dynamic Programming 
Neighborhood Burglary 
You plan to rob houses in a street where each house stores a certain amount of money. 
rhe neighborhood has a security system that sets off an alarm when two adjacent houses 
are robbed. Return the maximum amount of cash that can be stolen without triggering the 
alarms. 
Example: 
t @ t a 
I 
Input: houses = [200 , 300, 200, 50] 
Output: 400 
Explanation: Stealing from the houses at indexes O and 2 yields 200 + 200 = AOO dollars. 
Intuition 
Ideally, we would want to rob every house, and ,collect the total sum of all cash contained theraein. 
However, with the alarm system in place, we need to be more strategic about which houses to rob 
and which to skip. 
A simple, greedy approach of always robbing the house with the most money fails because it over­
looks the long-term consequences of its choices, and doesn't always yield the highest total profil 
This is visualized in the example below. 
option 1: rob the house with the most money first 
a t a t 
profit== $350 
skip rob slcip l'ob 
option 2: optimal solution 
profit = $400 
rob skip rob skip 
Let's approach this problem from a different angle. Imagine breaking into houses all along a street, 
and eventually reaching the last house, denoted as i below. How much money has been stolen up 
to this point? 
Neighborhood Burglary I 325 
rp 
□---□ e e e 
profit(i) - ? 
To answer this question . we need to consider the two c hoi ces that can be made at this last house: do we skip it or rob it? 
• If we skip it, we end our burglary with the total amount stolen up to the house at 1 - 1: 
□---□ er tj 
cp 
e profit(i) s total_stolen(i - 1) 
• If we rob it, we couldn't have robbed the previous house at i - 1, so we end the burglary With the money stolen from this final house , plus the total amount stolen up to the house at 1 • 2. which is two houses back: 
(i - 2) (i - 1) cp 
0---0 D e t 
profit(i) = houses(i] + total_stolen(i - 2) 
The optimal choice is whichever of these two options yields the largest amount of money. 
Notice this discussion highlights the existence of subproblems, and an optimal substructure where we need to know the tot.al amount stolen up to the two previous houses, before determining the total amount we can steal up to the current house. 
This means we should try using DP to solve this problem . Let's say dp [ i] represents the maximum amount we're able to steal by the time we reach house i. Based on our previous discussion. wt know that : 
l
dp[i] = max(profit if we skip house i, profit if we rob house i) 
= max(dp[i - 1], houses[i] + dp[i - 2]) 
Once the DP array is populated using the above formula, we can just return dp(n • 1], Which represents the maximum amount that can be stolen once we reach the end of the street Naw let's think about what our base cases should be. ' 
Base cases 
For starters, let's consider what to do if there's just one hous e. This is the simplest possible sub-
326 I Chapter 15. Dynamic Programming 
problem. where the total amount stolen is,just the m,on.ey in that house. So, o~ne of our base cases 
is dp[0] • houses[0]. 
Keepinmindthatt'ouseourDPformula(dp[i] = ma:x{dp[t - 1]., houses[i] + dp[i - 2))), 
we need to access v:alues at indexes .i - 1 and i - 2. l''1is means we must set initial values for 
index 0 and index 1. With these base case,s. we can safely start . using the formul~ from index 2 
onward without causing ai"IY index out-of-bound errors. So, what 1s the mos! money that can be 
stolen at i • 1 (I.e., when ther~ ·are just two adj~cent houses)? We can only steal from one of 
these houses , so dp[l] .. max-(houses[0L houses[1]). 
Implementation 
def ndghborhood_burglary(houses: List[int]) -> int: 
11 Handle the cases when the array is le•ss ,than the size of 2 to 
II avoid out-of - bounds error .s whe.n assigning the base case vat,ue.s. 
if not. houses: 
ret.urn 0 
if len(ho~ses) == 1: 
return houses[0] 
dp = [0] • len(houses) 
# Ba~e case: wnen there's only one house, rob that house. 
dp[0] = houses[0] 
# Base case: when there are two ~ouses, rob the one with the most 
II money. 
dp(l] = max(houses[0], houses[l]) 
# F1ll in the rest of the DP array. 
for i in range(2, len(houses)): 
# 'dp[i)' = max(profit if we skip house 
1
1', profit if w~ r6b 
II house 'i'). 
dp(i] = max(dp[l - 1), houses[i] + dp[i - 2]) 
return dp[len(houses) - 1) 
Complexity Analysis 
Time complexity: The time complexity of ne1ghborhood_burgla~y is O(n). where n denotes the 
number of houses. This is because each index of the DP array is populated at most once. 
Space comple,clty: The spa,ce comple .xity is O(n) since we're maintaining a DP array that ha.s n 
elements. 
Optimization 
From the DP array formul 1a dp [ i] = max ( dp [ 1 - 1], houses [ i] + dp [ i - 2)), an important 
observation Is that we only need to access the previous tyl,o values of the DP array, index i - 1 
and Index i - 2, to calculate the current value at index i. This means we don't need to store the 
entire DP array. 
Instead, we can use two variabl.es to keep track of the previous two values: 
• prev_max_profit: stores the value of dp[i - 1]. 
• prev_prev_max_profit: stores the value of dp[i - 2). 
This optimization reduces the space eompl!exity to 0(1) since we're no longer maintaining any aux-
Neighborhood Burrglary I 327 
iliary data structures. The adjusted implementation can be seen below: 
def neighborhood_burglary_optimized(houses: List[int]) -> int: 
if not houses: 
return 0 
if len(houses) == 1: 
return houses[0] 
# Initialize the variables with the base cases. 
prev_max_profit • max(houses[0), houses[l]) 
prev_prev _max_profit c houses[0] 
for i in range(2, len(houses)): 
curr_max_profit a max(prev_max_profit, 
houses(i] + prev_prev __ max_profit) 
# Update tile values for the nex t iteration. 
prev_prev_max_profit a prev_max_profit 
prev_max_profit • curr_max_profit 
~eturn prev_max_profit 
328 I Chapter 15. Dynamic Programming 
Longest Common Subsequence 
Given two strings, find the length of their longest common subsequence (LCS). A subse­
quence is a sequence of characters that can be derived from a string by deleting zero or 
more elements , without changing the order of the remaining elements. 
Example: 
a 
I 
a 
C 
e 
C 
OR 
I 
Input: sl • "acabac", s2 • "aebab" 
Output: 3 
Intuition 
a ·c C 
I 
a e 
A naive approach to this problem is to generate every possible subsequence for both strings and 
identify the LCS among them. This is extremely inefficient, so we need to think of something better . 
One way to think about this problem is to realize that for any character from either string, we have 
a choice to either include it in the LCS, or exclude it This will help us figure out the next steps in 
finding the length of the LCS. 
Let's start by considering the first character of each string and whether we should include or ex­
clude them. There are two primary cases to discuss: 
• Case 1: the characters are the same. 
• case 2: the characters are different 
case 1: equall characters 
Consider the following two strings, where we're trying to find the length of their LCS, starting from 
index O of each string (LCS(0, 0) ): 
[aa c a b a cl 
'-· __ e __ b_a __ b __ LCS(0, 0) = ? 
The first characters of these two strings are equal. What should we do about them? We should 
include these characters in the LCS as they form the beginning of a common subsequence. Includ­
ing them also means our LCS will have a length of at least 1. But how do we find the length of the 
rest of the LCS? We can do this by computing the LCS of the remainder of both strings. That is, 
the LCS of their substrings starting at index 1 (LCS{l, 1) ): 
~a [.._________'e a .. b ·--a c l ? ~ b LCS(0, 0) = 1 + LCS(l, 1) 
equal 
We've just identified that this case can be solved by 'Solving a subproblem that also computes the 
LCS of two strings, indicating this problem has an optimal substructure. 
Longest Common Subsequence I 329 
Therefore, we can generalize a recurrence relation for this case. Below, index 1 and j represent the start of the substring of sl and s2, respectively. 
I 
if s.1 [ i] •=- s2 [ j] : 
LCS(i, j) = 1 + LCS(i + 1, j + 1) 
Case 2: different characters 
Now, let's say the first characters of the two strings are different : 
[Mk ec a b a c I ~.W~ ___ b __ a __ b __ _, LCS{0, 0} =? 
1 different 
This means the LCS cannot include both of these characters. It could include one of them, but certainly not both. Therefore , we have two choices to find the LCS: 
1. Exclude 'a' from the first string to find the LCS between the two strings after this exclusion: 
~ka ec a b a cl lk~ _____ b __ a __ b __ J LCS{0, 0) = LCS(l, 0) 
2. Exclude 'k
1 
from the second string to find the LCS between the two strings after this exclusion: 
[i_k .._ec--a--b--a--c__,] kL b a b LCS(0, 0) = LCS(0, 1) 
The length of the LCS will be the larger length between these two options. Again, here we see that we're dealing with a problem of optimal substructure . The recurrence relation for this case is: 
if sl[i] I= s2[j]: 
LCS(i, j) = max(LCS(i + 1, j), LCS(i, j + 1)) 
(i.e. max(LCS excluding sl[i], LCS excluding s2[j])) 
Dynamic programming 
Since we're dealing with overlapping subproblems, where the solutions to a subproblem can be used multiple times, we can convert our recurrence relation to a DP formula. Let's say dp(i][j] represents LCS(i, j). Based on our previous discussion, we know that 
if sl[i) == s2[j) : 
dp[i][j] = 1 + dp[i + l][j + 1] 
else: 
dp[i][j] = max(dp[i + l](j], dp[i][j + 1]) 
Now, we need to think about what the base cases should be. 
Base cases 
The simplest version of our problem is when one or both strings are empty. In this case, their LCS has a length of 0. But which values of the DP table should we populate for these base cases? 
330 I Chapter 15. Dynamic Programming 
we know that when 1 .. len ( sl) - 1 , only one character of s1 is being considered: 
(1 • l•n(s1} - 1] 
1 
a C a b a C 
This Implies that when 1 =- len( s1), the substring of sl contains no characters. The equivalent 
is true for s2 when j • len(s2) . Therefore, we can populate the DP table with the base case 
val1ues like so: 
• dp[len(st) ](j] • 0 for all j 
• dp[i](len(s2)] .. aforalli 
Let's draw the DP tabl e with just these base cases to get a better idea of what this looks like: 
s2 
a e b a b " 
e 1 2 3 • s 
ae 
C 1 
a2 
sl 
bl 
CS 
I t 6 
end ' 
. 
. 
. 
. 
, 
. 
0 
I 0 
0 
0 
0 
0 
start 0 
0 0 0 0 0 
As we can see, the last row and last column are set to O for our base cases. 
Populating the DP table 
We populate the DP table starting from the smallest subproblems (excluding the base cases). 
Specifically, we begin by populating dp[len{sl) - l][len(s2) - 1], which considers the LCS 
of only the last character of each string. From there, we iteratively populate the DP table in reverse 
order, moving backward through the table until we reach cell (0, 0) . 
Once the DP table is populated, we return dp [ 8] [ 0], which stores the length of the LCS between 
the entire first string and the entire second string. 
Implementation 
def longest_common_subsequence(s1: str, s2: str) -> int: 
h Base case: Set the last row and la st column to 0 by 
# init i alizi ng t he enti re OP tabl e with 0s. 
dp • ((0) • (len(s2} + 1) for in range(len(sl} + 1)) 
# Popul at e th e DP t able. 
for i in range(len(s1} - 1, -1 , -1): 
for j in range(len(s2} - 1, -1, -1): 
h If the charact ers match , the l ength of t he LCS a t 
Longest Common Subsequence I 331 
# 'dp[i){j)' is 2 • the LCS length of th e remain i ng 
# suqst:rin gs. 
if s1[i] == s2[jJ: 
dp(i][j] = 1 + dp[i + 1](j + 1] 
II If t ·he characters don• t: match, the LCS t engtll at 
# 'dp[i)[ ~ J• can be founu by ei the r: 
# 1. Excluding t:he cur rent charac ter of s1. 
# 2. Excluding the current character of s2 . 
else: 
dp(i][j] z max(dp[i + 1][j], dp[i][j + 1]) 
return dp(0](0] 
Complex ,ity Analysis 
Time complexity: The time complexity of longest_common_subsequence is Q(m · n), where'" 
and ,1 denote the fengths of s:1 and s2, respective ,ly. This is because each cell in the DP table ls 
populated once. 
Space complexity: The space complexity is O(_m . n) since we're maintaining a 20 DP tablet .hat has 
(m + 1) · (n + l) elements. 
Optimization 
We can optimize our solution by noticing that for each cell in the DP table, we only need to aeces-s 
the cell below it. the cell to its right and the bottom -right diagonal cell .. 
dp[i+l][jJ 
• To get the eel.I below it. we only need access to the row below. 
• To get the cell to its right. we just need to look at the cell to the right of the current cell. 
• To get the- bottom-right diagonal cell. we also only need access to the row below . 
Therefore, we only ne-ed to maintain two rows : 
• curr _row: the current row being populated. 
• prev _row: the row below the current row. 
332 I Chapter 15. Dynamic Programm ing 
curr _row: a .e 
prev_irow: c 1 
a2 
s1 
b3 
a4 
C s 
I I~ 
a 
e 
1'~ 
3 
3 
2 
1 
0 
0 
e 
1 
s2 
b a 
2 3 
b • I 
~ 5 
- .,.~- 1'~ - 1'~1_ 1'~1_ 0 
2 2 2 1 0 
2 2 2 1 0 
2 2 l l 0 
1 1 1 0 0 
0 0 0 0 0 
0 0 0 0 0 
,to calculate row 0, 
E:-- the or,ly other row 
we need is r~ 1. 
Th.is effective!y reduces the space complexity to O(n) . . Be.low is the optimized code: 
def longest_common_subsequence_opt,imiz;e ,d (sl: str,-, s2: str) -> in~ : 
# Initialize 'prev _row' as the DP valoes of the last rQw. 
prev_row = (0] " (len(s2} + 1) 
for i in range(l .en(sl) - 1, -1, -1): 
# Set the last cell of 'curr_row• toe to set the base case for 
# this row. This is done by initialiting the entire row to 0. 
curr_row = [0] * (len(sZ) + 1) 
for j in rang~(len(s2) - 1, -1, -1) : 
# tf th~e characters match, the length of the LCS a·t 
# 'curr _row[j]' isl+ the LCS length of ~ he remaining 
# substrings ( 'prev _row[j + 1] '). 
if sl[i] == s2[j]: 
curr_row[j) = 1 + prev_row[j + 1] 
II If the characters do.n 't match, the LCS 1,ength at' 
# 'curr_row[j]' can be found by either : 
# 1 . Excluding the current char.acter of sJ ( ' prev_row[j] ' ). 
II 2. Excluding tne current character of s2 
II ('curr _row[j + 1]') . 
else: 
curr_row[j] = max(prev_row[j], curr_~ow[j ~ 1)) 
11 Update 'prev_row' with 'curr _row' values f or th,e next 
# iteration . 
prev_row = curr _row 
return prev_row[0] 
Longest Common Subsequence I 333 
Longest Pa11indrome in a String 
Return the longest palindrom ic substring within a given string. 
Example, 
Input: s " •abccbaba" 
Output •abccba" 
Intuition 
A naive solution to this problem is to check every possible substring and save the longest J>alin­
drome found. It takes appr,oximately O(n2) time to generate all substrings for a string of lenw, 
11. and for each of these substrings, it takes O(n) time to check if it's a palindrome . This tes(lfts in 
an overall time complexity of O(n3). which is expen sive. So. we should consi der a more efficient 
approach. 
Determining if a substring Is a palindrome 
An important observation is that palindromes contain shorter palindromes within them. We can 
observe this in the string •rotator": for example : 
r otato r 
palindr ome 
This highlights a subproblem : to identify if a string is a palindrome. we can check if its inner sub,, 
string is also a palindrome. 
More specific.ally. a substring from index i to j is a palindrome given two conditions: 
1. Its first and last characters are the same (s[i) == s[j]) . 
2 The substr ing from index i + t to j - 1 ( s ( i + 1 : j - 1]) is also a palindrome. 
s[i] = 
t 
~ 
,' ,, , 
I 
r· o t a 
s(i + 1 : j - 1] is a palindrome 
The only situation where this isn't true is when the substring is of length O. 1, or 2, in which case 
there is no inner substring. We'll discuss. these cases later. 
This problem has an optimal substructure since we solve a subproblem to obtain the soltJtion to 
the main problem. This indicates that DP is well-suited for solving this problem. Let's say that 
dp[ i] [j] tells us if the substring s ( i : j] is a palindrome. Based on our earlier observations, We 
can say that: 
ldp[i][j] = True if s[i] == s[j] and dp{i + l][j - 1] 
Naturally, we need to specify the base cases for this formula. 
Base cases 
334 I Chapter 15. Dynamic Programming 
We mentioned 1earlier that substrings of length 1 and 2 have no inner sl!lbst'rings. In other words, 
there are no further subproblems to salve when, determining if they are pallrndromes. As such, 
these substrings define our base cases,: · 
• Ba~e case: All substrings of length 1 are palindromes. So. set dp [i 1( i J to true rfor all values 
of i . 
a b c c b a b a ~ marl< all lengt-h 1 substring .s 
_ - - - - - - - as palihtlromes 
• Base case: Substrings of length 2 are palindromes if both its,charact~rsare the same. So, set 
dp[l][i + 1) to true if s[i) ==- s[i + 1). 
mark all length 2 substrings 
aj .,___.,lLl b LJLJ ~ where both characters are 
t.he same a.s paiind..-ome.s 
With the base c;,ises set up, let's discuss how t~ p~pul;,ite,the rest of the OP table. 
Populating the OP table , _ 
Determining if longer: substrings are palindromes d~pends on the DP values of shorter substrings. 
Therefore, weshould populate the DP table for the shortest substrings first. starting with checking 
all substrings of length 3 and working our way up to length n, where n den6tes the length of the 
input strfing. 
Keeping track of the longest palindromic substring 
As we populate the DP table, we also need to ~eeP. tracl< of the longest palinclromic substring en­
countered .. We use two variables for this: start_index and ma_x_len . 
• start _index: stores the starting index of the longest palindromic s·ubstri ng found so far. 
• max_len: stores the length of the longest palindromic substring.found so far. 
When we ·find a new, longer palindromic s;ubstring, we update these two variables. By the end, 
star,t_i mdex and max_len will ijndicate the position and length of.the 1·ongest palindrome: 
Finally, return the substrlnig using s[start_index : start_index + max_len]. 
This solution is a classic example of "interval DP," which is used to solve optimization problems 
involving subproblems over intervals of data. In ·this case, the ~inte,rvals" are effectively the-sub­
strings between indexes i and j . 
Implementation 
def longest_palindrome_in_a_stri ng(s: str) -> str: 
n = len(s) 
if n == 0: 
return "" 
dp =[[False] * n for in range(n)] 
max_len :: 1 
start _index = 0 
# Base case: a si ngle character i s alwgys a r,atindrowe. 
for i in range(n) : 
dp[i][i) = True 
H Base case: a substri ng of length two is a pati~arome i f Poth 
H characters ore the same. 
Lo(lgest P~lindrome in a String I 335 
for i in range(n - 1) : 
if s [i] •• s{i + 1): 
dp[i][i + 1] c True 
max_len • 2 
start _index • i 
# Find pol ind r om1 c svbs t rings of l eng th J or gre a t er. for subs~ring _len in range(3, n + 1) : 
1 I ter ate t hr ough eacn suo s~ ring o f l e ngtn 'subst r ing_ ten•. for i in range(n • sulbstr1.ng _ len + 1) : 
j ~ i + substring _ len • 1 
# I f t he firs t ona lost charac ters are th e s ame, and the 
# i nn er subs t ring is a pa lindrome. t hen the curr ent P s ub s t ring i s a pal i n dr ome. 
if s[i) ec s(j] and dp(~ + l)(j - 1]: 
dp(i](j] • True 
m1ax_len • substring _ len 
stai,t _index" 1 
r et urn s(start _index : start _index + max_len] 
Comple xity Analys is 
Time complexity: The time compl'exity of longest _pali.ndr ,ome_ln_a_string is O(n~ because each cell of then - n OP table is populated once . 
Space complexity: The space complexity is O(n2) because we're maintaining a OP table that has n2 elements. Note. the output string is not considered in the space complexity. 
Optimized Approach 
An important observation of th~ previous approacil is lhatthe base cases represent the centetsof palindromes. Understanding this, another possible strategy is to expand outward from each base case to find the longest palindrome. 
There are two types of base cases: single-character substrings and two-character substrings. We can treat each as the center of potential palindrome s, and expand outward from each of them to find these palindromes. 
We can do this by setting left and right pointers at the center, expanding them outward - as long 
as the charact ers at both pointers match - and stopping once they cani no longer form a larger palindrome. Here are two examples of this: 
[ Jef\}Jght) C¥J (rift ) 
a b C C b a b a ~ a b C C b a b a • '- single-•ch a r act e r • 
I ) 
base case 
( Je1 ][ lght) 
C¥J [r 1ht) 
a b C C b a b a ~ a b C C b a b a 
• • ~ 
\..__ t wo-charact er 
base case 
336 I Chapter 1 S. Dynamic Programming 
All .we "eed to do is kee·p track of the s.tart Index: and teogth of the. longest palindromic we find, 
ju.st as In the pre,vious approach. · 
Thi,s approach rriakes· llse of some. of the infon:n.ation fwm tt,ie ptevious OP approach, while solving 
the prot>-lem usil)~ constant spac,e. · · 
implementation - Optimb:e.C., Approach 
deif lorl)gest_palindrorne_in_a_-string_ex ·panding(s -: str) - > str: 
n • l.en(s) · 
stairt, m·ax_'1en • 0 ,, e 
for cen~er in range(n): 
II c.rieck for odd- teng'th paUndromes. 
odd_start, odd_l .en(tth • e.xpanid _p:a lindrome( ce,nter, center, s) 
if odd._lengt h > max_le 'n: 
start• odd..._start 
max_l~n ° odd_length 
II. Check for even - ten,gth palir1 ,drcomes. 
if center < n - ·l and s[center] .,. s[c'enter + 1).: 
evein-'start, even _ length = expand_p~lindrome{ 
cente~, center+ l, s 
) 
if even_length > ma·x_len:: 
start• even_s~art 
max_le .n • even_length 
r'eturn s(start : st~rt + ma.x_lenJ 
II Expands outward from the center of a base case to ideotify the st:art 
H index and length Qt toe ton9est patir fcJ,-ome 'tha~ ext~nds fro.fll ttii!:1 
// base case. 
def expand_palindrome{left: int, right: int, s: str) -> T.uple(int, int]: 
wliile ( left > 0 and r.i.ght < le.n ( s) - 1 aoi:I 
s[left - 1] == s [right + 1)) : 
left_,. 1 
right+= 1 
return · lef't; right - left + l 
Compl·exity Analysiis· 
Timecomplextty: The time complexity of longest_palindro!fte_in_a_stf'ing ... expanding is O(n·2) 
because:~xpanding from the center ot a base case takes up to O(n) time. Doing :this for each base 
case takes O(n2) time. 
Space complexity: The space complexity is 0(1) since we .are1;1't maintaining any auxiliary data 
structures. The output string is not considered in, the space complexity. 
Manacher' s Algorithm 
Aside fron:i the above quadratic-time solutions, there's a more efficient algorithm for finding, the 
longest palindromic substring: Manacher's.Algorithm. This a1gorithm runs ih (Xn) time. 
However, Manache;r's Algorithm's specialized nature makes it less common in coding. interviews. 
Longest Palindrome In a String I 337 
F' 
Most interviewers want to see solutions that show you deeply understand basic concepts and~ 
strong problem -solving skills . They are less Interested in tricky solutions that would be unlikely for 
candidates to come up with during interviews .. 
For those interested in learning more about Manacher's Algorithrp. check out the following .re­
sources (1 . 2]. 
References 
[11 GeeksfarGeeks : Manacher's Algorithm - linear Time Longest Palindromic Substring: https: 
/ / www.geeksforgeeks..org / manachers - a lgorithm-line a r- time- longest- palindromic-substring 
- part-1 / 
[21 Wikipedia : Manacher's Algorithm: https: / /en.wikipedia .org/wiki/longest_palindromic_$ubs 
tring#Manacher's _algorithm 
338 I Chapter 15. Dynamic Programming 
Maximum Subarray Sum 
Given an ar:ray of integers. return the sum of the subarray with t he lar:gest sum. 
Example: 
I 
Input: nums • [3, 1, -6, 2, -1, 4, -9) 
Output: 5 
Explanation : subarray [ 2, -1_, 4) has the largest sum of 5. 
Constraints: 
• The input array contains at least one element. 
Intuition 
Brote force approaches to this problem involve calcuf;ating the sum of every possible subarray . 
This would take at least O(n2) time, where n denotes the length of the array. So, let's consider 
alternative methods. 
The challenge with this problem lies in the presence of negative numbers . If the array consisted 
entirely of non~negative numbers, the answer would simply be the sum of the entire -array. 
To find the maximum sum given the presence of negative numbers, let's try keeping track of the 
sum of a contiguous subarray, starting at index 0. 
As, this subarrav expands and we add each number to the running sum, we'll need to decide whether 
to continue with the current subarray's sum, or start a new subarray beginning with the current 
element. To understand how we might make such a decision, let's dive into an example. 
Consider the followi ng input array: 
[ 3 1 -6 2 -1 4 -9] 
0 l 2 3 4 S 6 
The first two values of the array are positive, so we can continue expanding the current subarray 
by addin,g these to our sum (curr _sum), initialized at 0: 
n,um 
i -----------; curr _sum +• 3 
I 
[ 3 1 -6 2 -1 4 -9 ] 
I 
I = 3 
I 
e l 2 3 4 5 6 
I 
-----------
I 
num 
J -----------I 
curr_sum += 1 
I 
[ 3 1 -6 2 -1 4 -9 ] 
I I 
.. 4 I 
e 1 2 3 4 s 6 
I I 
-----------
When we reach Index 2, we land on the first negative number (·6). Adding it to the current sum 
gives us a negative sum of ·2. 
Maximum Subarray Sum I 339 
What should we do 11ow? If we r;estart the subarray at this point, the new subar ray will start With 
a sum of -6, which is less than the current sum of -2. 
num 
J. . - - - - - - - - - - - -., 
[ 3 1 -6 2 -1 4 -9 ] , cur r _sum +• -6 , 
--2 +f- larger e 1 2 3 4 s 6 ------------
num 
J. 
( 3 1 - 6 2 -1 4 - 9 ] 
1 
curr sum .. - 6 ?.--smaller , ___ - - --- --' e 1 2 3 4 s 6 
Therefore, it is better to continue with the current subarray for now. 
At index 3, we reach another important decision point : 
• If we include 2 in the current subarray, its sum increases to 0: 
f 3 
e 
1 -6 
1 2 
num 
J, 
2 -1 
3 4 
4 
5 
f 2 I 
9 ] , cur r _sum += , 
- ' - 0t-,L--smaller 
6 '----- -- ----' 
• If we restart the subarray at this index, we begin a new subarray of sum 2: 
num 
.J, 
[ 3 ! -5 2 - 1 4 -9 ] 
I 
cur r sum "" 2~larger I - I 8 l 2 3 4 s 6 --- ---- -- --
It's evident here that the better choice is to start tracki ng the sum of a new subarray, beginning it 
index 3. 
As observed, for each number in the array during this process, there are two choices: 
1. Continue: Add the curre nt number to the ongoing subarray sum ( c urr _sum + num). 
2. Restart: Begin keeping track of a new subarray starti ng with the curre nt number, with an Initial 
sum of num. 
The best choice is the larger of the two: max( curr _ sum + num, num) . 
Let's apply this logic to the rest of the array: 
[ 3 
e 
[ 3 
0 
1 
l 
1 
l 
-6 
z 
-6 
2 
2 
3 
2 
3 
num 
J, 
-1 
4 
-1 
4 
4 
5 
num 
l 
-9] 
6 
4 - 9 ] 
S 6 
340 I Chapter 15. Dynamic Programming 
(previous curr_sum value) 
-- - - - --- -- ~ -- - - - -- - -- --; curr_sum • max(curr_sum + num, num) : 
• max(2 + ( -1 ) , -1 ) 
= 1 
---- --- ----------------- --
;curr_sum = max(curr_sum + ~um, num) : 
= max(l + 4, 4) 
• 5 
-------- ------ --------- ---
( 3 
8 
1 -6 
l 
2 
3 
-1 
4 
4 
5 "' -4 
Now that we have a strategy to linearly track subarray sums, the only other thing to do is keep 
track of the largest value of curr _sum encountered. To do this, we can update a variable max_sum 
whenever we encounter a larger curr _sum value. Then, max_sum will be the answer to the problem. 
Kadane's algorithm 
The algorithm described above is formally known as •Kadane's algorithm•. Although it may not 
seem like it, Kadane's algorithm is actually a DP algorithm. What's interesting is that we didn't 
explicitly detect and solve subproblems to come up with this algorithm, like we typically do in DP. 
Instead, we solved it by linearly keeping track of a subarray sum and making decisions along the 
way. 
so. to fully understand why this is a DP problem, let's explore how we would solve it using the 
traditional DP approach of breaking the problem into smaller subproblems, and solving them step­
by-step. This is demonstrated in the next section of this explanation. 
Implementation 
def maximum_subarray_sum(nums: List[int]) -> int: 
if not nums: 
return 0 
# Set the sum variables to negative infinity to ensure negative 
# sums can be considered. 
max_sum a current_s~m = float('-inf') 
# Iterate through the array ~o find the maximum subarray sum. 
for num in nums: 
# Either add the current number to the existing running sum, or 
# start a new subarray at the current number. 
current_sum = max(current_sum + num, num) 
max_sum: max(max_sum, current_sum) 
return max_sum 
Complexity Analysis 
Time complexity: The time complexity of maximum_subarray_sum is O(n) because we iterate 
through each element of the input array once. 
Space complexity: The space complexity is 0(1). 
Intuition - DP 
Let's discuss how we would approach this problem as we did with other OP problems in this chapter. 
An important observation is that every possible subarray ends at a certain index. This inversely 
means each index signifies the end of several subarrays, one of which will have the maximum 
subarray sum (shortened to "max subarray~ moving forward) ending at that index. 
Maximum Subarray Sum I 341 
For: example . we can see the max subarray that ends at index 3 b e low by consider ing all subarrays 
ending at index 3: 
[ 3 1 -6 2 -1 4 -9 ] sum • e 
e 1 2 3 4 5 6 
[ 3 1 -6 2 -1 4 -9 ] sum• -3 
8 1 2 3 4 5 6 
[ 3 1 -6 2 -1 4 -9 ] sum• -4 
8 1 2 3 4 5 6 
ma>< 
[ 3 1 -6 2 -1 4 -9 ] !sum= 2) 
8 l 2 3 4 s 6 
So, how can we find the max subarray that ends at each index? Consider the last index of the array; 
cp 
[ 3 1 -6 2 -1 4 -9 ] max_subarray( i) = ? 
e l 2 J 4 5 6 
One thing we know for sure is the max subarray ending at this index will definitely include the value 
at this index. We just need to determine if there are any elements to the left that also contribute 
to this max subarray. In other words, we need to find the max subarray that ends rJght befpre the 
last index: 
tp 
[ 3 1 -6 2 -1 4 -9 ] max...csubarray(i - 1) + ( _..9) 
0 1 2 3 4 s 6 
Another thing to consider is the possibility that max_subarray( i - 1) is negative. This woufd 
mean the max subarray should only consist of -9, as a further negative contribution will only de­
crease the sum. Therefore, the formula becomes: 
l max_subarray(i) = max(max_subarray(i - 1) + nums[i], nums[i]) 
As we see, this is a recurrence relation that takes advantage of an optimal substructure, wherethe 
max subarray at the current index depends on the max subarray at the previous ihdex .. 
This indicates we can solve this problem using DP. Translating the above recurrence relation to a 
DP formula gives u.s: 
fdp[iJ = max(dp[i - 1] + nums[iJ, nums[i]) 
Now, let's consider what the base case for this problem is. 
Base case 
The simp·lest subproblem occurs when we consider only the first element of the array (i.e., wheoi 
342 I Chapter 15. Dynamic Programming 
• e). When there's only one element. there's only one subarray. Therefore, we can set dp [ 0] to 
nums[0] as our base case. 
Populating the OP array 
With the base case established, we can populate the rest of the OP array. Starting from index 1 
and going up to index n - 1, we calculate the maximum subarray sum ending at each index using 
the aforementioned recurrence relation . 
As we populate the DP array, we need to keep track of the maximum value in the DP array, 
11aix_sum, representing the largest sum of any subarray within the entire array. By the time we 
finish populating the DP array, we can just return max_sum. 
Implementation - DP 
def maximum_subarray_sum _dp(nums: List[int]) -> int: 
n = len(nums) 
if n •= 0: 
return e 
dp = (0] * n 
# Base case : the maximum subarra~ sum of an array with just one 
# element is that element . 
dp[0] = nums[0] 
max_sum = dp[0] 
# Populate the r est of the DP array. 
for i in range(l, n): 
# Oeter mine the maximum subarray sum ending at the current 
# inde x. 
dp[i] = max(dp[i - 1] + nums[i], nums[i]) 
max_sum = max(max_sum, dp[i]) 
return max_sum 
Complexity Analysis 
Time complexity: The time complexity of maximum_subarray_sum_dp is O(n) since we iterate 
through n elements of the DP array. 
Space complexity: The space complexity is O(n) because we're maintaining a DP array that contains 
nelements. 
Optimization 
An important thing to note is that in the DP solution, we only ever need to access the previous 
value of the OP array (at 1 - 1) to calculate the current value (at 1). This means we don't need to 
store the entire OP array. 
Instead, we can use a single variable to keep track of the current subarray sum and update this 
value to calculate the next subarray sum. 
This approach reduces the space complexity to 0(1). The adjusted implementation of this can be 
seen below: 
def maximum_subarray_sum_dp_optimized(nums: List[int]) -> int: 
Maximum Subarray Sum I 343 
n"' len(nums) 
if n =• 0 : 
return 0 
current_sum • nums[0) 
max_sum c nums[0) 
for i in range(l, n): 
current_sum • max(nums[i], current_sum + nums[i)) 
max_sum = max(max_sum, current_sum) 
return max_ sum 
As we can see, we've ended up wi,th an optimized OP solution that's nearly identical to the solution 
we came. up with in the first approach: Kadane's algorithm . 
344 I Chapter 15. Dynamic Programming 
0/1 Knapsack 
You are a thief planning to _rob a store. However, you can only carry a knapsack with a 
maximum capacity of cap units .. Each item (i) in the store has a weight (wei,ghts[i]) and 
a value (values[i]). 
Find the maximum total value of items you can carry in your knapsack. 
E,cample: 
item 0 item 1 item 2 ltem 3 
[ $70~ $50 pe I $10 } 
w"' 5 w • 3 'Ill., 4 'Ill ... 1 
cap = 7 
1.tem 1 
1 $50 J w ., 3 
i t em 2 
I $4e J 
'Ill = 4 
l 
Input: cap = 7, weights = [5, 3, 4, 1), values = [70 , 50, 40, 10] 
Output: 90 
Explanation: The most valuable combination of items that tan flt in the knapsack together 
are items 1 and 2. These items have a combined value of 50 + 40 = 90 and a total weight of 
3 + 4 = 7, which fits within the knapsack's capacity. · 
Intuition 
For each item, we have two choices: include it in the knapsack, or exclude it This binary decision 
Is why this classic problem is called "0/1 Knapsack.• 
The brute force approach involves making this decision for every item. Since two choices can be 
made for each item, this results in 2 · 2 · 2 · •.. · 2 = 2" possible combinations of choices. As we.can 
see, generating all possible combinations is inefficient 
A greedy solution that involves picking the most valuable items first isn't a good choice either, as 
It doesn't always lead to the optimal outcome, which we can see in the example below: 
i t em 0 item 1 item 2 item 3 
I s10 I [ $50 ] I $40 I I s10 I 
w • 5 w • 3 W • 4 w "' 1 
0/1 Knapsack I 345 
option 1 : take the most 
valuable item first 
cap• 7 
item 3 
I $1e l 
..., = 1 
item 0 
$10 I 
w "' 5 
value= 80 
option 2 : optimal solution 
cap= 7 
item 1 
I $s0 l 
1'/ C 3 
item 2 
1 $40 1 w ~ 4 
value• 90 
So, let's approach this problem from a different angle . Consider the first item from the above item 
list (i = 0). What's the most value we can attain with a knapsack of capacity 7. if we include­
this item? What about if we exclude this item? Let's define the function knapsac::k(i, cap) 1X1 
represent the maximum value achievable with items starting from Index i and a knapsack capacity 
of cap: 
cp 
item 0 
$70 
w = 5 
cap= 7 
item 1 
r ss0 
w = 3 
item 2 
$40 
w = 4 
item 3 
$10 
w = 1 
knapsack(i = 0, cap= 7) =? 
We explore the implications of including or excluding this item, separately. 
Including item i 
Picking the first item gives a value of 70. This item weighs 5. so our knapsack now has a remaining 
capacity of 7 - 5 = 2. With an updated capacity of 2, what's the optimal combination possible with 
the remaining items in our selection? 
This question leads us to realize that if we determine the maximum value that can be obtained from 
the remaining items (starting from index 1) with a knapsack capacity of 2, we can find the solutiort 
346 I Chapter 15. Dynamic Programming 
► 
cp 
item 0 item 1 item 2 item 3 
( $78 I $50 [ $40 I $10 
w = 5 
i"clude w = 3 w"' 4 W· • 1 
70 + knapsack(i ~ 1, cap= 7 - 5 = 2) 
item e 
$70 
w = 5 
We've identified that this case can be solved by solving a subproblem , which means we're dealing 
with a problem that has an optimal substructure. 
Therefore, we can generalize a recurrence relation for this case. Below, c denotes the remaining 
knapsack capacity we want to solve for (we give it a different name because it can be different to 
the initial value of cap): 
I 
If we include item i, the most value we can get is 
values(i] + knapsack(i + 1, c - weights[i)) 
Excluding item i 
Now, let's say we exclude item 0. This means our knapsack will maintain a capacity of 7. Here, the 
most value we can get is just from the maxi mum value from the rest of the items, with a knapsack 
of capacity 7: 
cp 
item 0 
1 $10 I 
w .. 5 
exclude 
cap= 7 
item l 
$50 
w;,: 3 
it.em 2 
I $40 I 
\ill a 4 
item 3 
I s10 I 
w ;,: 1 
knapsack(i = 1, cap= 7) 
Again, tlnis case can be solved by solving a subproblem; 
I If we exclude item i, the most value we can get is knapsack(! + 1, c). 
Now that we've established the recurrence relations for both cas,es (including and excluding item 
i), we can combine them: the maximum value we can get from any selection of items is the larger 
value obtained from these two cases: 
0/'1 Knapsack I 347 
I 
knapsack(i, c). = max(inc.lude item i, exclude item ;L) 
= max(values[i] + knapsack(i + 1, c - weights[iH, 
knapsack(i + 1, c)) 
One case we haven't covered yet is the possibility the item does not fit in the knapsack. In this gse, 
we have no choice but to exclude the item, resulting in a maximum value of knapsack(i + 1, c), 
as discussed earlier. 
Dynamic programming 
Given this problem has an optimal substructure, we can translate our recurrence relations dlrecUY 
into OP formulas: 
if weights[i] <• c: # If item i fits in a knapsack of capacity c. 
dp[i)[c] = max(values[i] + dp(i + 1][c - weights[i)], 
dp(i + l](c)) 
else: H If item i doesn't fit . 
dp[i][c] = dp[i + l][c] 
For clarity, there are two dimensions in our OP table : 
• One for the current item, i. represented by the rows of the DP table. 
• One for the current knapsack capacity , c, represented by the columns on the DP table. 
With this in mfnd, let's think about what the base cases should be. 
Base cases 
The simplest version of this problem is when there are no items in our selection, meaning the 
maximum value we can attain is 0. But which cells of the OP table represent this base case? 
We know that when i = n - 1, only one item from the selection is being considered (where n 
denotes the total number of items) : 
item 0 item 1 iterii 2 
9 item 3 
( $70 sse $40 , , 
$18 
w = 5 w = 3 w = 4 w = 1 
This implies that when i = n, no items are being considered. Therefore , we can populate the 
DP table using dp(n][c] = 0 for all c. The reason i = 0 isn't the base case is becaus~ i • e 
encapsulates all items starting from index 0. 
Another subproblem we know the answer to is c = 0. since no items can fit in a knapsack of 
capacity 0. For this, we can populate the DP table using dp[i](0] = 0 for all 1. 
Let's draw the DP table with just the base case values , to get a bett,er idea of what this looks like: 
348 I Chapter 15, Dynamic Programming 
C 
9 l 2 3 • S 6 7 
0 0 
1 0 
1 2 0 
I 
3 0 
0 0 0 0 0 0 0 0 r(n)4 
base J 
cases 
As shown, the first column and last row are set to O for the base c:ases. 
Populating the DP table 
We populate the DP table starting frQm the smallest subproblems (excluding base cases). Specifi· 
cally, this means starting from row i = n - .1, where only the last item is considered, and ending 
at i .. 0, where we consider all items. For each of these rows, we iterate through each possible 
knapsack capacity from c = 1 to c == cap. 
C 
9 l 2 J 4 5 6 7 
e 0 I end 
1 0 . 
i 2. 0 . 
3 0 s.tart . ,-
4 0 0 0 0 0 0 0 0 
Once the DP table is populated, we return dp[0] [cap], which stores ~he maximum value after all 
items and knapsack capacities are considered. 
Implementation 
def knapsack(cap: int, weights : List[int], values: List[int]) -> int: 
n = len(values) 
# Base case : Set the first column and last row to 0 by 
# initializing the entire OP table to 0. 
dp = [[0 for x in range(cap + l)] for x in range(n + 1)] 
# Populate the DP table. 
for i in range ( n - 1, -1, -1): 
for c in range(l, cap+ 1): 
# If the ite m 'i' fits 
# the maximum value at 
# l. The maximum 
# 2. The maximum 
value 
value 
in the current knapsack capacity, 
1 dp[i )[c}' is the largest of eith er: 
if we include item 'i
1
• 
if we exclude item 'i'. 
if weights[i] <= c~ 
0/1 Knapsack I 349 
dp(i)[c] .. ma x (values[i) + dp[i + l](c - weights[i]J, 
dp[i + l](c]) 
If If it do_esn 't f it , we ha v e 't o exclu de i t . 
else: 
dp[i][c] e dp[i + l](c] 
retu ~n dp(0][cap] 
Complexity Analysis 
Time complex ity: The time comple xity of knapsack is O(n . cap) because each cell of the DPt.abfe 
is populated once. 
Space complexity: The space complexity is O(_n • cap) because w e maint ain a DP table that stores 
(n+ 1)-(cap+ 1) elements. 
Optimization 
We can optimize the solution by recognizing that. for each cell in the DP table , we only need access 
cells frorn the row below it. 
Therefore. we only need to mainta,in two rows : 
• curr _row: the current row being populated . 
• prev_row: the row below the current row. 
This effectively reduces the space comple xity to O{cap) . Below is the optimized code: 
def knapsack_optimi z_ed (cap : int, weights : List (int], values: List[intJ) 
- > int: 
n = len ( values) 
# Initializ e 'prev_ r ow' as the DP valu es o f t he r ow below the 
# curr ent r ow. 
prev_row = [0) * (cap+ 1) 
for i in range(n - 1 , -1, -1) : 
# SeT th e f irst cell of t he •c urr_ro w' to 0 to se t the base 
# case f or this row. Thi s i s done by i nitializing the entire 
II row t o 8 . 
curr_row = (0) •(cap+ 1) 
for c in range(l , cap+ 1): 
# I f i tem 'i ' fits in t he c urre nt knap s ack capacity, t,he 
# maxi mum va l ue at 'c urr _row [ c]' i s t he 1 arge s t of either : 
# 1 . The maxi mum v,alue i f we inc l ude i t em ' i '. 
# 2. The maxi mum va l ue if we exc lu de i tem ' i '. 
if weights [!] <= c: 
curr_row[c] = max(values[i) + prev _ row[c - weights(i]J, 
prev _row [ c]) 
# I f item 'i ' doesn 't f i t, we exclude i t. 
else : 
curr _row[c] = prev_row[c] 
# Set • pre v_r ow' to 'cur r _r ow• values for the nex t i teration. 
prev_row = curr _row 
return prev_row[cap] 
350 I Chapter 15. Dynamic Programming 
m 
Greedy 
Introduction to Greedy Al,gorithms 
Greedy algorithms are a class of algorithms that make a series of decisions, where each decision 
ls the best immediate choice given the options available. To understand this. let's dive into an 
analogy. 
Imagine you're planning a road trip from city A to city E, and you want to visit cities B, C, and D 
along the way: 
30 min 
35 min 
You want the fastest route for this journey, so you aim to optimize the route. One op,tion is to 
check ev,ery possible route to see which one takes the least amount of time to drive through, but 
this approach is quite ~me consuming. 
Instead, you decide to take the route with the shortest duration at each leg of the trip, understand­
ing that it will result in the quickest journey: 
I 351 
D 39 min _ 
This is effectively a g-reedy apprc;,ach to the problem, where you choose the ,pest option at eacti 
step. aiming to find the best solution overall . 
How does a greedy algorithm work? 
More formally, a greedy alg0,rithm follows the greedy choice property, which states-that the ties! 
overall solution to a problem (global optimum) can be arrived at by making the best possible cfeci. 
sfon at each step Oocal optimum) . 
Each decision is made baS'ed only on the current context. and ignores its impact on future st'P5, 
This process continues until the algorithm reaches a final solution. 
How to teFI if a problem can be solved using a greedy approach 
Greedy approac;hes are generally used for optimization problems, similar to DP. This l"l'lea"-$~ 
check if the problem has an optimal substructure which can be broken down and solved bys­
subproblems . 
The key difference between OP and greedy approaches is their decision-making strategies. G~ 
algorithms follow the greedy choice property, while OP considers all poss itble so.lutions to find the 
global optimum. It's generally the case that all greedy problems can be solved using DP, butnQtal 
OP problems can be solved using a greedy approach. 
Real-world Exam1ple 
Huffman coding in data compression: Huffman coding is a,n algorithm that assigns variable-ie,igth 
codes to input characters based on their frequencies, with the most frequent c_ha,racter-s getting the 
shortest codes. The goal is to minimize the overall size of the encoded data . The greedy-aP.Proadi 
works by always combining the two least frequent characters first (local optimum), ensuring thi 
each step reduces the size of the overall encoding (global optimum) . "Jhis method is w~delyusedfn 
file compression formats like ZIP, and media compression standards like JPEG. 
352 I Chapter 16. Greedy 
chapter Outline 
,------ -- ----------, 
1 Reaching • Dest:inatian 
, • Jump to the End 
: • Gas stations 
I I 
'\ ---- --- ----- --- --- -- -~ 
,----------------, 
I I 
' Resource A\u»cation • 
: - Candies : 
' I 
, _ - ---- - --- -------, 
It's impracticat to pr,ovide a one--size-flts·all framework for solving greedy problems because each 
one Is unique. Instead, this chapter explores a variety of unique situations in which a problem 
can be solved using the greedy choice property to provide a general understanding of how this 
property works. 
Introduction to Greedy Algorithms I 353 
Jump to the End 
You are given an integer array in which you're originally positioned at index 0. Each nu?'i>f:r in the array represents the maximum jump distance from the current Index . Oeterm,n~ if it's possible to reach the end of the array. 
Example 1: 
~~ 
[ 3 2 0 2 5 ] 
I Input: nums ... [3., 2., 0., 2, 5] 
Output: True 
Example 2: 
~ ~~ 
[ 2 1 0 3 ] 
\... dead end 
[ 2 1 0 3 ] 
\.. dead end 
Input nums • [2., 1., 0., 3] 
Output : False 
Constraints: 
• There is at least one element in nums. 
• All integers in nums are non·negative integers. 
Intuition 
From any index 1 in the array, we can jump up to nums ( i] positions to the right. This means the furthest index we can reach from any given index i . is i + nums [ i]: 
[ 3 5 ] 
e 1 2 3 4 
f'urthest index we can jump to from i = i + nuins[i] 
If the array consisted entirely of positive numbers . jumping from index Oto the last index would be straightforward , as there would always be a way to progress forward toward the last index. The challenge arises when we encounter a O in the array. as a O is effectively a dead end, since landing on it disallows any further movement 
Consider the example betow: 
[ 3 
e 
2 
1 
0 
2 
2 
3 
5 1 
4 
let•s think about this problem backward . Our destination is the last index, index 4, but let's say we've already made it there . How did we reach this inde x? In this example, it's possible to make it to index 4 from index 3: 
354 I Chapter 16. Greedy 
[ 3 
0 
2 
1 
0 
2 
~ 
2 5 ] 
3 
This means that if we fmd a way to reach index 3. we know for sure we can make it to index 4. The 
key observation here is that If we can reach the last index from any earlier Index, this earlier Index 
becomes our new destination. 
With this in mind, let's go through this example in full, starting with the last index as our initial 
destination: 
rp 
[ 3 2 0 2 5 ] ; destination -.. - 4 -: 
Cf 
________ ___ _, _ 
e 1 2 i3 
destination 
To find earlier indexes that can reach the destination, let's move backward through the array, start­
ing at index 3. As we do thi~ !or each index, we check if we can reach the .current destinath;,n 
from this Index. If we can, this mdex becomes the new destination. We do this by checking if it's 
possible to jump to the destina,tion from this index: 
I if i +- nums(i] t destination, we can jump to destination from index i. 
q1;-, 
, :,J 
[ 3 2 0 2 s ] 
e 1 2 3 
Cf destination 
[3 2 0 2 5 ] 
,0 1 2 Cf 4 
destination 
,- - --- -- - ---- - - -- --- -- - -
1 + nums [ 1] • 1 + 2 : 
= 5 i destination : 
----+ dest-ination = i = 3 1 
-- - -- - --- -- - -- - - - - - ---_, 
With the destination at index 3, let's continue moving backward through the array. 
Now, we're at index 2. Below, we see we cannot reach the destination from index 2, so the desti­
natio·n is not updated. 
[ 3 
e 
2 
1 
p 
0 2 5 ] 
2 Cf .. 
destinati on 
--------- --- ------ ----------1 
, i + nums [ i] = 2 + 0 
: = 2 < destination 1 
1 --+ cannot reach current destination 1 
'----------- ----------------~ 
Continue with this logic for the remaining numbers in the array: 
Jump to the End I 355 
[ 3 
m -----~- '".J 
2 0 2 5 ] 
e 1 2 
<f 
4 
destination 
e <p 2 
dest i nation 
[ 3 2 
tf 
1 
des tination 
0 
2 
2 
3 
2 
5 ] 
4 
5 1 
-4 
- - - - - - - - - - -- - - - - - - - - - - -, ; i + n ums[i] • 1 + 2 , 
, • 3 ~des t ination : 
• __. desti na.tio n = 1 = 1 : ,_ - - - - - - - - - - - -- - - -- - - - - -
----------------------- ' i + nums[i ] • 0 + 3 , 
• 3 ~destination : 
~ destinati on • 1 • e 
Fina lly, we see that once we've fini shed iterating through each index, the destinatio n is set to index 0. This means we've successfully found a way to jump to the end from index 0. 
Therefore , we return true w hen destin ation == e. Otherwise, we cannot reach the destination from index O. so we return fal se. 
An interesting aspect of t his approach is that as soon as we find an index i from where we can reach the destinatio n, we update the destination to that index and assume that this is the correct decision : 
cp~ cp 
[ 9 6 7 0 4 2 0 5 ] [ 9 6 7 0 4 2 e s 1 
0 1 2 3 4 5 6 <p 0 l 2 3 4 
<;> 0 7 
destination dest i nation 
The thing is. there can sometimes be multiple indexes which can reac h the destination . So, how do we know that choosing the first valid index we encounter from t he right is the best choice? 
[ 9 
0 
6 
1 
7 
2 
0 
3 
4 
4 
2 
5 
0 5 ] 
6 
er destination 
The key to understanding why is reali zing that all the other Indexes which can reach the destination 
can also reach this first valid index: 
356 I Chapter 16. Greed y 
~~ 
[ 9 6 7 0 4 2 0 5 ] 
0 1 2 3 1 <f> 
destination 
Therefore, by choosing the first valid index, we effectively simplify our problem without missing 
any potential solutions. 
This is indicative of a greedy solution: since the greedy choice property is satisfied, we make the 
best immediate choice at each step as we move backward through the array (local optimums). 
hoping it leads to the overall solution (glabal optimum). 
Implementation 
def jump_to_the_end(nums: List[int]) -> bool: 
II set the initial destination to the last index in the array. 
destination= len(nums) - 1 
H. Traverse the array in reverse to see if the destination can be 
# reached by earlier inde,x_es. 
fot i in range(len(nums) - 1, -1, -1): 
# If we can reach the destination from the current index, 
# s et this index as the new destination . 
if i + nums[i] >= destination: 
destination; i 
11 If the destination is index 0, we can jump to the end from index 
# 0. 
return destination== 0 
Complexity Analysis 
Time complexity: The time complexity of jump_to_the_end is O(n), where n denotes the length 
of the array. This is because we iterate through each element of nums in reverse order. 
Space complexity: The space ,complexity is 0(1). 
Jump to the End I 357 
Gas Stations 
There's a circular route which contains gas stations. At each station, you can fill your car 
with a certain amount of gas, and moving from that station to the next one consumes some 
fuel. 
iFind the index of the gas station you would need to start at, in order to complete the circuit 
without running out of gas. Assume your car starts with an empty tank. If It's not possible 
to complete the circuit, return -1. If it's possible, assume only one solution exists. 
Example: 
I 
Input: gas = [2, 5, 1., 3]. cost = [3, 2, 1, 4] 
Output: 1 
Explanation: 
Start at station 1: gain 5 gas (tank = 5), costs 2 gas to go to station 2 (tank = 3). 
At station 2: gain 1 gas (tank= 4), costs 1 gas to go to station 2 (tank= 3). 
At station 3: gain 3 gas (tank = 6), costs 4 gas to go to station 3 (tank = 2). 
At station 0: gain 2 gas (tank= 4), costs 3 gas to go to station 1 (tank= 1). 
We started and finished the circuit at station 1 without running out of gas; 
Intuition 
Before deciding which gas station to start with, let's first determine if it's even possible to complete 
the circuit with the total amount of gas available. 
Total gas vs total cost 
Case 1: sum(gas) < sum(cost) : 
The first thing to realize is if the total gas is less than the total cost, it's impossible to complete the 
circuit No matter where we start, we'll run out of gas before completing the circuit. So, in this 
situation, we should return -1. 
Case 2: sum(gas) ~ sum(cost): 
Now, let's consider the more interesting case where the total travel cost is less than or equal to the 
total amount of gas available. 
Here's a potential hypothesis : 
I 
S!nc~ there's enough total gas to cover the total cost o~ travel, there must be a start point In the 
c1rcu1t that allows us to complete it without ever running out of gas. 
It's tough to conflrl'r! this hypothesis without examining an example, so let's dive into one. 
Finding a start point 
Consider the following example where sum(gas) > sum(cost): 
gas = [ 3 2 1 3 3 2 3 4 ] 
cost = [ 2 1 4 1 2 6 0 3 ] 
358 I Chapter 16. Greedy 
We don't necessarily need to consider the gas and cost separately. At any station 1, we collect 
gas[i] and consume cost[i] to move to the next station. We can consider both at the same 
time by getting the difference between these values, which provides the net gas gained or lo$t at 
each station: 
gas= [ 3 2 1 3 3 2 3 4 J 
cost"' [ 2 1 4 1 2 6 8 3 ] 
l l l l l l 1 1 
net gas: 1 1 -3 2 1 -4 3 l 
Let's start at station O with an empty gas tank and see how far we c~n go. The net gas at this station 
is positive (1). which means we have enough gas to reach the next station. Let's add 1 to our tank; 
p I -- ---- ---I 
1 1 -3 2 1 -4 3 1 
I tank+= 1 I 
I • 1 • 
I I 
e 1 2 3 4 s 6 7 ------- --
start 
Note that index i refers to the current gas station, whereas start refers to the gas station we 
started from. 
At station 1, we encounter the same situation: 
~ ' ------- -I 
1 1 ·3 2 1 -4 3 1 , tank+= 1 I 
I • 2 I 
I I 
e 1 2 3 4 s 6 7 ---- ---- --
start 
At station 2, our tank falls below 0, indicating we don't have enough gas to make it to the next 
station: 
p ----- ----- -------- ---- -------' tank+= (-3) 
1 1 -3 2 1 -4 3 1 I 
I = -1 < 0 
e 1 2 3 4 s 6 7 : -+ cannot make it to the next station : 
start -------- ------------------- --
This means we cannot start our journey at station 0. Should we go back and try station 1? The key 
observation here is that if we didn't have enough gas to get from station Oto station 3, we also 
wouldn't have enough if we started at any other station before station 3: 
1 1 -3 2 1 -4 3 1 ,-;a-nk ·,; 0-1 
·--------' 
e 1 2 3 4 5 6 7 
start 
This is a general rule: 
Gas Stations I 3S9 
I 
If we cannot make It to station b from station a. we cannot make It to station b from any of the stations In between. either: 
it we cannot drive from a to b w·ithout running out of gas, 
we cannot start anywhere between a and b without running out of gas. 
~ ~ JC 
• • . ... a b a b 
Let's try to understand why. If we only just ran out of gas right before reaching station b, this means our tank maintained a non-negative amount of gas until station b: 
tank 
01----------~---l----station ' 
1-------------4)( 
. . ... a b 
Consequently, starting anywhere el·se before station b will result in us missing a non-negative amount of gas from the previous stations . Therefore, starting at any of these in-between sta· tions doesn't allow us to progress to station b. 
Back to our example. let's now try resetting our tank to O and restarting at station 3 (at i + 1), 
since we just discussed how starting at stations O to i doesn't work: 
p 
--------1 -3 2 1 1 -4 3 1 : tank = 0 
I 
I 
0 1 2 3 4 --------5 6 7 
start 
We continue until we reach a point where we cannot proceed to the next station: 
~ - - ------1 1 -3 2 1 -4 3 1 f k I 
1 tan += 2 1 
0 1 2 3 4 s 6 7 I : 2 I 
start --------
~ --------1 1 ~3 2 1 -4 3 1 I k ' 1 tan +• l 1 0 1 2 3 4 5 6 7 I : 3 I 
start ------ --
360 I Chapter 16. Greedy 
1 
► 
q3 
1 1 - 3 2 1 -4 3 
0 1 2 3 4 s 6 
start 
1 
7 
: tank +• (-4) : 
I • -1 < 0 I 
: -.. cannot make 1 t to the next stati on : 
-----------------------------
As we can see, we ran out of gas at station S, which means we can't start from stations 3 to 5, 
either. So, let's try restarting at statio n 6. 
After resetting the tank to 0, let's continue traveling through the stations: 
p 
1 1 -3 2 1 - 4 3 1 :-ta~k ~: 3 -: 
e 1 2 3 4 5 6 7 , _____ :__3_, 
start 
qi 
1 1 -3 2 1 -4 3 1 ;-ta~k -:..: i -; 
8 1 2 3 4 5 6 7 I • 4 1 
start -- -- - -- -
We've reached the end of the array. Should we go back to the start of the array to check if starting 
from station 6 allows us to complete the circuit? Or is reaching the end from station 6 enough to 
finish the circuit? let's look into this. 
Proving we have enough gas to complete the circuit after reaching the end of the array 
We can determine this via a proof by contradiction. If the gas we have by the end of the array is 
not enough, that means no solution exists: no station at which we could start in order to complete 
the circuit This implies that no matter where we start. we will hit a deficit (i.e .• a point where our 
tank falls below 0) before completing the circuit. 
Consider a segment of the circuit where we run into a deficit: 
1----- - - - - ---,c • • • .. . a b 
We learned earlier tlnat we cannot start at any station between a and b {inclusive) without running 
into a deficit. So, we can characterize this entire segment as having less total gas than the total 
cost required to travel through it. 
After concluding that we cannot start anywhere from stations a to b, we decide to restart at the 
next station after b, which represents the start of the next segment. Keep in mind that since there 
is no solution in this proof, every segment in the circuit will end with a deficit: 
Gas Stations I 361 
This means each of these segments has less total gas than total cost. Therefore, for there to be no 
starting point, sum( gas) would have to be less than sum( cost). 
However, we know that sum(gas) ! sum(cost), confirming there must bea valid start polntthat allows us to complete the circuit 
Therefore, in our example, we can confirm that station 6 Is the answer for the following reasons, 
• sum(gas) ~ sum( cost) implies that a solution must exist. 
• We confirmed that starting anywhere before station 6 will result in us running into a deficit 
• We didn't encounter any deficit from station 6 to the last :station in the array. 
So. we just need to return start. which is station 6 in our example. 
This Is considered a greedy solution because we assume the first station we encounter that doesn't 
run into a deficit by the end of our array, is the start point that allows us to complete the cirtuit 
without testing every possible station in the array as the start point The locally optimal choices 
(moving forward when possible, resetting when encountering a deficit) lead to the globally optimal solution (finding the correct starting point). 
Implementation 
def gas_stations(gas: List[int], cost: List[int]) -> int: 
# If the total gas is l ess than the total cost, completing the 
# circuit is impossible. 
if sum(gas) < sum(cost): 
return -1 
start = tank = 0 
for 1 1n range{len(gas)) : 
tank+= gas[i] - cost[i] 
# If our tank has negative gas, we cannot continue through the 
# circuit from the current start point, nor from any station 
# before or including the current station 'i ' . 
if tank < 0: 
# Set the next station as the new start point and reset the II tank. 
start, tank= i + 1, e 
return start 
362 I Chapter 16. Greedy 
► 
complexity Analysis 
Time complexity: The time complexity of gas_stations is O(n), where n denotes the length of 
the input arrays. This is because we iterate through each element in the gas and cost arrays. 
space complexlty: The space complexity is O(l). 
Interview Tip 
I 
I 
-------------- -- - ---------------- ------- --------------
l"ip: Demonstrate your greedy solution with examples If proving it formally "is too 
difficult. 
-ri­·v· 
In some problems. such as thi's one, proving that a greedy solution works might be complicated . 
especially in an interview setting . If you and the interviewer are on the same page about this, 
a good comprromise is to demonstrate the solution's correctness with a few diver se examples. 
This approach allows both you and the interviewer to have confidence in your solution in the 
, absence of a thorough proof . , 
,_ ------------.. -- ----------.. --- ------ ----- --.. - .. --.. ---- -- - -.. ----- ---, ' 
Gas Stations I 363 
Candies 
You teach a class of children sitting in a row. each of whom has a rating based on their performance. You want to distribute candies to the children while abiding by the following rules: 
1. Each child must receive at feast one candy. 
2. If two children sit next to each other, the child with the higher rating must receive more cand,ies. 
Determine the minimum number of candies you need to distribute to satisfy these condl· tions. 
Example 1: 
Input ratings = (4, 3, 2, 4, s, 1] 1 
Output 12 
Explanation: You can distribute candies to each child as follows: [3, 2, 1, 2, 3, 1). 
Example 2: 
, Input ratings • [ 1, 3, 3] 
Output 4 
Explanation: You can distribute candies to each child as follows: [1, 2, 1]. 
Intuition 
For starters, we know we need to give at least 1 candy to each of the n children to satisfy the fif'St requirement of this problem . As for the other requirement, let's start off by considering a few specific cases. 
Uniform ratings 
Consider the situation where all children have the same rating. Since no child has a higher rating than another, we can give each child one candy to meet both requirements. 
Increasing ratings 
ratings= [ 2 
candies= [ 1 
== 2 - - 2 == 2 -- 2 1 
1 1 1 1 ] 
Now, consider the case where the children 's ratings are in strictly increasing order. Here, each child should receive one more candy than their left-side neighbor. 
ratings= [ 1 < 3 < 4 
candies= [ 1 2 3 
< 6 < 8 ] 
4 5 ] 
The first child gets one candy because they have no left-side neighbor, and a smaller rating than their right-side neighbor. Each subsequent child has a higher rating than their left-side neighbor, so gets one more candy than that neighbor. 
364 I Chapter 16. Greedy 
ratings-= [ 1 3 4 6 8 ] 
candies• [ 1 2 3 4 s ] 
rating[i ) > ratings [! - 1] 
~ candies[!] • candies[! · 1] + 1 
Decreasing ratings 
Here, each child needs to receive one more cand y than their right-side neighbor . 
ratings 2 [ 7 > 6 > 4 > 3 > 2 J 
candies .. [ 5 4 3 2 1 ] 
This is the same as the previous case, but in reverse. To populate the candies array in reverse, we 
start with the child furthest to the right, giving them one candy. Moving leftward, we give each 
child one more candy than their right-side. neighbor. 
ratings= [ 7 6 4 3 2 ] 
candies= [ 5 4 3 2 1] 
Non-uniform ratings 
rating[!]> ratings(!+ 1) 
~candies(i] •candies[!+ 1) + 1 
Unlike previous cases, in a non-uniform distribution of ratings. children can have higher ratings 
than their left-side neighbor, right-side neighbor. both neighbors, or neither. This makes handling 
non-unit.arm ratings more complex. 
What if we can handle these cases separately? Specifically, we could use: 
• One pass to ensure children with a higher rating than their left-side neighbor get more candy 
(handle increasing ratings). 
• A second pass to ensure children with a higher rating than their right-side neighbor get more 
candy (handle decreasing ratings). 
This allows us to apply the logic we used for increasing and decreasing ratings in two separate 
passes. Let's see if this strategy works over the following example. starting with an initial distribu­
tion of 1 candy for each child to ensure we meet the first requirement of this problem: 
3 
2 
candies 
1 
e 
[ 4 3 2 4 s 1 ] 
e l 2 3 4 s 
ratings 
First pass: handle increasing ratings 
Iterate through the ratings array and, for each child, check if they have a higher rating than their 
Candies I 365 
► 
left-side neighbor(if ratings[i] > ratings [i - 1)). Start from index 1 since the child atln· 
dex O doesn't have a left-side neighbor. 
• If a child's rating is higher than their left-side neighbor's rating, make sure they have at least onemorecandythantheirleft-side neighbor(candies(i] ,. candi.es[i - 1] + 1). 
• Otherwise, just continue to the next child's rating . 
We can see how this process updates the candy distribution below: 
candies 
candies 
candies 
3 
2 
1 
8L------------~ [ 4 > 3 
e 1 
3 
2 
1 
2 4 
2 l 
ratings 
tp 
5 
4 
l ] 
s 
9,__ ___________ 
~ 
3 
2 
1 
[ 4 
e 
3 > 2 4 
l 2 3 
ratings 
cp 
s 
4 
1 1 s 
9......, ___________ ~ 
[ 4 
e 
3 
1 
2 < 4 S 
2 ) 4 
rat i ngs 
1 ] 
s 
366 I Chapter 16. Greedy 
► 
~ 
3 
2 
candies 
1 
e 
[ 4 3 2 4 < 5 1 ] 
e 1 l 3 4 5 
ratings 
3 
2 
~ candies 
1 
e 
[ 4 3 2 4 s > 1, ] 
a 1 2 3 4 s 
ratings 
Second pass: handle decreasing ratings 
Iterate through the ratings array in reverse and, for each child, check if they have a higher rating 
than their right-side neighbor (if ratings [ i] > ratings [ i, + 1 ]). Start at i'ndex 4 since the 
child at index 5 (the last child) doesn't have a right-side neighbor. 
• If a child's rating is higher than their right-side neighbor's rating, make sure they have one more 
candy than that neighbor. INote that because we already did one pass through the candies 
array, they might already have more candies than their right-side neighbor, in which case the 
current amount of candy they have is sufficient. 
• Otherwise, continue to the next child's rating. 
We can see how this process updates the candy distribution below: 
~ 
3 
2 
candies 
1 
e 
[ 4 3 2 4 s > 1 ] 
e 1 2 3 4 5 
ratings 
Candies I 367 
3 
~ 2 
candi es 
I 
1 
e 
[ 4 3 2 4 < s 1 ] 
8 l 2 3 4 5 
ratings 
3 
2 
p candies 
1 
e 
[ 4 3 2 < 4 s 1 ] 
8 1 2 3 4 5 
ratings 
3 
cp 
2 
candies 
1 
e 
[ 4 3 > 2 4 s 1 1 e 1 2 3 4 5 
ratings 
p 
3 
2 
candies 
1 
e 
[ 4 > 3 2 4 5 1 ) 8 1 2 3 4 s 
rating s 
At the end of the second pass. each child should have the correct number of candies. Now, we just 
need to return the sum of all the candies in the candies array. 
368 I Chapter 16. Greedy 
The solution we came up with is a greedy solution because it satisfies the greedy choice property: 
we make a locally optimal choice for the current child by only considering the ratings of their 
immediate neighbors, without worrying about the ratings of other children. 
How can we be sure this strategy works? Over our two passes, we ensure both the left~side and 
right-side neighbors of each child are considered when distributing candies. This guarantees that 
the solution meets the problem's requirements. 
Implementation 
def candies(ratings: List[int]) -> int: 
n = len(ratings) 
# Ensure each child starts with 1 candy. 
candies= [1] • n 
# First pass: for each child, ensure the child has more candies 
# than t heir left-side neighbor if the current child's rating is 
# higher. 
for i in range(l, n): 
if ratings[i] > ratings[i - 1): 
candies[i] = candies[! - l] + 1 
# Second pass: for each child, ensure the child has more candies 
# than their righ t-side neighbor if the current chi ld 's rating is 
# higher. 
for i in range(n - 2, -1, -1): 
if ratings[i] >ratings[!+ 1] : 
H If the current child already has more candies than their 
# right-side neighbor, keep the higher amount. 
cand ies [i] = max(candies[i], candies[!+ 1] + 1) 
return sum(candies) 
Complexity Analysis 
nme complexity: The time complexity of candies is O(n) because we perform two passe.s over the 
nums array. 
Space complexity: The space complexity is O(n) due to the space taken up by the candies array. 
Candies I 369 
370 I Chapter 16. Greedy 
m 
Sort and Search 
Introduction to Sort and Search 
When sorting and searching items in data structures, efficiency ls key. This chapter covers common 
sorting methods and their roles in efficient searching. 
First, we present a comparison of the time and space complexities for various sorting algorithms. 
Below, n denotes the number of elements in the data structure: 
Algorithm 
Time complexity - - -- Space complexity 
6est case Average case Worst case 
-
Insertion sort I O(n) O(n2) O(n2) 0(1) 
-.---
Selection sort 
J 
O(n2) O(n2) O(n2) 0(1) I 
Bubble sort O(n) O(n2) O(n2) 0(1) 
Merge sort O(n log(n)) O(nlog(n)) O(nlog(n)) O(n) 
Quicksort O(n log(n)) O(nlog(n)) O(n2) O(log(n)) (average) 
O{n) (worst) 
Heapsort O(n log(n)) O(n log(n)) O(nlog(n)) 0(1) 
Counting sort
1 O(n + k) O(n +k) O(n + k) O(n + k) 
Bucket sort2 O(n + k) O(n + k) O(n2) O(n + k) 
Radix sort' O(d · (n + k)) O(d · (n + k)) \ O(d • (n + k)) O(n + k) 
This chapter focuses on merge sort, quicksort, and counting sort There is additional information 
on the other algorithms in the references below, as well as a tool for visualizing how these algo­
rithms work. 
Fundamental concepts for sorting algorithms 
1 In counting sort, k represents the range of the values in the input array. 
2 In bucket sort, k represents the number of buckets used. 
' In radix sort, k represents the range of the inputs and d represents the number of digits In the maximum element. 
I 371 
Here's a list of fundamental attribut es of sorting algorithm s you should be familiar with : 
• Stability : A sorting algorithm is considered stable if it preserves the relative order of equal, element s in the sorted outpu t. If two elements have equ al values. their order in the sorted output is the same as in the input . 
• In-place sorting: An in-place sorting algorithm tran sfo rms the input using a constant amount of extra storag e space. It invol ves sortin g the elem ents within the original aata structure. 
• Comparison-based sorting : Compari son-based sorting algorithm s sort elements by comparing them pairwise . These algorithms typi cally have a lower bound of O(n log(n)). whereas non­comparison-b ased sortin8 algorithms can achi eve linear tim e compl exity. but require specific assumptions about the input data . 
These concepts are ref erenced throughout the proble ms in thi s chapter. 
Real-world Example 
Sorting products by category: When users search for produ cts. the platform often sorts the results based on various criteria such as lowest to highest price , highe ,st to lowe st r.:1ti111g, or even relevance to the search query . Effici ent sortin g algorithm s ensure large data sets of products can be quickly arranged according to user preferences. 
Chapter Outline 
( Sort and Search ) 
• ' . . --. ----. --.... -.. ---. --.. ---·--. --... --.. ---------.. -..... . . . . V ~ 
,' - " ,- ---- -- ----- ----- , • • I Sort 
- Sort Linked list 
- Sort Array 
• Search • I I 
, - K1" Largest Integer • 
I I 
, __ ___ _______ _____ , 
- Dutch National R.ag (LU)NUS POF) ' . --------------------------' 
References 
(1) Insertion sort: https:/ /en.wikipedia.org/ wiki/ lnserti on_sort 
[2] Selection sort http s:/ /en.wikipedia~org/ wiki/Selection_sort 
[3) Bubble sort: https:/ / en.wikipedia.org/wiki / Bubble_sort 
[4] Heapsort: https:/ /en.wlkipedia.org/wiki / Heapsort 
[SJ Bucket sort: https:/ / en.w ikipedia.org/ wiki / Bucket _sort 
[6] Radix sort https ://en.wikipedia.org/wil<l/ Radix_sort 
[7] Visualize sorting algorithm s: https: //www.toptal. com/ developer s/sorting -algorithms 
372 I Chapter 17. Sort and Search 
► 
Sort Linked List 
Given the head of a singly link:eq list, sort the linked list in ascending order. 
E)(ample~ 
Intuition 
Let's start by finding a sorting algorithm that allows us to sort a linked list. 
Choosing a sorting algorithm 
We're tasked with sorting a linked list. not an array. This distinction is erucial because algorithms 
likequicksort rely on random access through indexing, which linked lists don't support . Merge sort 
is a great O(n log(n)) time option, where n denotes the length of the linked list, because it does not 
require random access and works well with linked lists, as we'll see in this explanation. 
Merge sort 
The merge sort algorithm uses a divide and conquer strategy. At a high level. it can be broken down 
into three steps: 
1. Split the linked list into two halves: 
2. Recursively sort both halves: 
merge_sort( ~~© ) 
L~~© 
merge_sort( ~@) 
L~0 
3. Merge the halves back together in -a sorted manner to form a single sorted list: 
Sort Linked List I 373 
We can see what the entire process looks like in the diagram below: 
This is what this process looks like as pseudocode: 
def merge_sort(head): 
# Split th e linked list int o two halves . second_head = split_list(head) 
# Recursiv el y sort both halves . 
first_half_sorted = merge_sort(head) 
second_half_sorted = merge_sort(second_head) 
H Merge th e sorted s ublist s. 
return merge(first_half_sorted, second_half_sorted) 
Let's discuss in more detail how to split a linked list. and how to merge two sorted linked lists. 
Splitting the linked list in half 
To split a linked list in half, we need access to its middle node because the node next to the middle 
374 I Chapter 17. Sort and Search 
p 
node can represent the l:leaci of the second linked list~ 
[ mf d ] mid ;ext 
~©---+~0 
-first hal-f second half 
We can retrieve the middle no.de usi'1g tt,e fast an'd s1,o~ pointer technique, as described in the 
L(nked Ust Midpoint problem : 
C¥J ~ ,---------------------. 
~~~ ,-, 1 : _ !~! ·_"~~-~•-~~l! -~_!>~':_a~_: '--- ~ ___ .,,,,. --·--
'St!COnd_hec1d 
.-- - - - - -- - - -- - -- - - - -, 
1 second head • slow. next , . - . . ----- --- ----- -----
Then, we just need to disconnect the two halves oy setting slow. next t:o null : 
-CD 
--,- - ---- - --- ... I I 
1 slow. ne-xt = null 1 
I _ I 
------ -------
Note that when the 1linked list is of even length, there are two middle nodes. We want ~he smow 
pointer to stop at the first middle node so we can get the head of the second half niore eas­
ily. As mentioned in Linked List Midpoint. we can achieve this by stopping the fast pointer when 
fast . next. next is null : 
.- - I 
I fast:. next. next_ m= null -+ br:-eak. I 
l I 
----~-------------------
I I 
• second head • slow. next 1 
I - J 
----- --------- ----
Merging two .sorted linked lists 
First, let's consider merging two linked lists. ·each containing a single node, meaning they're both 
inh~rently sorted. We rnerge them by pladng the smaller node first. followed by the other node: 
Sort Linked List I 375 
jP 
With that established. how would we merge two longer linked lists? To do this, we can set two pointers, one at the start of each linked list. then perform the following steps: 
1. Compare the nodes at each pointer and add the node with the smc1ller value to the merged 
linked list . 
2. Advance the pointer at that node with the smaller value to the next node in Its linked list. 
3. Repeat the above two steps until we can no longer advance either pointer. 
Before discussing the final step. observe how these steps are applied to the following two sorted linked lists. We can use a dummy node to point to the head of the merged linked list: 
,-- - --- - - - - - - - - - - -- - -- - - - --- - - --- -- ---, , 11. val > 12. val --+ add node 12 to the merged list , 1 
--+ 12 • 12.ne>et 1 
------------------------------- ------
.... -- -- ---- - - - - - - -- -- - - - - - - - - -- - - --- - - ---, , 11. val < 12. val ---+ add node 11 to the merged list , 1 
---+ 11 • 11.next 1 
---------- ----------- ----------- ----~ 
. -- --- - t 
, 11. val < U. val --+ add node 11 to the merged list , 
: --+ l.1 = 11.next : ------- ----------------- ----- -- ------~ 1.,__~ 
I -- - -------------- ----- - -, 
1 11. val < 12. val --+ add node 11 to the merged list 1 
1 
--+ 11 .. 11.next 1 
I I 
-------- ---------~ --~----- ------ -----
If one of the linked lists has been entirely added to the merged list, we can just add the rest of the 
other linked list to the merged linked list : 
376 I Chapter 17. Sort and Search 
,--------- ------------ -- ---- ---- ------
1 11 •• null -. add the r.est o-f the second list to ; 
I the merged list. 1 
- - ------- - - -- - - ---- - --~ - - --- -- - - - ---- --- -.. • 
Implementation 
d·ef sort_linked_list(head: L:i.stNod.e) -> UstNode: 
# If the linked list is empty Qr has only gne ,1ement, it's already 
# sorted. 
if not head or not head.next: 
return head 
# Split the linked list into halves usjng the fgst antt slow pointer 
II technique. 
second_head = ~plit_list(h~ad) 
# Recursively sort both halKI~. 
first_ lhal f _sorted = sor.t_Hnked_list(heao) 
second_ha 1 f _sorted = so rt_linke.d_H _st ( second_head) 
~ Herge the sorted sublists . 
return merge(first_half_sorted, second_nalf_sorted) 
def split_list(head: ListNode) -> ListNode: 
slow= fast~ head 
while fast.next and fast.next.ne~t: 
slow= slow.next 
fast= fast.next.next 
~econd_head = slow.next 
S,low. next = None 
return second_~ead 
def merge(,11: ListNode, 12: ListNod ,e) -> L.istNode: 
dummy= ListNode(0) 
If This pointer 1vi t l be used to append nodes to the tail of the 
# menged linked list. 
tail= dummy 
# Continually append the node with the small~r value from each 
# linked list to the mergea lin~ed list until one of the linked 
# lists has no more nodes to merge. 
while 11 and 12: 
if 11.val < 12.val: 
tail. next = 11 
11 = 11.next 
else: 
tail. n·ext = 12 
12 = 12.next 
tail= tail.next 
II One of the two linked lists could still nave nodes remaining. 
Sort Linked List I 377 
-
# Attach those nodes to the end of the merged linked list. 
tail.next= 11 or 12 
retur .n dummy. next 
Complexity Analysis 
Time complexity: The time complexity of sort_linked_list is O(n log(n)) because it uses merge 
sort. Here's the breakdown: 
• The linked list is recursive1y split until each sublist contains onL'y one node. This splitting pro­
cess happens about logi(n) times because each split reduces the size of the linked lis•t by half. 
• At each level, we merge the split linked lists. Merging all elements at one level takes aboutn 
operations. 
• Since there are log2(n) levels of splitting and merging, and there are n operations at each level.1 
the time complexity is O(n log(n)). 
Space oomplexity: The space complexity is O(tog(n)) due to the reCUr-$,ive call sta.ck. which can 
gr,ow up to lo.g2(n) in height. 
Stable Sorting 
Merge sort is a stable sorting algorithm. This is important in scenarios where the original order of 
equal elements must be preserved. For example, if we are sorting a list of nodes that share the 
same value, but have an additional attribute storing the ti me they were created, then it's impo~~t 
for the relative order of these nodes to stay the same. Stability can be important for database 
systems; for instance, where stable sorting is required to maintain data integrity and consistency 
across multiple operations. 
378 I Chapter 17. Sort and Search 
► 
Sort Array 
Given an integer array, sort it in ascending order. 
Example: 
I 
Input: nums .. (6, 8, 4, 2, 7, 3, 1, 5] 
Output: (1, 2, 3, 4, s, 6, 7, BJ 
Intuition 
This problem is quite open-ended because there are many sorting algorithms we could use to sort 
an array, each with its own pros and cons. In this explanation, we focus on the quicksort algorithm. 
which runs in O(n log(n)) time on average, where n denotes the length of the array. 
Qulcksort 
conceptually, the goal of quicksort is to sort the array by placing each number In its sorted position 
one at a time. To correct:ly position a number, we move all numbers smaller than Et to its left, and 
all numbers larger than It to its right. At each step, we call this number the pivol We discuss how 
a pivot is selected later in the explanation. 
p'ivot 
[ 6 8 4 2 7 3 1 ~] 
l 
c cc:2:S]:Z!) m \L-=-~-~ _z; 1 
less than 5 l greater than 5 
in the correct position 
This process is called partitioning because we're dividing the array into two parts around the pivot 
1. The left part with elements smaller than the pivot 
2. The right part with elements larger than the pivot. 
Note that neither the left nor the right part of the pivot value need to be sorted. All that matters 
is that the pivot is in the correct position. 
After partitioning, we just need to sort the left and right parts. We can do this by recursively calling 
quicksort on both of them. This makes quicksort a divide and conquer strategy. The pseudocode 
for this is provided below: 
def qu ic ksort { nums, left, right) : 
# Partition the array and obtain the index of the pivot. 
pivot_index = partition(nums, left, right) 
# Sort the left and right parts. 
quicksort{nums, left, pivot_index - 1) 
quicksort(nums, pivot_index + 1, right) 
Let's discuss the partitioning process in more detail. 
Sort Array I 379 
► 
Partitioning 
There are two primary steps to partitioning : 
1. Selecting the pivot. 
2. Rearranging the elements so elements smaller than the pivot are on its left, and e·lements larger than the pivot are on its right. 
Selecting the pivot 
We can actually choose any number as the pivot. The method of selecting a pivot can be optimized, 
wt'iich is discussed later, but for simplicity. we can choose the rightmost number as the pivot 
pivot 
1 (fil ] [ 6 8 4 2 7 3 
e 1 2 3 4 s 6 7 
Rearranging elements around the pivot 
Let's see if we can do this in linear time without using extra space. 
If we can ensure all numbers less than the pivot are placed to the left, then numbers greater than or equal to the pfvot will consequently be placed to the right. This can be done using two pointers: 
• One pointer at the left of the array (lo) to positio n the numbers less than the pivot. 
• One pointer to iterate through the array (i), 1·ooking for numbers less than the pivot. 
The main idea here is that whenever we encounter a number less than the pivot, swap it with nums{lo]. 
Let's look at the example below to understand how this works. First. keep advancing i until we find a number less than the pivot 
~p pivot ------- -- ----I I 
[ 6 8 4 2 7 3 l ru] 
, nums[i] >pivot , 
• -¼ continue I 0 1 2 3 4 5 6 7 • I 
-- --------- --
~,-,~ pivot I I 
[ 6. "'a 4 2 7 3 1 [i) ] 
1 nums[i] > pivot , 
I continue I 0 1 2 3 4 5 6 7 I 
------- -- ----
~ ,._P pivot 
[ 6 s· ;J4 2 7 3 1 ru] 
0 1 2 3 
' 
5 6 1 
Once a number less than the pivot is found , move it to the left by swapping it with nums (lo]. Then, 
increment lo so it points to where the next numb er less than the pivot should be placed: 
~ ~ --------- ------------~ 
pivot : nums(i] < pivot 1 
1 > swap(nums[i], nums[lo]) 1 [ 6 8 4 2 7 3 1 ru1 I ____.10 ♦: 1 I 0 1 2 3 4 5 6 7 ---------- - ---- ----- --
380 I Chapter 17. Sort and Search 
~ p pivot 
[ 4 8 6 2 7 3 1 [[)] 
e 1 2 3 4 s 6 7 
~ swapped 
.--:!P p pivot 
[ 4 8 6 2 7 3 1 m] 
11 l 2 3 4 s 6 7 
Continue this process until all numbers less than the pivot are on the left of the array: 
~ pivot 
[ 4 2 3 1 8 6 7 ~] 
a 1 2 3 4 s 6 7 
The last step is to move the pivot to the correct position by swapping the pivot with nums [lo]: 
pivot 
(4 2 3 1 (I) 6 7 8] 
9 l 2 3 4 S 6 7 
~ swapped 
Implementation 
def sort_array(nums : List[int]) -> List[int]: 
quicksort(nums, 0, len(nums) - 1) 
return nums 
def quicksort(nums: List[int], left: int, right: int) -> None: 
# Base case: if the subarray has 0 or 1 element, it ' s already 
# sorted. 
if left>= right: 
return 
# Partition the array and retrieve the pivot index. 
pivot_index = partition(nums, left, right) 
# Call quicksort on the left and right parts to recursively sort 
# them. 
quicksort(nums, left, pivot_index - 1) 
quicksort(nums, pivot_index + 1, right) 
def partition(nums: List[int], left: int, right: int) -> int : 
pivot= nums[right] 
lo::: left 
# Move all numbers less than the pivot to th e left, which 
# consequently positions all numbers greater than or equal to the 
II pivot to the right. 
Sort Array I 381 
for i in range(left , right): 
if nums[i) < pivot : 
nums[lo], nums[i] = nums[i), nums[lo] 
lo+= 1 
II Afte r partitioning , ' lo ' win be positioned where the pivot should 
II be . So, swap the pivot number with the number at the 'to• pointer , nums(lo], numsl[right] = nums[right]. nums[lo] 
return lo 
Complexity Analysis 
Time complexity: The time complexity of sort_a rray can be analyzed in terms of the average and 
worst cases: 
• Average case: O(n log(n)) . In the average case, quicksort effectively divides the arraY into two roughly equal parts after each partition , leading to a recursive tree with a depth of_ ap· proximately log2(n). For each of these levels, we perform a partition which takes O(n) t1me, resulting in a total time complexity of O(n log(n)) . 
• Worst case: O(n2) . The worst-case scenario occurs when the pivot selection consistently re­
sults in extremely unbalanced partitions , such as when the smallest or largest element is always chosen as a pivot, which is explained in more detail in the optimization . Uneven partitioning can result in a recursive depth as deep as n. For each of these n levels of recursion, we perform 
a partition which takes O(n) time, resulting in a total time complexity of O(n 2). 
Space complexity: The space complexity can also be analyzed in terms of the average and worst cases: 
• Average case: O(log(n)). In the average case, the depth of the recursive call stack is approxl· 
mately log2(n). 
• Wo~ case: O(n). In the worst case, the depth of the recursive call stack can be as deep as n. 
Optimization 
As mentioned in the above complexity analysis, it's possible for a worst-case time complexity of O(n2) to occur. Let's dive into when this can happen. Consider t.he following array, which ls already sorted: 
[ 1 2 3 4 5 ] 
If we perform quicksort on this array, we choose the rightmost element as the pivot and partition 
the other elements around this pivot. However. since this pivot is the largest element , there will be n - 1 elements less than the pivot and O elements greater than or equal to it: 
[ 1 2 3 
left part 
4 
right part 
This creates quite an uneven partition . When we call quicksort on the left part, the same imbalance 
will occur. but with a left part consisting of n - 2 elements: 
pi vot 
0 lno 
[ 1 2 3 
left par t right part 
382 I Chapter 17. Sort and Search 
► 
Continuing thi$ until the quicksort process is complete results in a recursion depth of n. 
An unevM partition occurs when we clioose an extreme pivot one that's larger or smaller than 
~ost other elements. Consistently picking a11 extreme pivot can occur when the array is sorted in 
increasing or decrea ,sing order, or when there are many duplicates in the artay. 
To reduce the likelihood of choosing an extreme pivot, we can modify quicksort to choose a random 
pivot instead . There still rem.ains a small ~hance of consistently picking an extreme pivot, but 
this outcome is no longer dependent on the order of the input array. A more detailed answer is 
discussed in a reference below [2). 
We tan integrate this change into our current solution by randomly selecting an index and swapping 
its element with the rightmost element, before performing the partition . This way. we don 't have 
to modify the partition function , as it uses the rightmost elem~nt 
def quicksort_optimized(nums: List[int)~ left: int, right : int) -> None: 
if left >= right : 
return 
II Choose a pivot at a random inde.x. 
random_inde x "' random. randint(left, right) 
11 Swap the rando mly chosen pivot with th·e r'i'ghtmost e lement to 
# position th e pi vdt at the rightmost iDdex . 
nums ( random_index], nums [right] = nums [right], ,nums [ random_index] 
pivot_index = partition(nums, left , right) 
qui cksort_optimize dl(nums, l ,eft, pivot_illldex - 1) 
quicksort_optimized(nums, pivot_index + 1, right) 
Interview Follo·w-Up 
Let's-say the interviewer introduces the following constraints to the initial sorting problem : 
• The input array does not contain negative values. 
• All values in the input array are less than or equal to 103• 
Does our approach to the problem change, and should we still use quicksort? Considering that all 
values in our array now fall within the limited range o,f [O, 103], a counting sort approach becomes 
appropriate. 
Counting sort 
Counting sort is a non-comparison-b ased sorting algorithm that works by counting the number 
of occurrence,s of each element in the array , then using these counts to place e,ach element in its 
correct sorted position : 
nums = [ 2 1 0 8 2 4 2 ] 
counts= [ 2 1 3 0 1] a 1 2 3 4 
17 J ~~ 
res= [ 0 0 1 2 2 2 4 ] 
We can do this in two steps: 
Sort Array I 383 
• Count occurrences: create a counts array, where each of its indexes represents an element from the original array. Increment the value at each index based on how many times the corresponding element appears in the original array. 
• Build sorted array (res): iterate through each index of the counts array and add that index (i} to the sorted array as many times as its value (counts[i]) indicates. 
Counting sort is efficient here because we know the largest possible number in the array is at most 103, which means our counts array will have a maximum size of 103 + 1. However, if this problem constraint is not specified and the maximum value in the array may be very large, then a counting sort solution might not be appropr iate, due to the potentially large size of the counts array. 
Implementation 
Note that there's another common method for implementing counting sort. which is detailed in the reference provided [1]. 
def sort_array _counting_sort(nums: List[int]) -> List[int]: if not nums: 
return [] 
res=[] 
# Count occ urren ces of each element in 'nums '. counts• [0] • {max(nums) + 1) 
for num in nums: 
counts[num] += 1 
# Build the s or ted ar ray by appending each index 'i' to it a total # of 'count s [i] ' times. 
for i~ count in enumerate(counts): 
re s. extend([i] * count) 
return res 
Complexity Analysis 
Time complexity: The time complexity of sort_array_counting_sort isO(n+k), wherekdenotes the max.imum value of nums. This is because it takes O(n) time to count the occurrences of each element and O(k) time to build the sorted array. 
Space complexity: The space complexity is O(n + k), since the res array occupies O(n) space, and the counts array takes up O(k) space. Note that res is considered in the space complexity, as counting sort is not an in-place sorting algorithm requiring an additional array to store the sorted result 
Interview Tip 
,---------- ------------ ------ -- ------ -------- ---------- ------------, I 
I 
-◊ • Tip: Quicksort is usefuJ for in-place sorting. 
1 While quicksort isn't a stable sorting algorithm, it is an in-place sorting algorithm, meaning it requires less additional space compared to an algorithm such as merge sort, which takesO(n) space when used to sort an array. , ~ 
I --------- --- ----- -------- ----- -- ------ ------ ---- --- --------- ------' 
384 I Chapter 17. Sort and Search 
References 
[1] Counting sort; https :/ /en.wikipedia.org/wiki / Countlng_sort 
12) What is the advantage of Randomized Quicksort?: https ://cs.stackexchange.comt questions 
/7582 /what-ls-the-advantage-of-randomized -quicksort 
Sort Array I 385 
Kth Largest Integer 
Return the kth largest integer in an array. 
Example: 
/ Input nums .. [5, 2, 4, 3, 1, 6], k • 3 
I Output : 4 
Constraints: 
• The array contains no duplicates. 
• The array contains at least one element. 
• 1 ~ k ~ n, where n denotes the length of the array. 
Intuition - Min-Heap 
A straightforward solution to this problem is to sort the array in reverse order and return the num­ber at the (k - t)th index: 
k = 3 
[ S 2 
e 1 
4 
2 
3 
3 
1 
4 
6 ] sort [ 6 s e 
kth 
largest 
J, 
5 ~-- 3 2 
1 2 3 4 
1 ] 
5 
This solution takes O(n log(n)) time, but as we only need the kth largest integer, sorting all the elements in the input array might not be necessary. Let's explore some solutions which take this into account 
An interesting thing to realize is that if we know what the top k largest integers are, we'd know that the smallest of these wourd be the kth largest integer: 
[ ~ ~ 3 p 1 
top k largest: [ 5 14 6 ] 
+ min 
This leads to the idea that instead of sorting the entire array, we can keep track of the top k largest integers in the array. Is there a way to maintain the top k largest integers . while having access to the smallest of these integers? 
A min-heap seems like it should work well for this purpose because it provides efficient access to the smallest element. Let's explore how to use it to maintain the top k integers in the array. 
Consider the below example with k = 3. Let's begin by pushing the first k integers to the heap: 
386 I Chapter 17. Sort and Search 
p IT) 
[ 5 2 4 3 l 6 ] 
0 e 1 2 3 4 s 
min_heap 
p IT) 
[ 5 2 4 3 1 6 ] 
0 
& 1 2 3 4 5 
min_heap 
p CD 
( 5 2 4 3 1 6 ] 
fJ e l 2 3 4 5 
min_heap 
We shouldn't immediately push the next element, 3, in the heap because the heap already contains 
k integers. This gives us a choice: 
• Skip 3, or: 
• Remove an integer from the heap and push 3 in. 
The smallest integer in the heap is 2. Integer 3 is more likely to belong in the top k integers than 2 
is, so let's pop 2 from the heap and push 3 in: 
~ 
[524316] 
& 1 2 3 4 5 
ffi 
fJ 
I - , 
, nums[i] > min_heap.top , 
I 2 I 
I -+pop I 
: -+push nUJDs[i ] 
·-- ------ ---------min_heap 
(I) 
Q 
min_heap 
The next integer is 1, which is smaller than the smallest integer in the heap. So, we know it's not 
among the top k integers: 
p CD ------- ----- ------
fJ 
I I 
[ s 2 4 3 1 6 ] , nums[i] < min_heap.top , 
1 ~ continue 
I 
e 1 2 3 4 s I I 
-------------- ---· 
min_heap 
~ l..lrgest Integer I 387 
The final integer is 6. It's larger than the smallest integer in the heap. So. let's pop off the top of 
the heap and push in 6: 
q1 [ -3--) 
[ 5 2 4 3 1 6 ] 
0 
e 1 2 3 4 5 
min_heap 
---------- -------~ I \ 
: nums [ 1] > iain_heap. top : 
I --+pOp 3 I 
:_ --+push _nums[i] _____ : 
w 
Q 
min_heap 
At this point. the k integers in the heap represent the top k largest integers from the array, with the smallest of these integers located at the top of the heap. This smallest value is the kth largest 
Integer in the entire array, so we can just return this integer from the top of the heap: 
ffi--+ return min_heap . top 
Q 
min_heap 
Implementation - Min-Heap 
def kth_largest_integer_min_heap(nums: List[int], k: int) -> int: min_heap = [] 
heapq. heapify(min_heap) 
for num in nums: 
# Ensure the heap has at least ' k' integers . 
if len(min_heap) < k: 
heapq.heappush(min_heap, num) 
II If 'num' is greater than the smalle s t integer in the heap, pop 
II off this smallest integer from the heap and push in 'num'. 
elif num > min_heap[0]: 
heapq.heappop(min_heap) 
heapq.heappush(min_heap , num) 
return min_heap[0] 
Complexity Analy$iS 
Time complexity: The time complexity of kth_largest_integer _min_heap is O(n log(k)) because for each integer, we perform at most one push and pop operation on the min-heap, which has a size no larger thank . Each heap operation takes O(log(k)) time. 
Space complexity: The space complexity is O(k) because the heap can grow to a size of k. 
388 I Chapter 17. Sort and Search 
Intuition - Ouickselect 
The previous appro~ch invol~ed keeping track of the k largest integers to identify the kth largest 
integer. This effectively required us to keep these k values partially sorted through the ose of a 
heap. Sut what if there's a way to position only the k1h largest value In its expected sorted position, 
without sorting the other numbers? 
sort the whole array: 
[ 1 2 3 4: 5 6 ] O(nlog(n)) 
0 l 2 3 4 S 
sort the k largest integers: 
[ 5 
e 
2 4 
l 2 
3 
3 
l 
A 
6 ] ~-~ [ • • • 4 ~ 5 6 ] O(nlog(k)) 
5 812345 
only position the k'-" largest 
integer in its sorted index: 
[ • • ,4 . • • ] (faster?) 
8 l 2 3 4 S 
Qulckselect can be used to achieve this. 
Quickselect is an algorithm that leverages the partition step of quicksort, which positions a value 
In its sorted position. Quickselect is generally used to find the kth smallest element, whereas. in 
this problem, we're asked to find the kth larsest element To utilize quickselect for this purpose, 
we can instead find the (n - k)th smallest integer, which is equivalent to finding the kth largest 
element: 
k
th large st == (n - ki" smallest 
[ 2 1 1 4 5 6 ] [ 5 2 4 3 1 6 ] quickselect(n - k) 
e 1 2 3 4 s 8 l 2 3 4 S 
indextn - k 
Now, let's dive into how quickselect works. To understand quickselect, we recommend you study 
the quicksort solution provided in the Sort Array problem. 
Quickselect works identically to quicksort in that we: 
1. Choose a pivot 
2. Partition the array into two parts by moving elements around the pivot so that: 
• Numbers less than the pivot are moved to its left. 
• Numbers g.reater than the pivot are moved to its night. 
The primary difference between these two algorithms lies in the recurs.ion step: 
• In quicksort, we recursively process both the left and right parts. 
• In quickselect, we only need to recursively process one of these parts. 
Let's explore why only one part is chosen. 
Deciding which part of a partition to process 
Suppose we pick a random number as a pivot. After performing a partition, this pivot will be posi­
tioned correctly. From here, there are three possibilities for the position of the (n - k)th smallest 
Integer: 
1(111 largest Integer I 389 
• If the pivot is positioned before index n - k, it means the ( n - k) th smallest integer must be somewhere to the right of the pivot. So, perform quickselect on the right part: 
if pivot_index < n - k: 
pivot 
[·8· ·] 
1ndex1n - k 
-- - - - - -- - -- - ---- - - - - - - - - -... -- --, : perform quickselect on the right part ; '- --- - ---- - - - - - - - - - - - --- - - - ---
• If the pivot is positioned after index n - k, perform quickselect on the left part: 
if pivot_index > n - k: 
pivot 
[ . . [:]] 
1ndex1n - k 
-- - -- - -- - - - - - -- - - - - -- - - - - - -, : perform quickselect on the left part 1 
---------- --- --------------
• If the pivot is positioned exactly at index n - k, the pivot itself is the (n - k) th smallest in­
teger. So, we just return the pivot: 
if pivot_index == n - k: 
[ . 
pivot 
. [:] . ] 
1ndex1n - k 
,- -- - --------- - -, 
1 return nums[pivot_index] 1 
----- ------- ------
Implementation - Ouickselect 
Note that the partition function in this implementation is identical to the partition function in Sort Array. Also, this implementation selects a random pivot, as per the optimization discussed in Sort 
Array. 
def kth_largest_integer_quickselect(nums: List[int], k: int) - > int: return quickselect(nums, 0, len(nums) - 1, k) 
def quickselect(nums : List[int], left: int, right: int, I<: int) -> None: 
n = len(nums) 
if left>= right: 
return nums[left] 
random_index = random. randint(left, right) 
nums[random_inde x], nums[right] = nums[right], nums[random_index] 
pivot _index = partition(nums, left, right) 
# If the pivot comes before ' n - k', the ('n - k') th smallest 
# integer is somewhere to its right . Perform quickselect on the 
# right part . 
if pivot_index < n - k: 
return quickselect(nums, pivot_index + 1, right, k) 
fl If the pivot comes after 'n - k ', the ( 'n - k ') th smallest integer 
# is somewhere to its left. Perform quic kselect on the left part. elif pivot _index > n - k: 
return quickselect(nums, left, pivot_index - 1, k) 
# If the pivot is at inde x 'n - k', it 's th e ('n - k')th smallest 
# integer. 
390 I Chapter 17. Sort and Search 
p 
else: 
return nums[pivot_index] 
def partition(nums : List[int], left : int , right: int) -> int: 
pivot~ nums[right] 
10 = left 
for i in range(left~ right): 
if nums[i] < pivot: 
nums[lo], nums[i) = nums[i], nums[lo) 
lo+= 1 
nums(lo], nums[right) = nums[right] , nums[lo] 
ret1urn lo 
complexity Analysis 
Time complexity: The time complexity of kth_largest_integer _quickselect can be analyzed 
in terms of the average and worst cases: 
• Average case: O(n). In the average case, quickselect partitions the array and reduces the 
problem size by approximately half each time by performing a recursive call on only one part 
of each partition. A linear partition is performed during each of these recursive calls. This 
results in a total time comp lexity of O(n) + 0( p + 0( ~) + ... until the base case of quickselect 
is reached. This can be simplified to an O(n) time complexity. 
• Worst case: O(n2) . The worst-case scenario occurs when the pivot selection consistently re­
sults in extremely unbalanced partitions . This can result in the problem size only being reduced 
by one element after each partition, leading to a total time complexity of O(n) + O(n - 1) + 
O(n - 2) + ... , which can be simplified t:o an O(n2) time complexity. 
Space complexity: The space complexity can also be analyzed in terms of the average and worst 
cases: 
• Average Case: O(log(n)) . In the average case, the depth of the recursive call stack is approxi­
mately logi{n). 
• Worst Case: O(n). In the worst case , the depth of the recursive call stack can be as deep as n. 
Kth Largest Integer I 391 
392 I Chapter 17. Sort and Search 
m 
Bit Manipulation 
Introduction to Bit Manipulation 
Bit manipulation is a technique used in programming to perform operations at the bit level, which 
can often lead to more efficient and faster algorithms. 
When is bit manipulation useful? 
Bit manipulation allows us to work directly with the binary representation of numbers, making 
certain operations more efficient. Common tasks such as setting, clearing, toggling, and checking 
bits can be performed quickly using bitwise operators. 
For example, one of the most common space optimization techniques involves using an unsigned 
32-bit integer to represent a set of boolean values, where each bit in the integer corresponds to 
a different boolean value. This allows us to store and manipulate up to 32 states without using a 
boolean array or hash set. 
F T F F T F F T F T T 
l l l l l ! l l l l l 
0 1 0 0 1 0 0 1 0 1 1 
31 30 ' 29 7 6 5 4 3 2 1 0 
Bitwise Operators 
There are several fundamental bitwise operations, each serving a specific purpose. These are 
shown below, along with each operation's truth table: 
Exaq,le: 
NOT1001 
• 0 l l 0 
NIJ: 
a b a & b 
0 0 0 
0 1 0 
l 0 0 
1 1 1 
Exalple: 
1 0 0 1 
Atf)0 1 0 l 
• 0 0 0 l 
I 393 
OR: XOR: 
a b a I b Exaq,le: a b a "' b Exalllple: 
1 0 0 1 1 e e 1 0 e 0 e 0 0 
OR 0 1 0 1 0 1 1 NOR 0 1 e 1 0 1 1 
1 e 1 - 1 1 e 1 1 0 1 a 1 1 e e 
1 1 I 1 1 1 0 
Some useful characteristics of the XOR operator are: 
• a I\ a :s 0 
In addition, it's also important to understand the fundamental shift operators: 
• Left shift ( < < n): Shifts the bits of a number to the left by n positions, adding Os on the right This is equivalent to multiplying a number by 2". 
example: 
2 
• Right shift(» n): Shifts the bits of a number to the right by n positions, discarding bits on 
the right. This is equivalent to dividing a number by 2" (integer division). 
Using these operators, here are some useful bit manipulation techniques to be aware of: 
• Settingthei th bitofxto1: x I,. (1 « i) 
• Clearing the i th bit ofx: x &= ~(1 « i) 
• Toggling the i th bit of x (from O to 1 or 1 to 0): x "'= ( 1 « i) 
• Checking if the i th bit is set if x & ( 1 « i) I= 0, the i th bit is set 
• Checking If a number x is even or odd: if x & 1 == 0, x is even 
• Checkinglfanumberisapowerof2: if x > 0 and x & (x - 1) c= 0, xisapowerof2 
Real-world Example 
Data transmission In networks: In many network protocols, bit manipulation is used to efficiently 
encode, compress, and transmit data forfast communication. For example, IP addresses and subnet 
masks use bitwise AND operations to determine whether two devices are on the same network 
Similarly, in error detection and correction algorithms like checksums or parity bits, bit manip.ulation 
promotes data integrity during transmission by identifying and correcting errors in the binary data. 
394 I Chapter 18. Bit Manipulation 
p 
chapter Outline 
( Bit Hanipu~ation) 
·------·--··----------·- ! _________________ _ . . . 
:: ~~~ ~~~~ ~ -'~~~: J I i:: ~;~{;:: 
* , - -- - - - - - -- -- - - - -.. 
I I 
I flasks I 
I I 
, - swap Odd and Even Bits , 
I I "---- ________________ , 
To best grasp the fundamentals of bit manipulation, this chapter explores a variety of problems that 
tilize a range of complex bit manipulation techniques, as well as how to identify the appropriate 
~itwise operator based on specific requirements. 
Introduction to Bit Manipulation I 39 S 
Hamming Weights of Integers 
The Hamming weight of a number is the number of set bits (1-bits) in its binary represen­
tation. Given a positive integer n, return an array where the i th element is the Hamming 
weight of integer i for all integers from O to n. 
Example: 
I 
Input: n = 7 
Output: (0, 1, 1, 2, 1, 2, 2, 3) 
Explanation: 
Number Binary representation Number of set bits 
0 ·O 0 
1 1 1 
2 ! 10 1 
3 11 2 
4 100 1 
5 101 2 
6 110 2 
7 111 3 
Intuition - Count Bits For Each Number 
The most straightforward strategy is to individually count the number of bits for each number from 
Oto n. 
Consider a number x = 25 and its binary representation: 
x = 25 (base 10) 
= 1 1 0 0 1 (base 2) 
To count the number of set bits (1s) in a number, we can check each bit and increase a count 
whenever we find a set bit. Let's see how this works. 
For starters, we can determine the least significant bit (LSB) of x by performing x & 1, which masks 
all bits of x except the LSB: if x & 1 == 1, the LSB is 1. Otherwise, it's 0. We can see this below 
for x = 25: 
1 1 0 0 1 (x) 
& 0 0 0 0 1 (1) 
0 0 0 0 1 (1) 
Now, how do we check the next bit? If we perform a bitwise right-shift operation on x, we shift all 
bits of x one position to the right. This effectively makes this next bit the new LSB: 
396 ( Chapter 18. Bit Manipulation 
1 1 0 (!., 1 » 1 
"-,. '--., ",, ",, 
0 1 1 0 00 
new lSB 
we now have a process we can repeat to count the number of set bits in a number: 
1. If x & 1 .. ~ 1, increment our count. Otherwise, don't. 
2. Right shift x. 
Continue with the two steps above until x equals 0, indicating there are no more set bits to count 
Doing this for every number from O to n provides the answer. 
Implementation - Count Bits For Each Number 
def hamming_weights_of_integers(n: int) -> List[int]: 
return [count_set_bits(x) for x in range(n + 1)) 
def count_set_bits(x: int) -> int: 
count= 0 
# count each set bit of 'x' until 'x' equals 0. 
while x > 0: 
# Increment the count if the LSB is 1. 
count+= x & 1 
# Right shift 'x' to shift the next bit to the LSB position. 
X >>= 1 
return count 
Complexity Analysis 
Time complexity: The time complexity of hamming_weights_of _integers is O(n log(n)) because 
for each integer x from O to n, counting the number of set bits takes logarithmic time, as there 
are approximately log 2 (x) bits in that number. If we assume all integers have 32 bits, the time 
complexity simplifies to just O(n), since counting the set bits for a number will take at most 32 
steps, which we do for n + 1 numbers. 
Space complexity: The space complexity is O(t) because no extra space is used except the space 
occupied by the output. 
Intuition - Dynamic Programming 
In the previous approach, it's important to note that by the time we reach integer x, we have already 
computed the result for all integers from O to x - 1. If we find a way to leverage these previous 
results, we can improve the efficiency of constructing the output array. 
It would be wise to find a way to take advantage of some optimal substructure by treating the 
results from integers O to x - 1 as potential subproblems of x. This is the beginning of a DP 
solution. Let dp [ x] represent the number of set bits in integer x. 
A predictable way to access a subproblem of dp [ x] is to right-shift x by 1, effectively removing its 
LSB. This is the subproblem dp[x » 1], and the only difference between this and dp[x] is the 
LSB which was just removed. 
Hamming Weights of lnt,ge~ I 397 
As mentioned earlier, the LSB of x can be found using x & 1. Therefore: 
• If the LSB of x is 0, there is no difference in the number of bits between x and x » 1: 
LIB 
x •@ (!) 0 0 0 , dp[x] • 2 
"" "" "\. "\. x » 1 = 0 (!) (!) 0 0 , dp[x » 1) • 2 
• If the LSB of xis 1, the difference in the number of bits between x and x » 1 is 1: 
LIB 
x =@ @ 0 0 (!), dp[x] = 3 
"\. "\. "\. "\. 
x » 1 = 0 (!} (!) 0 0 , dp(x » 1] = 2 
Therefore, we can obtain dp [ x] by using the result of dp ( x > > 1) and adding the LSB to it 
jdp(x} = dp[x >> 1] + (x & 1) 
Now, we just need to know what our base case is. 
Base case 
The simplest version of this problem is when n is 0. In this case, there are no set bits, so the number of set bits is 0. We can apply this base case by setting dp[0) to 0. 
After the base case is set, we populate the rest of the DP array by applying our formula from dp[l] to dp[n ]. The answer to the problem is then just the values in the DP array, containing the number of set bits for each number from O to n. 
Implementation - Dynamic Programming 
def hamming_weights_of_integers_dp{n: int) -> List[int]: 
# Base case: the number of set bits in e is just e. We set dp[eJ to 
# e by initializing the entire DP array toe. 
dp = [0] * (n + 1) 
for x in range(l, n + 1): 
# 'dp[x]' is obtained using the result of 'dp[x >> 1]', plus 
# the LSB of 'x'. 
dp[x] = dp[x >> 1] + (x & 1) 
return dp 
Complexity Analysis 
Time complexity: The time complexity of hamrning_weights_of _integers_dp is O(n) since we populate each element of the DP array once. 
Space complexity: The space complexity is 0(1) because no extra space is used, aside from the space taken up by the output, which is the DP array in this case. 
398 I Chapter 18. Bit Manipulation 
Lonely Integer 
Given an integer array where each number occurs twice except for one of them, find the 
unique number. 
Example: 
I 
Input: nums • (1, 3, 3, 2, 1] 
Output: 2 
Constraints: 
• nums contains at least one element. 
Intuition 
Hash map solution 
A straightforward way to solve this problem is by using a hash map. The idea is to count the occur­
rences of each element in the array. We can do this by iterating through the array and increasing 
the frequency stored in the hash map of each element encountered in the array. 
nums = [ 1 3 3 2 
~._,, ....... 
1 ] Li___iT 
nunri freq 
Once populated, we can iterate through the hash map to find the element with a frequency of 1, 
which is our lonely integer. This approach takes O(n) time, but comes at the cost of O(n) space, 
where n denotes the length of the input array. Let's see if there's a way to solve this without 
additional data structures like a hash map. 
Sorting solution 
Another way to solve this problem is to sort the array first, then look for the lonely integer by 
iterating through the array, and comparing each element with its neighbors. The lonely integer will 
be the one that doesn't have a duplicate next to it 
nums = [ 1 3 3 2 1]~[1 1 2 3 3] 
"-..,/'-..,?I 
no duplicates next to 2: 
lonely integer 
This method takes O(_n log(n)) time due to sorting, but has the benefit of not requiring any additional 
data structures (aside from any used during sorting). Is there a way we can achieve a linear time 
complexity while also maintaining constant space? 
Bit manipulation 
Away to avoid using additional space is with bit manipulation. The XOR operation in particular can 
be useful when handling duplicate integers. Recall the following two characteristics of the XOR 
operator: 
• a " a == 0 
•a"0•=a 
Lonely Integer I 399 
As we can see, when we XOR two identical numbers. the result is 0. As each number except the lonely integer appears twice in the array, if we XOR all the numbers together, all pairs of Identical numbers will cancel out to O. This isolates the lonely integer: once all duplicate elements cancel to 0, XORing O with the lonely integer gives us the lonely integer. 
This works independently of where the numbers are located in the array, as XOR follows the com· mutative and associative properties: 
• Commutative property: a ,. b •• b ,. a 
• Associative property: ( a " b) " c •2 a ,. ( b ,. c ) 
So, as long as two of the same numbers exist in the array, they will get canceled out when we XOR all the elements. An example of this is shown below: 
nums .. ( 1 3 3 2 1 ] 
XOR all elements: 1 " 3 " 3 " 2 " 1 
"' (1 I\ 1) " ( 3 " 3)" 2 
- 0 " 0 " 2 
- 2 
This allows us to identify the lonely integer in linear time without using extra space. 
Implementation 
def lonely_integer(nums: List[int]) -> int: 
res - 0 
# XOR each element of the array so that duplicate values will # cancel each other out (x,. x == e). 
for num in nums: 
res "= num 
# 'res' will store the lonely integer because it would not have # been canceled out by any duplicate. 
return res 
Complexity Analysis 
Time complexity: The time complexity of lonely_integer is O(n) because we perform a constant· time XOR operation on each element in nums. 
Space complexity: The space complexity is 0(1). 
400 I Chapter 18. Bit Manipulation 
swap Odd and Even Bits 
Given an unsigned 32-bit integer n, return an integer where all of n's even bits are swapped 
with their adjacent odd bits. 
Example 1: 
1 0 1 0 0 1 (41) ,.___.. ___.. ....___.,, 
- 0 1 0 1 1 0 (22) 
I 
Input: n • 41 
Output: 22 
Example 2: 
0 1 0 1 1 1 (23) ,.___.. ...___.,. ....___.,, 
- 1 0 1 0 1 1 ( 43) 
I 
Input: n • 23 
, Output: 43 
Intuition 
swapping even and odd bits means that each bit in an even position is swapped with the bit in the 
next odd position, and vice versa. Note that the positions start at position O, which is the position 
of the least significant bit. 
The key thing to notice is that, in order to perform the swap: 
, All bits in the even positions need to be shifted one position to the left. 
, All bits in the odd positions need to be shifted one position to the right. 
position: S 4 3 2 1 0 
1 0 1 0 0 1 
X 
0 1 
X 
0 1 
X 
1 0 
This suggests that if we had a way to extract all the even and odd-positioned bits separately, we 
could shift them accordingly and then merge them back together, so the odd-positioned bits are in 
the even positions. and vice versa. 
Swap Odd and Even Bits I 401 
1, 0 (1) 0 •0! 1 
~ 
exctract exctract 
left shift: 
even bits odd bits 
/ ""' right shift: 
0 0 0 0 0 1 •,11 0 ,_1) 0 ·01 0 
./ ./ ./ ./ ./ 
• '\. '\. ""' ""' ""' 0 0 0 0 1 e 0 .1~ Q 1' 0 0, 
0 ,1; 0 ! 1 0 
Let's start by figuring out how to obtain the even and odd bits of n. 
Obtaining all even bits 
To obtain all even bits of n, we can use a mask which has all even bit positions set to 1: 
31 30 29 28 5 4 3 2 1 0 
even_mask • 0 1 0 1 0 1 0 1 0 1 
Performing a bitwise-AND with this mask and n gives us an integer where all the bits at odd posi-
tions are set to 0, ensuring only the bits in even positions of n are preserved: 
0 0 0 0 1 0 1 0 0 1 (n) 
AND 0 1 0 1 0 1 0 1 0 1 (even_mask) 
0 0 0 0 0 0 0 0 0 1 (even_bits) 
Obtaining all odd bits 
Similarly, to obtain all the odd bits of n, we can use a mask with all odd bit positions are set to 1: 
31 30 29 28 s 4 3 2 1 0 
odd_mask • l 0 1 0 l 0 1 0 1 0 
Performing a bitwise-AND with this mask and n gives us an integer where all the bits at even 
positions are set to 0, ensuring only the bits at odd positions of n are preserved: 
0 0 0 0 1 0 1 0 0 1 (n) 
AND 1 0 1 0 1 0 1 0 1 0 (odd_mask) 
0 0 ·0 0 1 0 1 0 0 0 (odd_bits) 
Now that we've extracted all the even bits and odd bits separately, let's use them to obtain the 
result, where the bits at odd and even positions are swapped. 
Shifting and merging the bits at odd and even positions 
We can use the shift operator to shift the bits at even positions to the left once, and the bits at odd 
positions to the right once: 
402 I Chapter 18. Bit Manipulation 
0 0 0 0 ••• 0 0 0 0 0 1 «1 
./ ./ ./ ./ ./ ,/ ./ ,/ / ,/ 
.. 0000 000010 
\!l 0 {~.J 0 .. • 1) 0 • !, 0 ~ 0 » 1 
"" "\, '\, "\, "\, "\, - "\, "\, "--, "--, 
" 0 0J 0 ~0} ••• 0 (tJ 0 l.1·; 0 .0 
Then, to merge these together, we can use the bitwise-OR operator because it combines the two 
sets of bits into the final result. 
0 0 0 0 0 0 0 0 1 0 (shifted even_bits) 
OR 0 (0) 0 0) 0 ._1) 0 '.1) 0 0 (shifted odd_bits) 
0 I!) 0 0J 0 ~;) 0 '1~ 1 0, 
Now, the odd-positioned bits are in the even positions and vice versa. 
Implementation 
def swap_odd_and_even_bits(n: int) -> int: 
even_mask = 0x55555555 # IJ18181019HJ1B1819181818181810181 
odd_mask = 0xAAAAAAAA # 1018101810101810101018181818HJHJ 
even_bits = n & even_mask 
odd_bits = n & odd_mask 
# Shift the even bits to the left, the odd bits to the right, and 
# merge these shifted values together. 
return (even_bits << 1) I (odd_bits >> 1) 
Complexity Analysis 
Time complexity: The time complexity of swap_odd_and_even_bits is 0(1). 
Space complexity: The space complexity is 0( 1 ). 
Swap Odd and Even Bits I 403 
404 I Chapter 18. Bit Manipulation 
m 
Math and Geometry 
Introduction to Math and Geometry 
This chapter tackles several problems relating to important math and geometry concepts in pro­
gramming, which regularly appear in technical interviews. 
We explore subjects such as: 
• Greatest common divisor (GCD). 
• Modular arithmetic . 
• Handling floating-point precision. 
• Handling integer overflow and underflow. 
• Recognizing patterns. 
Real-world Example 
Computer graphics: In 30 rendering, geometry is used to represent objects as shapes like polygons, 
and mathematical transformations such as rotation, scaling, and translation, are applied to these 
objects to animate them, or change their perspective. Algorithms that use trigonometry, vector 
math, and matrix operations, are critical for determining how objects move, interact with light, or 
cast shadows in virtual environments. 
Chapter Outline 
( "ath and Geometry) 
• ' 
·-------------·························-···········------·· ' ' ' ❖ ~ 
,------ -------- - -- ---, 
I I 
"8th 
- Reverse 32-bit Integer 
- The Josephus Problem (BONUS PDF) 
I 
I 
I 
• Triangle Numbers (BONUS PDF) 
I I 
, ____ - - - - --- - - - - --- - - ------ _, 
,---------------------, I I 
: 6eoaetry I 
• - Spiral Traversal 
: - Kaxilllum Collinear Points 
I I , _____________________ , 
I 405 
Spiral Traversal 
Return the elements of a matrix in clockwise spiral order. 
Example: 
Output: (0, 1, 2, 3, 4, 9, 14, 19, 18, 17, 16, 15, 10, S, 6, 7, 8, 13, 
12, 11] 
Intuition 
To create the expected output for this problem, let's try simulating exactly what the problem de­
scribes and traverse the matrix in spiral order. adding each value to the output as we go. How can 
wedo this? 
Spiral traversal involves moving through the matrix in one direction until we can't go any further, 
then changing direction and continuing. Specifically, the sequence of directions is right down. left. 
and up, repeated until all elements are traversed. To achieve this, we need to determine the exact 
conditions for switching directions. 
Initially, our approach may seem simple: we start by moving right until reaching the right-most 
column of the matrix, at which point we switch directions. We can move and switch directions like 
this three times without running into any problems: 
move right until we reach 
the rightmost column: 
8 3 4 
8 0- ~1-42-43- ~4 
5 6 7 8 9 
2 10 11 12 13 14 
15 16 17 18 19 
move down until we reach 
the bottow row: 
8 1 2 3 4 
e 0 1 2 3 ~ ... 
5 6 7 8 ? 
+ 
2 10 11 12 13 14 
I 
+ 
3 15 16 17 18 19 
1110ve left until we reach 
the leftmost column: 
e 1 
e 0 1 2 3 4 
5 6 7 8 9 
2 10 11 12 13 14 
15 ◄ L-16 ◄ '-17 ◄ ... 18 ◄ -19 
However, as shown below, if we move upward until we hit the top row of the matrix, we'll return 
to where we started, adding a value from a previously visited cell to the output: 
406 I Chapter 19. Math and Geometry 
move up until we reach 
the top row: 
0 1 2 3 4 
revisited cell-+e 0 1 2 3 4 
1 s 6 7 8 9 
2 10 11 12 13 1 4 
3 15 16 17 18 1 9 
A potential solution to this is to keep track of all cells visited by using a hash set. This allows us 
to stop moving in a direction when we encounter a visited cell. While this approach is effective, it 
requires O(m • n) space, where m and n are the dimensions of the matrix. This is because we need to 
store every cell of the matrix in the hash set. Is there a way to avoid revisiting cells without using 
an additional data structure? 
Notice in the above diagrams that when we move in a certain direction, we continue until we reach 
one of the boundary rows or columns (i.e., the top or bottom row, or the leftmost or rightmost 
column). 
What if we adjust these boundaries as we traverse the matrix, to avoid revisiting previous cells? 
Adjusting boundaries 
Let's initialize the four boundaries (top, bottom, left, right) with their initial positions: 
• top • 0 
• bottom = m - 1 
• left = 0 
• right = n - 1 
~ ~ 
_.::.0-~1--=-2...,... 3 4 
1 2 3 4 
1 5 6 7 8 9 
2 10 11 12 13 14 
~ 3 15 16 17 18 19 
We begin traversal by moving right through the first row from the left boundary to the right Since 
we've just visited all cells in the first row, we need to prevent future access to this row. This can be 
done by moving the top boundary down by 1 (top +.. 1), ensuring the top row can't be accessed: 
Spiral Traversal I 407 
lli}D 
9 1 2 
0fD 
3 4 
lli}D 
9 1 
@¥TI 
3 4 2 
e-- + '1)-4 1 2,- +'3 - ➔ 4' 0 1 2 3 4 
5 6 7 8 9 5 6 7 8 9 
2 10 11 12 13 14 2 10 11 12 13 14 
15 16 17 18 19 15 16 17 18 19 
Next, we move down from the top boundary to the bottom boundary. To ensure this column is not revisited, update the right boundary (right -• 1): 
~ 
9 1 2 
1 r1ftl 
3 4 ~ e 1 
@ri1<--
2 3 4 
0 0 1 2 3 4 e 0 1 2 3 4 
5 6 7 8 9, ·,• 5 6 7 8 9 
.., 
2 10 11 12 13 14 2 10 11 12 13 14 I 
... 
15 16 17 18 19 15 16 17 18 19 
Next, we move left from the right boundary to the left. To ensure this row doesn't get revisited, 
update the bottom boundary (bottom -= 1): 
I 1ef I 
0 1 
0 0 1 
5 6 
2 10 11 
15+ -16~ 
I r1rt 1 
2 3 4 
2 3 4 
7 8 9 
12 13 14 
-174 -18 19 
... 
I 
I 
~ 
(rTtl 
8 1 2 3 4 
8 0 1 2 3 4 
5 6 7 8 9 
10 11 12 13 14 
15 16 17 18 19 
Next, we move up from the bottom boundary to the top boundary. To ensure this column isn't 
revisited, update the left boundary (left += 1): 
408 I Chapter 19. Math and Geometry 
~ ~ 
·-->(lit] ~ 
0 2 3 4 9 l 2 3 4 
0 0 1 2 3 4 e 0 1 2 3 4 
,S) 6 7 8 9 
-... 5 6 7 8 9 
I 
10 11 12 13 14 10 11 12 13 14 
15 16 17 18 19 3 15 16 17 18 19 
We've just discussed how to traverse in each of the four directions and update the corresponding 
t,oundaries. These traversals are repeated until either the top boundary surpasses the bottom 
t,oundary, or the left boundary surpasses the right boundary. Either of these indicate there are no 
more cells left to traverse. 
In summary, we traverse the matrix in spiral order by repeating the following sequences of traver· 
sals: 
1. Move from left to right along the top boundary, then update the top boundary (top +: 1). 
2. Move from top to bottom along the right boundary, then update the right boundary (right 
_,. 1). 
3. Move from right to left along the bottom boundary, then update the bottom boundary (bottom 
_,. 1). 
4. Move from bottom to top along the left boundary, then update the left boundary (left += 1). 
This continues while top s bottom and left s right. 
A crucial thing to keep in mind is that after updating the top boundary, the top boundary might pass 
the bottom boundary (top > bottom). So, we need to check that top ~ bottom before traversing 
the bottom boundary. Similarly, we need to check that left s right before traversing the left 
boundary to ensure the boundaries haven't crossed. 
As we move through the matrix, we add each value we encounter to the output array. This way, 
the matrix values are recorded in a spiral order. 
Implementation 
def spiral_matrix(matrix: List[List[int]]) -> List[int]: 
if not matrix: 
return [] 
result • [] 
# Initialize the matrix boundaries. 
topJ bottom= 0J len(matrix) - 1 
left, right= 0, len(matrix[0]} - 1 
# Traverse the matrix in spiral order. 
while top<= bottom and left <= right: 
# Move from left to right along the top boundary. 
for i in range(left, right+ 1): 
Spiral Traversal I 409 
result.append(matrix[top][i]) 
top+• 1 
# Move from top to bottom along the right boundary. 
for i in range(top, bottom+ 1): 
result.append(matrix[i][right]) 
right -• 1 
# Check that the bottom boundary hasn't passed the top boundary 
# before moving from right to left along the bottom boundary. 
if top<= bottom: 
for i in range(right, left - 1, •1): 
result.append(matrix(bottom][i]) 
bottom-• 1 
# Check that the left boundary hasn't passed the right boundary 
# before moving from bottom to top along the left boundary. 
if left<• right: 
for i in range(bottom, top - 1, -1): 
result.append(matrix[i][left]) 
left+~ 1 
return result 
Complexity Analysis 
Time complexity: The time complexity of spiral_matrix is O(m ·n) because we traverse each cell 
of the matrix once. 
Space complexity: The space complexity is 0(1). The res array is not included in the space com­plexity. 
410 I Chapter 19. Math and Geometry 
Reverse 32-Bit Integer 
RevefSe the digits of a signed 32-bit integer. If the reversed integer overflows (i.e., is 
outside the range (-231 , 231 - 11), return 0. Assume the environment only allows you to 
store Integers within the signed 32-bit integer range. 
Example 1: 
I Input: n • 420 
• output: 24 
Example 2: 
I 
lnput:n = -15 
, output: - s 1 
Intuition 
The primary challenge with this problem is in handling its edge cases. Before tackling these edge 
cases. let's first try handling the more basic cases and later see how we would need to modify our 
strategy. 
RevefSing positive numbers 
eonsider n .. 123. Let's try building the reversed integer one digit at a time. The first thing to 
figure out is how to iterate through the digits of n to build our reversed number (initially set to 0): 
n = 1 2 3, reversed_n = 0 
One way to do this is by starting at the last digit of n and appending each digit to reversed_n: 
n=12[fil, 
n = till, 
n=ffi, 
reversed_n = [fil 
i 
reversed_n = 3 [I] 
reversed_n • 3 2 IT] 
Let's explore how we can do this. To extract the last digit, we can use the modulus operator: 
n x 10. This operation effectively finds what the remainder of n would be if divided by 10: 
n • 123 
digit= n X 10 
= 3 
After extracting the last digit, we can remove it by dividing n by 10, which shifts the second-to-last 
digit to the last position, preparing it for the next iteration: 
n = n II 10 
= 12 
Once that's done, let's add the last digit extracted to our reversed number: 
Reverse 32-Bitlnteger I 411 
reversed_n +• digit 
- 3 
Below, we see the current states of n and reversed_n: 
n a 1 2, reversed_n • 3 
To process the next digit, let's extract it from n using the modulus operation, then remove it by dividing n by 10: 
digit • n % 10 
= 2 
n • n II 10 
= 1 
To append this digit to reversed_n, we can multiply reversed_n by 10 to shift its digits to the left, making space for the new digit. Then, we just add the new digit as before: 
reversed_n = 10 • reversed_n + digit 
= 30 + 2 
= 32 
We can repeat the above process until all digits of n are appended to reversed_n (i.e., until n equals O). Here's a breakdown of this process: 
1. Extract the last digit : digit = n % 10. 
2. Remove the last digit n = n I I 10. 
3. Append the digit: reversed_n reversed_n * 10 + digit. 
Reversing negative numbers 
Before considering a separate strategy to handle negative numbers, let's first check if the set of steps above also work for negative numbers. Applying these steps ton = -15 gives: 
n = -15, reversed_n = 0 
digit= n % 10 
= -5 
n = n II 10 
= -1 
reversed_n = 10 • reversed_n + digit 
= -5 
n = -1, reversed_n = -5 
digit= n % 10 
= -1 
n = n II 10 
= 0 
reversed_n = 10 • reversed_n + digit 
= -51 
412 I Chapter 19. Math and Geometry 
, 
As we can see, it works for negative numbers. Now, let's tackle situations in which reversing a 
number could result in integer overflow or underflow. 
oetectlnc Integer overflow 
II the reverse of a positive number is larger than 231 - 1, it will overflow, and we should return 0. 
1,et's call this maximum value INT _MAX. 
INT _MAX ,. :231 - 1 = 2 14 7 4 8 3 6 4 7 
Initially, it might seem sufficient to reverse the number completely, check if it exceeds 231 - 1, and 
,etum O if it does. However, in an environment where integers larger than 231 - 1 cannot be stored, 
attempting to reverse such an integer would cause an overflow: 
19 9 9 9 9 9 9 9 9 reverse > 9 9 9 9 9 9 9 9 9 1 > INT _MAX ~ overflow 
So, let's think of another way to detect overflow. 
We're constructing the number reversed_n one digit at a time, which means we need to ensure 
notto cause the number to overflow with each new digit we add. Let's think about when adding a 
new digit might cause reversed_n to become too large. Here's how we can analyze this: 
ff reversed_n is equal to 214748364 (i.e., INT _MAX / / 10), then the final digit we can add to it 
must be less than or equal to 7 to avoid an overflow (since 214748364Z "" INT_MAX): 
reversed_n = 21478364, digit= 7 
append digit: reversed_n = reversed_n * 10 + digit 
2 14 7 8 3 6 4 7 == INT _MAX ---+ no overflow 
reversed_n = 21478364, digit= 8 
append digit: reversed_n = reversed_n * 10 + digit 
= 214 7 8 3 648 > INT_MAX ---+ overflow 
Now, keep in mind that when reversed_n == INT _MAX / / 10, only one more digit can be added 
toil The key observation here is that this digit can only ever be 1 because a larger final digit would 
be impossible, as shown below: 
INT_MAX // 10 
reversed_n • 214748364! implies> n = 1463847412 
INT_MAX // 10 
reversed_n • 214748364~ implies> n = 2463847412 > INT_MAX----+ impossible input 
This means that when reversed_n == INT _MAX / / 10, the last digit added to it won't cause an 
overflow, meaning we don't need to check the last digit in this case. 
If reversed_n is already larger than INT _MAX / / 10, adding any digit will cause it to overflow. We 
can handle this case with the following condition: 
'
if reversed_n > INT_MAX // 10: 
return 0 
Reverse 32-Bit Integer I 413 
-
Detecting Integer underflow 
We can apply similar logic to the above for handling integer underflow. Here, we just need to check 
that reversed_n never falls below INT_MIN // 10: 
l
if reversed_n < INT_MIN // 10: 
return 0 
Implementation 
In Python, using the modulus operator(%) with a negative number gives a positive resull To avoid 
this, we can instead use math. fmod and cast its result to an integer to attain a negative modulus 
value. 
For division, Python's / / operator performs floor division, which can result in an undesired value when dealing with negative numbers (e.g., -15 // 10 results in -2, instead of the desired -1). To achieve the desired behavior, use / for division and cast its result to an integer. 
def reverse_32_bit_integer(n: int) -> int: 
INT_MAX = 2**31 - 1 
INT_MIN = ·2**31 
reversed_n • 0 
# Keep looping until we've added all digits of 'n' to 'reversed_n• 
# in reverse order. 
while n 1 .. 0: 
#digit= n % 18 
digit= int(math.fmod(n, 10)) 
II n = n II 18 
n = int(n / 10) 
# Check for integer overflow or underflow. 
if {reversed_n > int{INT_MAX / 10) 
or reversed_n < int(INT_MIN / 10)): 
return 0 
# Add the current digit to 'reversed_n '. 
reversed_n = reversed_n • 10 + digit 
return reversed_n 
Complexity Analysis 
Time complexity: The time complexity of reverse_32_bi t_integer is O(log(n)) because we loop 
through each digit of n, of which there are roughly log(n) digits. As this environment only supports 
32-bit integers, the time complexity can also be considered 0(1). 
Space complexity: The space complexity is 0(1). 
414 I Chapter 19. Math and Geometry 
Maximum Collinear Points 
Given a set of points in a two-dimensional plane, determine the maximum number of points 
that He along the same straight line. 
Example: 
• 
• L---------+ X 
I 1 2 3 4 
'Input points • [[1, 11, [1, 3), [2, 21, [3, 11, [3, 3), [4, 4)] 
Output 4 
Constraints: 
• The input won't contain duplicate points. 
Intuition 
Two or more points are collinear if they lie on the same straight line. In other words, the slope 
l)etWeen any pair of points among them will be equal: 
y 
4 
3 
2 
1 
/2/ V '--. all pairs of points 
have a slope of 1 
• 
0---------x 
0 1 2 3 4 
Let's remind ourselves how the slope of a line is calculated given two points (xa, Ya) and (xb, 
Yb): 
1 rise Yb - Ya 
s ope = -- = ---
run Xb - Xa 
Using this formula, we can calculate the slope between all pairs of points from the input, and 
determine the largest number of pairs that share the same slope. However, this approach is flawed 
because two pairs of points with the same slope value may not be collinear: 
Maximum Collinear Points I 415 
----~-------------~----
y 
4 
3 
2 
fape • 1 
~pe•l 
1 
11 
.__ ________ __,. X 
11 4 
Let's think of a different way to find the answer. What if we try to find the maximum number of points collinear with a specific point? Let's call this point a focal point. 
We can calculate the slope between the focal point and every other point in the input, using a hash map to count how many points correspond with each slope value. Note that the frequencies of points stored in the hash map do not include the focal point. 
y 
4 
3 
2 
1 
1 
0 '-------------+ X 
11 1 2 3 4 
~ 
L::___:J 
slope frl-q 
This allows us to find the maximum number of points collinear with this focal point: 
y 
4 
focal_point/_/f" 
3 
• P' [II]
slope_map 
2 
2 
1 #1 • 
slop~ freq 
11 X 
0 1 2 3 4 
Here, the slope with the highest frequency is 3, which means the number of points on the line defined by that slope is 3 + 1 = 4, where +1 is used to account for the focal point itself. 
By repeating the process for every point, we can determine the maximum number of points that are collinear with each focal point. Our final answer is equal to the largest of these maximums. 
Edge case: two points on the same x-axis 
When two collinear points share the same x-axis, the denominator of the slope equation will equal 
416 I Chapter 19. Math and Geometry 
-~-------------------------~--
0 o.e~ run • xb - x. • 0). This is problematic because dividing by O is undefined: 
y 
4 
3 slope 4 - 1 
·2-=--1 
3 
2 0 
1 
e 
e '------------ )( 
1 2 3 4 
To handle this issue, we can check if our run value is equal to O. If so, we can just use infinity 
(float(• inf')) to represent the value of this slope. 
Avoiding precision Issues 
A crucial thing to be mindful of is the precision of slopes when storing them as floats or doubles. 
consider the following slopes: 
slopel • rise, • 499999999 
run, seeeeeeee float precision) 'e: 999999998 
i 
not equal 
.J, 
i 
equal 
.J, 
slopei ,. rise, • 499999998 
run, 499999999 
Tloat precision> 0 _999999998 
As we can see, despite the fractions themselves representing different slopes, presenting them 
as a float or double doesn't provide enough decimal-point precision to distinguish between them 
accurately. This can result in incorrectly identifying distinct slopes as the same. 
To avoid this, we can represent a slope as a pair of integers, stored as a tuple: (rise, run). For 
example, the slope with a rise of 1 and a run of 2 can be represented as (1, 2) instead of 1 / 2 = 0.5. 
Ensuring consistent representation of slopes 
There's just one more challenge to address: ensuring the representation of a slope is consistent for 
all equivalent slope fractions: 
1 2 13 
~· 
same value, 
different fractional representations 
If we reduce fractions to their simplest forms, we can consistently represent equal fractions that 
have different initial representations. 
1 2 13 
2 4 26 
,l, ,l, J, 
1 1 1 
2 2 2 
Maximum Collinear Points I 417 
But how can we do this? We can reduce fractions by dividing both the rise and run by their greatest common divisor (GCD). 
Greatest common divisor 
The GCD of two numbers is the largest number that divides both of them exactly. By dividing the rise and run by their GCD, we reduce the slope to its simplest form: 
(rise, run)• (13, 26) ~ (rise/13, run/13} • (1, 2) 
\) 
gcd(rise, run)• 13 
This ensures all equal fractions are represented in the same way. 
Implementation 
def maximum_collinear_points(points: List[List[int))) -> int: res• 0 
# Treat each point as a focal point, and determine the maximum 
# number of points that are collinear with each focal point. The # largest of these maximums is the answer. 
for i in range(len(points)): 
res= max(res, max_points_from_focal_point(i, points)) return res 
def max_points_from_focal_point(focal_point_index: int, 
points: List[List[int]]) -> int: slopes_map = defaultdict(int) 
max_points = 0 
# For the current focal point, calculate the slope between it and 
# every other point. This allows us to group points that share the # same slope. 
for j in range(len(points)): 
if j I= focal_point_index: 
curr_slope = get_slope(points[focal_point_index], points[j]) 
slopes_map[curr_slope] += 1 
# Update the maximum count of collinear points for the 
# current focal point. 
max_points = max(max_points, slopes_map[curr_slope]) 
# Add 1 to the maximum count to include the focal point itself. return max_points + 1 
def get_slope(pl: List[int], p2: List[int]) -> Tuple[int, int]: 
rise= p2[1] - pl[l) 
run= p2[0] - p1[0] 
# Handle vertical lines separately to avoid dividing by B. if run== 0: 
return (1, 0) 
# Simplify the slope to its reduced form. 
gcd_val = gcd(rise, run) 
return (rise// gcd_val, run// gcd_val) 
418 I Chapter 19. Math and Geometry 
7 
While some programming languages. Python included, have their own internal implementation of 
theGCD function, its Implementation is provided below for your information. This implementation 
is commonly known as the Euclidean algorithm: 
# rne Euclidean a lgori t:hm. 
def gcd (a, b) : 
while b I• 0: 
a, b • b, a % b 
return a 
complexity Analysis 
Time complexity: The time complexity of maximum_co1linear _points is O(n 2 Iog(m)), where n 
denotes the number of points, and m denotes the largest value among the coordinates. Here's why: 
• The time complexity of the gcd(rise, run) function is O(log(ntin(rise, run)), which is ap­
proximately equal to O(log(m)) in the worst case. 
• The helper function max_points_-from_focal_point, calls the gcd function a total of n - 1 
times: one for each point excluding the focal point, giving a time complexity of O(n log(m)). 
• Theaiax_points_from_focal_point function is called a total of n times, resulting in an overall 
time complexity of O(n 2 log(m)). 
space complexity: The space complexity is O(n) due to the hash map, which in the worst case, 
storesn -1 key-value pairs: one for each point excluding the focal point. 
Maximum Collinear Points I 419 
-
420 I Chapter 19. Math and Geometry 
Afterword 
~tulations on completing this interview guide~ You've built a solid foundation of skills and 
kn(JW!edgeto tackle coding interviews with confidence. Not everyone has the discipline to put in 
the time and effort you've invested, so take a moment to recognize your accomplishment. Your 
hard work will pay off. 
Landin& your dream job is a journey that takes time, persistence, and consistent practice. Keep 
honina your skills, and best of luck on your path ahead! 
Thank you tor choosing and reading this book. It's readers like you who make our work meaningful. 
and we hope you enjoyed the journey! 
If you have comments or questions about this book, feel free to contact us at hi@bytebytego.com. 
If you notice any errors, please let us know so we can make the necessary corrections for the next 
edition. Thank you! 
I 421 
-
