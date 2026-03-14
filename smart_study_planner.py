import tkinter as tk
from tkinter import messagebox
import sqlite3
import random

# ---------------- Database Setup ----------------
conn = sqlite3.connect("smart_study.db")
cursor = conn.cursor()

# Subjects table
cursor.execute("""
CREATE TABLE IF NOT EXISTS subjects(
id INTEGER PRIMARY KEY AUTOINCREMENT,
semester TEXT,
subject TEXT
)
""")

# Topics table
cursor.execute("""
CREATE TABLE IF NOT EXISTS topics(
id INTEGER PRIMARY KEY AUTOINCREMENT,
semester TEXT,
subject TEXT,
topic TEXT
)
""")

# Exams table
cursor.execute("""
CREATE TABLE IF NOT EXISTS exams(
id INTEGER PRIMARY KEY AUTOINCREMENT,
semester TEXT,
subject TEXT,
exam_type TEXT,
score INTEGER,
total INTEGER
)
""")
conn.commit()

# ---------------- Pre-Added Subjects & Topics ----------------
pre_added = {
    "Semester 1": {
        "Discrete Mathematics": [
            "List of Samples","Introduction and Importance","Logical Truth Table",
            "Application of Logic","Boolean Features","Logic, Set Theory","Venn Diagram",
            "Membership Tables and Application of Venn Diagram","Relations","Relations of Topic",
            "Inverse","Combinations","Relations, Functions","Type of Functions",
            "Inverse and Combination Functions","Sequence","Series","Mathematical Introductions",
            "Reduction","Reduction Relation","Algebra","Introduction to Graph Theory",
            "Path and Certain Parameters","Combination","Permutation","Tree Diagram",
            "Tree Diagram Probability and Trees"
        ],
        "Programming Fundamentals": [
            "Area & Variable Declaration","Array Basics","Loops (For, While)","Functions",
            "Conditional Statements","Input / Output Statements","Data Types","Debugging Techniques"
        ],
        "Computer Fundamentals": [
            "Introduction of Computer","Applications of Computer","Generations","Types","CPU",
            "Input Devices","Output Devices","Memory: RAM, ROM","Motherboard","Memory Unit",
            "Ports","Hardware","Software","Number System","Data and Information",
            "Networking","Operating System","Internet and How to Buy"
        ],
        "Financial English": [
            "Paragraph 1","Paragraph 2","Paragraph 3","Paragraph 4","Paragraph 5","Paragraph 6",
            "Paragraph 7","Paragraph 8","Paragraph 9","Paragraph 10","Paragraph 11","Paragraph 12",
            "Trends","Sentences"
        ],
        "Islamiyat": [
            "Birth of Hazrat Muhammad (SAW)","Childhood & upbringing","Care by Halima",
            "Life events","Death of parents","Who raised him"
        ]
    },
    "Semester 2": {
        "Digital Logic Design (DLD)": [
            "Number Systems","Boolean Algebra","Logic Gates","Simplification of Boolean Expressions",
            "Karnaugh Maps","Combinational Circuits","Sequential Circuits","Logic Families","Design of ALU"
        ],
        "Object Oriented Programming (OOP)": [
            "Introduction to OOP","Classes & Objects","Constructors & Destructors","Inheritance",
            "Polymorphism","Encapsulation & Abstraction","Method Overloading & Overriding",
            "Access Specifiers"
        ],
        "Applied Calculus": [
            "Limits & Continuity","Differentiation","Applications of Derivatives","Integration",
            "Applications of Integration","Partial Derivatives","Maxima & Minima Problems"
        ],
        "Functional Accounting": [
            "Accounting Principles","Financial Statements","Journal & Ledger","Trial Balance",
            "Cash & Bank Transactions","Depreciation Methods","Accounting for Receivables & Payables",
            "Cost Concepts & Cost Analysis"
        ],
        "Communication Skills": [
            "Reading Comprehension","Writing Skills","Presentation Skills","Listening & Speaking Skills",
            "Email & Formal Letter Writing","Grammar & Vocabulary Exercises"
        ],
        "Social Study": [
            "Introduction to Society & Culture","Historical Events & Movements","Civics: Government & Governance",
            "Social Issues","Ethics & Morality","Current Affairs Overview"
        ]
    },
    "Semester 3": {
        "Data Structures": [
            "Arrays & Linked Lists","Stacks & Queues","Graph Terminologies","Trees Terminologies",
            "BFS in Detail","DFS in Detail","Dijkstra Algorithm","Bellman-Ford Algorithm",
            "Kruskal's Algorithm","Prim's Algorithm","Searching & Sorting Algorithms",
            "Recursion","Complexity Analysis"
        ],
        "Database Systems": [
            "Introduction to DBMS","Integrity and Constraints","NoSQL Databases","Normalization",
            "Keys","Functional Dependencies (FDs)","Anomalies","Vector Database",
            "SQL Queries","Joins & Subqueries","Transactions & Concurrency Control","Backup & Recovery"
        ],
        "Statistics and Probability": [
            "Descriptive Statistics","Probability Rules & Theorems","Random Variables & Distributions",
            "Binomial, Poisson, Normal Distributions","Sampling Methods","Hypothesis Testing",
            "Correlation & Regression Analysis","Data Interpretation"
        ],
        "Introduction to AI": [
            "History & Applications of AI","Problem Solving & Search Techniques","Knowledge Representation",
            "Logical Agents","Machine Learning Basics","Neural Networks Introduction","AI Ethics"
        ],
        "Software Engineering": [
            "Scrum","Requirement Elicitation & Validation","Use Case Diagrams","Software Architecture",
            "System Modeling","Agile Manifesto","Waterfall vs Incremental Model",
            "SDLC","Requirement Analysis","Software Testing","Maintenance & Documentation",
            "Version Control Basics"
        ]
    },
    "Semester 4": {
        "Machine Learning (ML)": [
            "Introduction to ML","Supervised Learning","Unsupervised Learning","Reinforcement Learning",
            "Evaluation Metrics","Feature Engineering","Overfitting & Underfitting",
            "Decision Trees","KNN","SVM","Naive Bayes"
        ],
        "Programming of AI": [
            "Python for AI","Data Preprocessing","Implementing ML Algorithms","Neural Networks",
            "Model Training & Testing","Hyperparameter Tuning","Performance Evaluation"
        ],
        "CoAL": [
            "CPU Architecture","ALU Operations","Instruction Set Architecture","Memory Hierarchy",
            "Pipelining Concepts","Cache & Registers","Assembly Language Basics","Simple CPU Simulation"
        ],
        "Linear Algebra": [
            "Matrices & Vectors","Determinants & Inverse Matrices","Eigenvalues & Eigenvectors",
            "Vector Spaces","Linear Transformations","Orthogonality & Projections","Applications in ML/AI"
        ],
        "Analysis and Algorithm": [
            "Algorithm Design Techniques","Sorting & Searching Analysis","Complexity Analysis",
            "Recursion & Recurrence Relations","Graph Algorithms","NP-Hard & NP-Complete Concepts"
        ],
        "Introduction to Data Science": [
            "Data Collection & Cleaning","Exploratory Data Analysis","Visualization Techniques",
            "Descriptive & Inferential Statistics","Predictive Modeling Basics","SQL & NoSQL Basics",
            "Case Studies & Applications"
        ]
    }
}

# Insert pre-added subjects and topics
for sem, subjects in pre_added.items():
    for sub, topics in subjects.items():
        cursor.execute("SELECT * FROM subjects WHERE semester=? AND subject=?",(sem,sub))
        if not cursor.fetchall():
            cursor.execute("INSERT INTO subjects(semester,subject) VALUES (?,?)",(sem,sub))
        conn.commit()
        for t in topics:
            cursor.execute("SELECT * FROM topics WHERE semester=? AND subject=? AND topic=?",(sem,sub,t))
            if not cursor.fetchall():
                cursor.execute("INSERT INTO topics(semester,subject,topic) VALUES (?,?,?)",(sem,sub,t))
conn.commit()

# ---------------- Functions ----------------
def update_subject_menu():
    sem = semester_var.get()
    cursor.execute("SELECT subject FROM subjects WHERE semester=?",(sem,))
    subs = [r[0] for r in cursor.fetchall()]
    menu = subject_menu["menu"]
    menu.delete(0,"end")
    for s in subs:
        menu.add_command(label=s, command=lambda value=s: select_subject(value))
    if subs:
        subject_var.set(subs[0])
    else:
        subject_var.set("Select Subject")
    show_subjects()
    show_topics()

def select_subject(sub):
    subject_var.set(sub)
    show_topics()

def add_subject():
    sem = semester_var.get()
    sub = subject_entry.get()
    if sub == "":
        messagebox.showwarning("Warning","Enter subject name")
        return
    cursor.execute("SELECT * FROM subjects WHERE semester=? AND subject=?",(sem,sub))
    if cursor.fetchall():
        messagebox.showinfo("Info","Subject already exists")
        return
    cursor.execute("INSERT INTO subjects(semester,subject) VALUES (?,?)",(sem,sub))
    conn.commit()
    subject_entry.delete(0,"end")
    update_subject_menu()

def show_subjects():
    subject_list.delete(0,"end")
    sem = semester_var.get()
    cursor.execute("SELECT subject FROM subjects WHERE semester=?",(sem,))
    for row in cursor.fetchall():
        subject_list.insert(tk.END,row[0])

def add_topic():
    sem = semester_var.get()
    sub = subject_var.get()
    topic = topic_entry.get()
    if topic=="":
        messagebox.showwarning("Warning","Enter topic name")
        return
    cursor.execute("INSERT INTO topics(semester,subject,topic) VALUES (?,?,?)",(sem,sub,topic))
    conn.commit()
    topic_entry.delete(0,"end")
    show_topics()

def show_topics():
    topic_list.delete(0,"end")
    sem = semester_var.get()
    sub = subject_var.get()
    cursor.execute("SELECT topic FROM topics WHERE semester=? AND subject=?",(sem,sub))
    for row in cursor.fetchall():
        topic_list.insert(tk.END,row[0])

def generate_study_plan():
    sem = semester_var.get()
    sub = subject_var.get()
    cursor.execute("SELECT topic FROM topics WHERE semester=? AND subject=?",(sem,sub))
    topics = [r[0] for r in cursor.fetchall()]
    if not topics:
        messagebox.showinfo("Info","No topics available")
        return
    study_text.delete(1.0,"end")
    study_text.insert(tk.END,f"Study Plan for {sub}:\n")
    for i,t in enumerate(topics,1):
        study_text.insert(tk.END,f"Day {i}: {t}\n")

def generate_quiz():
    sem = semester_var.get()
    sub = subject_var.get()
    cursor.execute("SELECT topic FROM topics WHERE semester=? AND subject=?",(sem,sub))
    topics = [r[0] for r in cursor.fetchall()]
    if not topics:
        messagebox.showinfo("Info","No topics available for quiz")
        return
    quiz_text.delete(1.0,"end")
    quiz_text.insert(tk.END,f"Quiz for {sub}:\n")
    for i,t in enumerate(topics,1):
        options = ["Option A","Option B","Option C","Option D"]
        answer = random.choice(options)
        quiz_text.insert(tk.END,f"\nQ{i}: What is {t}?\n")
        for opt in options:
            quiz_text.insert(tk.END,opt+"\n")
        quiz_text.insert(tk.END,f"Answer: {answer}\n")

def generate_exam(exam_type):
    sem = semester_var.get()
    sub = subject_var.get()
    cursor.execute("SELECT topic FROM topics WHERE semester=? AND subject=?",(sem,sub))
    topics = [r[0] for r in cursor.fetchall()]
    if not topics:
        messagebox.showinfo("Info","No topics available for exam")
        return
    exam_text.delete(1.0,"end")
    exam_text.insert(tk.END,f"{exam_type} Exam for {sub}:\n")
    mcqs = min(5,len(topics))
    for i in range(mcqs):
        options = ["Option A","Option B","Option C","Option D"]
        answer = random.choice(options)
        exam_text.insert(tk.END,f"\nQ{i+1}: What is {topics[i]}?\n")
        for opt in options:
            exam_text.insert(tk.END,opt+"\n")
        exam_text.insert(tk.END,f"Answer: {answer}\n")

def mark_exam(exam_type):
    score = random.randint(0,100)
    total = 100
    sem = semester_var.get()
    sub = subject_var.get()
    cursor.execute("INSERT INTO exams(semester,subject,exam_type,score,total) VALUES (?,?,?,?,?)",(sem,sub,exam_type,score,total))
    conn.commit()
    percentage = (score/total)*100
    messagebox.showinfo("Result",f"{exam_type} Result for {sub}:\nScore: {score}/{total}\nPercentage: {percentage:.2f}%")

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Smart Study & Exam System")
root.geometry("800x800")

# Semester Selection
tk.Label(root,text="Select Semester").pack()
semester_var = tk.StringVar()
semester_var.set("Semester 1")
semester_menu = tk.OptionMenu(root,semester_var,"Semester 1","Semester 2","Semester 3","Semester 4",
                              "Semester 5","Semester 6","Semester 7","Semester 8",command=lambda x:update_subject_menu())
semester_menu.pack(pady=5)

# Subject Selection
tk.Label(root,text="Select Subject").pack()
subject_var = tk.StringVar()
subject_var.set("Select Subject")
subject_menu = tk.OptionMenu(root,subject_var,"Select Subject")
subject_menu.pack(pady=5)

# Add Subject
tk.Label(root,text="Enter Subject").pack()
subject_entry = tk.Entry(root,width=50)
subject_entry.pack()
tk.Button(root,text="Add Subject",command=add_subject).pack(pady=5)

# Subject list
subject_list = tk.Listbox(root,width=60,height=5)
subject_list.pack(pady=5)

# Add Topic
tk.Label(root,text="Enter Topic").pack()
topic_entry = tk.Entry(root,width=50)
topic_entry.pack()
tk.Button(root,text="Add Topic",command=add_topic).pack(pady=5)

# Topic List
topic_list = tk.Listbox(root,width=60,height=5)
topic_list.pack(pady=5)

# Study Plan
tk.Button(root,text="Generate Study Plan",command=generate_study_plan).pack(pady=10)
study_text = tk.Text(root,width=100,height=10)
study_text.pack()

# Quiz Generator
tk.Button(root,text="Generate Quiz",command=generate_quiz).pack(pady=10)
quiz_text = tk.Text(root,width=100,height=10)
quiz_text.pack()

# Exam Generator
tk.Button(root,text="Generate Mid Exam",command=lambda: generate_exam("Mid")).pack(pady=5)
tk.Button(root,text="Generate Final Exam",command=lambda: generate_exam("Final")).pack(pady=5)
exam_text = tk.Text(root,width=100,height=10)
exam_text.pack()

# Mark Exam
tk.Button(root,text="Mark Mid Exam",command=lambda: mark_exam("Mid"))
root.mainloop()



