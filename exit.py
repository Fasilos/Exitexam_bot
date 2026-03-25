import os
import json
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

# ---------- CONFIGURATION ----------
TRIAL_LIMIT = 3
TOKEN = os.getenv("BOT_TOKEN", "8428472997:AAFbp0I08Sh5SlnsmFRlEWUbJc2Vd3AcxtE")
ADMIN_CHAT_ID = int(os.getenv("ADMIN_CHAT_ID", "382488342"))  # Replace with your Telegram user ID
# -----------------------------------

# ---------- YOUR EXAMS ----------
# Paste your 2016 questions here (the full list)
questions_cs_2016 = [  
 
    {
        "question": "What does the if-else statement allow you to do in C++?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Repeat a block of code multiple times",
            "B": "Allocate memory dynamically",
            "C": "Execute a block of code only if a condition is true, otherwise execute another block of code",
            "D": "Declare a new function"
        },
        "answer": "C",
        "explanation": "The if-else statement is a conditional control structure. It evaluates a boolean condition; if the condition is true, the if block executes. If false, the else block executes. This allows the program to make decisions. Why Other Options Are Incorrect: A: Loops (for, while) are used for repetition. B: Memory allocation is handled by operators like new or functions like malloc. D: Functions are declared using specific syntax separate from control flow."
    },
    {
        "question": "Which one of the following is not a characteristic of an algorithm?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Efficiency",
            "B": "Finiteness",
            "C": "Output",
            "D": "Definiteness"
        },
        "answer": "A",
        "explanation": "The five essential characteristics of an algorithm are: Input, Output, Definiteness (unambiguous steps), Finiteness (must terminate), and Effectiveness (feasible operations). Efficiency is a desirable performance metric, but an inefficient algorithm is still an algorithm. Why Other Options Are Incorrect: B, C, D: Finiteness, Output, and Definiteness are mandatory properties for a procedure to be considered an algorithm."
    },
    {
        "question": "In a columnar database, data is stored:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "In a hierarchical structure",
            "B": "In a network model",
            "C": "Row-wise",
            "D": "Column-wise"
        },
        "answer": "D",
        "explanation": "Columnar databases store data by columns rather than rows. This is optimized for analytical queries (OLAP) where aggregations over specific columns are frequent. Why Other Options Are Incorrect: C: Row-wise storage is typical for traditional RDBMS (OLTP). A & B: Hierarchical and Network are older database models, not storage orientations."
    },
    {
        "question": "Which reasoning technique in artificial intelligence is based on a set of rules and logical inference to derive conclusions?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Abductive reasoning",
            "B": "Deductive reasoning",
            "C": "Analogical reasoning",
            "D": "Inductive reasoning"
        },
        "answer": "B",
        "explanation": "Deductive reasoning starts with general rules or premises and applies them to specific cases to derive a certain conclusion (Top-Down logic). Why Other Options Are Incorrect: D: Inductive reasoning generalizes from specific observations to general rules. A: Abductive reasoning seeks the most likely explanation for an observation. C: Analogical reasoning relies on similarities between different situations."
    },
    {
        "question": "If queue is implemented using arrays, what would be the worst time complexity of enqueue and dequeue operations?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "O(n), O(n)",
            "B": "O(1), O(1)",
            "C": "O(n), O(1)",
            "D": "O(1), O(n)"
        },
        "answer": "C",
        "explanation": "In a simple linear array implementation of a queue, enqueue may require shifting all elements to make space at the front (O(n)), while dequeue removes from the front which can be O(1) depending on implementation. Note: Using a circular array improves enqueue to O(1). Why Other Options Are Incorrect: B: O(1) for both is only guaranteed with a circular buffer or linked list implementation. A & D: Do not match the standard behavior of a linear array queue."
    },
    {
        "question": "Which one of the following is not the concern of availability?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Alteration of resources",
            "B": "Usefulness of resources",
            "C": "Fault tolerance",
            "D": "Fair allocation of resources"
        },
        "answer": "A",
        "explanation": "Availability ensures systems are accessible and usable when needed. Alteration of resources relates to Integrity (preventing unauthorized modification), not Availability. Why Other Options Are Incorrect: B, C, D: Usefulness, fault tolerance, and resource allocation are directly related to keeping the system available and functional."
    },
    {
        "question": "Indexes in database tables speed up the operations.",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Delete operations",
            "B": "Write operations",
            "C": "Update operations",
            "D": "Read operations"
        },
        "answer": "D",
        "explanation": "Indexes create a data structure (like a B-Tree) that allows the database engine to find rows quickly without scanning the entire table, significantly speeding up SELECT (Read) queries. Why Other Options Are Incorrect: A, B, C: Write operations (Insert, Update, Delete) often become slower because the index must be updated along with the data."
    },
    {
        "question": "Which one of the following is not a reason for the need of backups?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Hardware failures",
            "B": "Authorization",
            "C": "Security incident",
            "D": "Upgrades and migrations"
        },
        "answer": "B",
        "explanation": "Authorization is an access control mechanism. Backups are for data recovery. Why Other Options Are Incorrect: A, C, D: Hardware failure, security incidents (like ransomware), and system upgrades are primary scenarios where data loss occurs, necessitating backups."
    },
    {
        "question": "Which learning technique in AI involves the use of labeled examples to train a model to make predictions or decisions?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Supervised learning",
            "B": "Unsupervised learning",
            "C": "Reinforcement learning",
            "D": "Semi-supervised learning"
        },
        "answer": "A",
        "explanation": "Supervised learning relies on input-output pairs (labeled data) to learn a mapping function. Why Other Options Are Incorrect: B: Unsupervised learning uses unlabeled data to find patterns. C: Reinforcement learning uses rewards and penalties from an environment. D: Semi-supervised uses a mix of labeled and unlabeled data."
    },
    {
        "question": "Which of the following concept in OOP allows a class to inherit attributes and methods from another Class?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Inheritance",
            "B": "Polymorphism",
            "C": "Abstraction",
            "D": "Encapsulation"
        },
        "answer": "A",
        "explanation": "Inheritance enables a class (subclass) to acquire properties and behaviors from another class (superclass), promoting code reuse. Why Other Options Are Incorrect: B: Polymorphism allows objects to be treated as instances of their parent class. C: Abstraction hides complex implementation details. D: Encapsulation bundles data and methods together."
    },
    {
        "question": "Which one of the following has the fastest access time and the highest cost?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Register",
            "B": "Main memory",
            "C": "Magnetic disc",
            "D": "Cache memory"
        },
        "answer": "A",
        "explanation": "Registers are located inside the CPU, making them the fastest storage element, but they are expensive and limited in size. Why Other Options Are Incorrect: D: Cache is fast but slower than registers. B & C: Main memory and disks are significantly slower and cheaper per byte."
    },
    {
        "question": "In computer programming, what is the purpose of control structures such as loops and conditional statements?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "To define the data types used in a program",
            "B": "To control the flow of program execution",
            "C": "To perform mathematical operations",
            "D": "To allocate memory for variables"
        },
        "answer": "B",
        "explanation": "Control structures dictate the order in which instructions are executed (sequence, selection, iteration). Why Other Options Are Incorrect: A: Data types are defined by declarations. C: Math is performed by operators. D: Memory allocation is handled by the system or specific commands."
    },
    {
        "question": "Which of the following is not a type of database model?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Hierarchical",
            "B": "Object-oriented",
            "C": "Relational",
            "D": "Linear"
        },
        "answer": "D",
        "explanation": "\"Linear\" is not a recognized database model. Common models include Relational, Hierarchical, Network, and Object-Oriented. Why Other Options Are Incorrect: A, B, C: These are all established database models."
    },
    {
        "question": "Given a binary search tree, which traversal type would print the values in the nodes in sorted order?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Pre-order",
            "B": "Pre-order and post-order",
            "C": "In-order",
            "D": "Post-order"
        },
        "answer": "C",
        "explanation": "In-order traversal (Left, Root, Right) visits nodes in ascending order in a Binary Search Tree (BST). Why Other Options Are Incorrect: A & D: Pre-order and Post-order do not guarantee sorted output in a BST."
    },
    {
        "question": "Which objective of modern operating systems involves providing a consistent and convenient environment for running applications?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Ensuring fault tolerance",
            "B": "Providing security and protection",
            "C": "Providing a user-friendly interface",
            "D": "Maximizing hardware utilization"
        },
        "answer": "C",
        "explanation": "The OS acts as an intermediary, providing APIs and interfaces (CLI/GUI) that make it convenient for users and applications to interact with hardware. Why Other Options Are Incorrect: A, B, D: These are important OS functions, but \"convenient environment\" specifically points to the interface and usability layer."
    },
    {
        "question": "Which of the following is not a type of database management system (DBMS)?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "MongoDB",
            "B": "PostgreSQL",
            "C": "MySQL",
            "D": "Java"
        },
        "answer": "D",
        "explanation": "Java is a general-purpose programming language. MongoDB, PostgreSQL, and MySQL are software systems designed to manage databases. Why Other Options Are Incorrect: A, B, C: These are all valid DBMS technologies."
    },
    {
        "question": "In data communication, data rate refers to how fast we can send data and is measured in bits per second. Which one of the following is not a factor for data rate?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Level of noise",
            "B": "Travel distance",
            "C": "Bandwidth available",
            "D": "Levels of the signals"
        },
        "answer": "B",
        "explanation": "According to Nyquist and Shannon formulas, data rate depends on bandwidth, signal levels, and noise. Physical distance affects latency and attenuation but is not a direct variable in the theoretical data rate capacity formula. Why Other Options Are Incorrect: A, C, D: Bandwidth, noise, and signal levels directly determine channel capacity."
    },
    {
        "question": "How are the objects organized in the HTML DOM?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Stack",
            "B": "Class-wise",
            "C": "Queue",
            "D": "Hierarchy"
        },
        "answer": "D",
        "explanation": "The Document Object Model (DOM) is a tree structure (hierarchy) representing the HTML document, where nodes are objects. Why Other Options Are Incorrect: A, B, C: The DOM is not organized as a stack, queue, or purely by class."
    },
    {
        "question": "Which of the following is not true about reasoning?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "The act of deriving a conclusion from certain premises using a given methodology",
            "B": "Knowledge system to do something",
            "C": "A process of thinking, logically arguing, and drawing inference",
            "D": "Theory of blind searching"
        },
        "answer": "D",
        "explanation": "Reasoning is a logical process. Blind searching is an algorithmic strategy that does not necessarily involve logical inference. Why Other Options Are Incorrect: A, B, C: These accurately describe aspects of reasoning in AI and logic."
    },
    {
        "question": "Which attribute of <img> tag is used when we want to display a text in place of an image when, due to any reason, the image is not displayed?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "im",
            "B": "alt",
            "C": "pla",
            "D": "rep"
        },
        "answer": "B",
        "explanation": "The alt (alternative text) attribute provides text description if the image fails to load or for accessibility screen readers. Why Other Options Are Incorrect: A, C, D: These are not valid HTML attributes for the image tag."
    },
    {
        "question": "Which one of the following is the correct syntax for document type declaration in HTML5?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "<!doctype html>",
            "B": "</doctype html>",
            "C": "<doctype! html>",
            "D": "<!doctype! html>"
        },
        "answer": "A",
        "explanation": "<!doctype html> is the standard, case-insensitive declaration for HTML5. Why Other Options Are Incorrect: B, C, D: These contain syntax errors (incorrect brackets or exclamation mark placement)."
    },
    {
        "question": "Which normal form ensures that there are no repeating groups in a table?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Second Normal Form (2NF)",
            "B": "Boyce-Codd Normal Form (BCNF)",
            "C": "Third Normal Form (3NF)",
            "D": "First Normal Form (1NF)"
        },
        "answer": "D",
        "explanation": "1NF requires that every column contains atomic (indivisible) values and there are no repeating groups of columns. Why Other Options Are Incorrect: A, B, C: These higher normal forms deal with functional dependencies and transitive dependencies, assuming 1NF is already met."
    },
    {
        "question": "Which bus is bidirectional?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Uni-bus",
            "B": "Address bus",
            "C": "Data bus",
            "D": "Control bus"
        },
        "answer": "C",
        "explanation": "The Data Bus transfers data between the CPU and memory/I/O, requiring movement in both directions (read and write). Why Other Options Are Incorrect: B: The Address Bus is typically unidirectional (CPU sends addresses to memory). D: The Control Bus carries command signals, mostly unidirectional or specific signaling. A: Uni-bus is not a standard term in this context."
    },
    {
        "question": "All of the followings are scheduling criteria except:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Min Turnaround time",
            "B": "CPU utilization",
            "C": "Max Response time",
            "D": "Max Throughput"
        },
        "answer": "C",
        "explanation": "Scheduling algorithms aim to minimize response time, not maximize it. Users want quick responses. Why Other Options Are Incorrect: A, B, D: Maximizing CPU utilization and Throughput, and minimizing Turnaround time are standard goals."
    },
    {
        "question": "Which OOP concept allows a class to implement multiple interfaces in Java?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Inheritance",
            "B": "Encapsulation",
            "C": "Interface",
            "D": "Polymorphism"
        },
        "answer": "D",
        "explanation": "While the keyword is interface, the underlying concept allowing an object to be treated as multiple types (via multiple interfaces) is Polymorphism. Java uses interfaces to achieve multiple inheritance of type. Why Other Options Are Incorrect: A: Java classes support single inheritance only. B: Encapsulation is about data hiding. C: \"Interface\" is the construct, but Polymorphism is the concept enabling the behavior."
    },
    {
        "question": "Among the following which kind of algorithm is used in the game tree to make decisions of win/lose?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Depth first search algorithm",
            "B": "Greedy search algorithm",
            "C": "Min/Max algorithm",
            "D": "Heuristic search algorithm"
        },
        "answer": "C",
        "explanation": "The Minimax algorithm is specifically designed for decision making in two-player zero-sum games (like Chess or Tic-Tac-Toe) to minimize the possible loss for a worst-case scenario. Why Other Options Are Incorrect: A, B, D: While DFS or heuristics might be part of the implementation, Minimax is the specific strategy for win/lose game trees."
    },
    {
        "question": "In which network topology consists of a single line cable- called a backbone connecting all nodes on a network without intervening connected devices?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Star",
            "B": "Ring",
            "C": "Bus",
            "D": "Mesh"
        },
        "answer": "C",
        "explanation": "Bus topology uses a single central cable (backbone) to which all nodes connect. Why Other Options Are Incorrect: A: Star uses a central hub/switch. B: Ring connects nodes in a closed loop. D: Mesh connects nodes to multiple other nodes."
    },
    {
        "question": "Which one of the following form attributes is used to assign the server-side script file that processes the form data?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Target",
            "B": "Action",
            "C": "Method",
            "D": "Autocomplete"
        },
        "answer": "B",
        "explanation": "The action attribute specifies the URL or file path where the form data should be submitted for processing. Why Other Options Are Incorrect: C: method specifies HTTP verb (GET/POST). A: target specifies where to display the response. D: autocomplete enables input suggestions."
    },
    {
        "question": "What is the term for a named block of code that performs a specific task?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Variable",
            "B": "Loop",
            "C": "Function",
            "D": "Condition"
        },
        "answer": "C",
        "explanation": "A function (or method) is a reusable block of code designed to perform a particular task. Why Other Options Are Incorrect: A: Variables store data. B: Loops repeat code. D: Conditions evaluate logic."
    },
    {
        "question": "Which data structure is used to store information about the source program constructs?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Tree",
            "B": "Stack",
            "C": "2d-array",
            "D": "Queue"
        },
        "answer": "A",
        "explanation": "Compilers use Syntax Trees (Parse Trees or Abstract Syntax Trees) to represent the hierarchical structure of source code. Why Other Options Are Incorrect: B, C, D: These do not naturally represent the hierarchical nesting of program constructs."
    },
    {
        "question": "In a classical waterfall model, Which phase precedes the design phase?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Requirement analysis and specification",
            "B": "Feasibility study",
            "C": "Maintenance",
            "D": "Coding and unit testing"
        },
        "answer": "A",
        "explanation": "In the Waterfall model, Requirements must be fully analyzed and specified before System Design can begin. Why Other Options Are Incorrect: B: Feasibility comes before Requirements. C & D: Maintenance and Coding come after Design."
    },
    {
        "question": "Which system requirement specification includes human computer interface issues from the system?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Non-functional requirements of the system",
            "B": "Goals of implementation",
            "C": "Functional requirements of the system",
            "D": "System testing"
        },
        "answer": "A",
        "explanation": "Non-functional requirements (NFRs) describe how the system works, including usability, interface design, performance, and security. Why Other Options Are Incorrect: C: Functional requirements describe what the system does. B & D: These are project goals or phases, not requirement types."
    },
    {
        "question": "Which of the following is false in Data structures and algorithms?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "A tree is connected graph",
            "B": "A tree contains a cycle.",
            "C": "A tree with n nodes contains (n-1) edges",
            "D": "Tree is a non-linear data structure."
        },
        "answer": "B",
        "explanation": "By definition, a tree is an acyclic connected graph. It cannot contain a cycle. Why Other Options Are Incorrect: A, C, D: These are all true properties of trees."
    },
    {
        "question": "Which of the following is the top-level object?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Document object",
            "B": "Window Object",
            "C": "Root Object",
            "D": "JavaScript Object"
        },
        "answer": "B",
        "explanation": "In client-side JavaScript, the window object represents the browser window and is the global object containing all other objects (like document). Why Other Options Are Incorrect: A: document is a property of window. C & D: These are not the specific top-level browser objects."
    },
    {
        "question": "What is the role of a database administrator (DBA)?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Developing front-end application",
            "B": "Writing complex SQL queries",
            "C": "Managing and maintaining databases",
            "D": "Designing user interfaces for database"
        },
        "answer": "C",
        "explanation": "A DBA is responsible for the performance, integrity, security, and maintenance of the database system. Why Other Options Are Incorrect: A, B, D: These are typically tasks for Software Developers or Data Analysts, though a DBA may write queries, their primary role is management."
    },
    {
        "question": "In MySQL architecture, the function of the ___ is to keep copies of data for retrieval later, in case of a loss of data.",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Recovery manager",
            "B": "Transaction manager",
            "C": "Query Engine",
            "D": "Buffer manager"
        },
        "answer": "A",
        "explanation": "The Recovery Manager handles logs and backups to restore data after a crash or failure. Why Other Options Are Incorrect: B: Transaction manager handles ACID properties. C: Query Engine parses and executes SQL. D: Buffer manager handles caching in memory."
    },
    {
        "question": "Which database design concept is commonly used in online gaming platforms to handle real-time interactions between players?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Partitioning",
            "B": "Replication",
            "C": "NoSQL database",
            "D": "Distributed databases"
        },
        "answer": "C",
        "explanation": "NoSQL databases (like Redis or Cassandra) are often preferred in gaming for high-speed, real-time data handling and scalability compared to traditional SQL. Why Other Options Are Incorrect: A, B, D: These are techniques or architectures that can be used with various DB types, but NoSQL is the specific category often chosen for this use case."
    },
    {
        "question": "The simple strategy in which the root node is expanded first, then all successors of the root node are expanded next, then their successors, and so on which is Expand the tree layer by layer. refers to:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Greedy best-first search",
            "B": "Depth-first search (DFS)",
            "C": "Breadth-first search (BFS)",
            "D": "Depth limited search (DLS)"
        },
        "answer": "C",
        "explanation": "Breadth-First Search (BFS) explores all neighbor nodes at the present depth prior to moving on to the nodes at the next depth level. Why Other Options Are Incorrect: B: DFS goes deep into one branch before backtracking. A: Greedy uses heuristics to choose the next node."
    },
    {
        "question": "Which of the following is not true about interface?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "An Interface specifies what operations are allowed but not how they are performed",
            "B": "All interface members must be public",
            "C": "Interfaces can be instantiated and implemented by classes",
            "D": "An interface declaration begins with the keyword interface"
        },
        "answer": "C",
        "explanation": "Interfaces cannot be instantiated directly (you cannot do new InterfaceName()). They must be implemented by a class. Why Other Options Are Incorrect: A, B, D: These are true characteristics of interfaces in languages like Java."
    },
    {
        "question": "Which of the following is not true about PHP GET, POST and REQUEST methods?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Information sent from a form with the GET method is visible to everyone",
            "B": "The POST method has restriction on data size to be sent",
            "C": "Information sent from a form with the POST method is visible to others",
            "D": "REQUEST methods can be used to get the result from form data sent with both the GET and POST methods"
        },
        "answer": "C",
        "explanation": "POST data is sent in the HTTP request body, not the URL, so it is not visible in the browser address bar or server logs in the same way GET is. Why Other Options Are Incorrect: A: GET appends data to the URL, making it visible. B: POST does have size limits (configured in php.ini). D: $_REQUEST accesses both GET and POST data."
    },
    {
        "question": "Which of the following is not true about constructor in Java?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Constructors can specify parameters but not return types",
            "B": "Java not requires a constructor call for every object that's created",
            "C": "If a class does not define constructors, the compiler provides a default constructor",
            "D": "A constructor must have the same name as the class itself"
        },
        "answer": "B",
        "explanation": "Every object creation in Java involves a constructor call. If not explicitly defined, the default constructor is called implicitly. Why Other Options Are Incorrect: A, C, D: These are all true rules regarding Java constructors."
    },
    {
        "question": "What is the purpose of normalization in database design?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "To create complex relationships between tables",
            "B": "To reduce redundancy and improve data integrity",
            "C": "To speed up query performance",
            "D": "To encrypt sensitive data"
        },
        "answer": "B",
        "explanation": "Normalization organizes data to minimize duplication (redundancy) and ensure data dependencies make sense (integrity). Why Other Options Are Incorrect: C: Normalization can sometimes slow down reads due to joins. D: Encryption is a security measure, unrelated to normalization."
    },
    {
        "question": "Which database concept is commonly used in e-commerce platforms to efficiently store and Retrieve customer order information?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Indexing",
            "B": "Normalization",
            "C": "Denormalization",
            "D": "Partitioning"
        },
        "answer": "A",
        "explanation": "Indexing is critical for quickly retrieving specific records (like Order IDs) from large tables. Why Other Options Are Incorrect: B: Normalization structures the data but doesn't inherently speed up retrieval. C: Denormalization trades integrity for read speed in specific cases. D: Partitioning splits large tables but indexing is the primary retrieval speedup."
    },
    {
        "question": "A module is said to have logical cohesion, if:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "It performs a set of tasks that relate to each other very loosely",
            "B": "All elements of the module depend on their interface complexity",
            "C": "All the function of the module are executed within the same time span",
            "D": "All elements of the module perform similar operation"
        },
        "answer": "D",
        "explanation": "Logical cohesion means elements are grouped because they logically perform similar functions (e.g., all input operations), even if called differently. Why Other Options Are Incorrect: A: Loosely related tasks suggest Coincidental cohesion. C: Same time span suggests Temporal cohesion."
    },
    {
        "question": "What is the primary key in a relational database?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "An index on a non-unique column",
            "B": "A foreign key from another table",
            "C": "A key used for encryption",
            "D": "A unique identifier for each row in a table"
        },
        "answer": "D",
        "explanation": "A Primary Key uniquely identifies each record in a table and cannot contain NULL values. Why Other Options Are Incorrect: A: Primary keys must be unique. B: Foreign keys link to other tables. C: Encryption keys are for security."
    },
    {
        "question": "When to use the spiral model?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "When it is too risky to develop the overall system as one block.",
            "B": "Where business modeling is clearly understood and in use.",
            "C": "When the requirements are unstable and constantly changing.",
            "D": "When the requirements are understood in the early stages but can change during the project's life cycle."
        },
        "answer": "C",
        "explanation": "The Spiral model is risk-driven and iterative, making it ideal for large, complex projects with unstable or changing requirements. Why Other Options Are Incorrect: D: This describes Iterative Waterfall better. Spiral is specifically for high risk/change."
    },
    {
        "question": "Which one of the following is not an I/O command?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Issue command",
            "B": "Status command",
            "C": "Control command",
            "D": "Output data command"
        },
        "answer": "B",
        "explanation": "In standard I/O organization, commands typically involve Control, Data, or Status reading, but \"Status command\" is not typically classified as an I/O command issued to the device in the same way as Control or Data. Note: This question depends on specific architecture taxonomy, but Status is usually a read operation, not a command. Why Other Options Are Incorrect: A, C, D: These are standard types of I/O interactions."
    },
    {
        "question": "Which one of the following terms refers to the techniques used for deciphering a cipher text without any knowledge Enciphering mechanism involved?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Cryptography",
            "B": "Cryptanalysis",
            "C": "Cryptology",
            "D": "Decryption"
        },
        "answer": "B",
        "explanation": "Cryptanalysis is the study of analyzing information systems to study the hidden aspects of the systems, often to break encryption without the key. Why Other Options Are Incorrect: A: Cryptography is creating secure communication. D: Decryption implies having the key."
    },
    {
        "question": "What is segmentation in memory management?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Dividing memory into fixed-size partitions",
            "B": "Dividing memory into variable-size segments",
            "C": "Swapping processes between memory and disk",
            "D": "Allocating memory dynamically"
        },
        "answer": "B",
        "explanation": "Segmentation divides memory into logical segments (code, stack, heap) of variable sizes based on the program's structure. Why Other Options Are Incorrect: A: Fixed-size partitions refer to Paging. C: Swapping is a different memory management technique."
    },
    {
        "question": "Which OSI layer performs segmentation of large data into smaller packets?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Network Layer",
            "B": "Data Link Layer",
            "C": "Transport Layer",
            "D": "Application Layer"
        },
        "answer": "C",
        "explanation": "The Transport Layer (Layer 4) is responsible for segmentation and reassembly of data streams (e.g., TCP segments). Why Other Options Are Incorrect: A: Network Layer handles logical addressing and routing (Packets). B: Data Link handles frames."
    },
    {
        "question": "What is the primary key in a relational database?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "An index on a non-unique column",
            "B": "A foreign key from another table",
            "C": "A key used for encryption",
            "D": "A unique identifier for each row in a table"
        },
        "answer": "D",
        "explanation": "See Question 45. A Primary Key uniquely identifies rows."
    },
    {
        "question": "When to use the spiral model?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "When it is too risky to develop the overall system as one block.",
            "B": "Where business modeling is clearly understood and in use.",
            "C": "When the requirements are unstable and constantly changing.",
            "D": "When the requirements are understood in the early stages but can change during the project's life cycle."
        },
        "answer": "C",
        "explanation": "See Question 46. The Spiral model is best suited for high-risk projects with evolving requirements. Note: The original source text had an incorrect answer key for this duplicate question; it has been corrected here."
    },
    {
        "question": "Which one of the following is not a component of communication?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Source",
            "B": "Destination",
            "C": "Distance",
            "D": "Medium"
        },
        "answer": "C",
        "explanation": "The fundamental components of communication are Source, Destination, Medium, Message, and Protocol. Distance is a physical property, not a component. Why Other Options Are Incorrect: A, B, D: These are essential for any communication system to function."
    },
    {
        "question": "What role does machine learning play in understanding human perception?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Machine learning has no relevance to understanding human perception",
            "B": "Machine learning only focuses on logical reasoning and decision-making",
            "C": "Machine learning is not capable of analyzing perceptual data",
            "D": "Machine learning helps in simulating human perception through neural networks"
        },
        "answer": "D",
        "explanation": "Deep learning and neural networks are used to simulate human perception tasks like computer vision and speech recognition. Why Other Options Are Incorrect: A, B, C: These statements are false; ML is heavily used in perceptual tasks."
    },
    {
        "question": "Which software engineering principles are used to help reduce the programming complexity?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Functional and Non-functional",
            "B": "Abstraction and decomposition",
            "C": "Structured and unstructured",
            "D": "Object oriented design"
        },
        "answer": "B",
        "explanation": "Abstraction (hiding details) and Decomposition (breaking problems into smaller parts) are fundamental principles for managing complexity. Why Other Options Are Incorrect: A: These are requirement types. D: OOD uses abstraction/decomposition, but B is the core principle."
    },
    {
        "question": "Which part of the computer system is responsible for converting machine processed data to different formats that are understandable by user?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Storage unit",
            "B": "Communication components",
            "C": "Input unit",
            "D": "Output unit"
        },
        "answer": "D",
        "explanation": "Output devices (monitors, printers) convert binary machine data into human-readable information (text, images). Why Other Options Are Incorrect: C: Input units convert human data to machine data. A: Storage holds data."
    },
    {
        "question": "Which of the following is not a component of Turing Machine?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Tape",
            "B": "Stack",
            "C": "Read-write head",
            "D": "Control unit"
        },
        "answer": "B",
        "explanation": "A Turing Machine consists of an infinite tape, a read/write head, and a control unit. A Stack is a component of a Pushdown Automata. Why Other Options Are Incorrect: A, C, D: These are the fundamental components of a Turing Machine."
    },
    {
        "question": "Which analysis case calculate the upper bound on running time of an algorithm?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Average case",
            "B": "Worst case",
            "C": "Best case",
            "D": "Optimal case"
        },
        "answer": "B",
        "explanation": "Worst-case analysis provides the upper bound (Big O), guaranteeing the algorithm will not take longer than this time. Why Other Options Are Incorrect: C: Best case is the lower bound. A: Average case is the expected time."
    },
    {
        "question": "A diagram that shows the static structure of an object-oriented model: the object classes, their internal structure and the relationships in which they participate are called?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Activity diagram",
            "B": "Sequence diagrams",
            "C": "Class diagrams",
            "D": "Deployment diagrams"
        },
        "answer": "C",
        "explanation": "Class diagrams are the main static structure diagrams in UML, showing classes, attributes, operations, and relationships. Why Other Options Are Incorrect: A: Activity diagrams show workflows. B: Sequence diagrams show dynamic interactions over time."
    },
    {
        "question": "When can we say two grammars are equivalent?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "When the language derived from one of the grammars become the subset of the other",
            "B": "When the languages represented by both grammars are the same",
            "C": "When the alphabets of the two grammars are the same",
            "D": "When a single string is member of the language represented by both grammars"
        },
        "answer": "B",
        "explanation": "Two grammars are equivalent if and only if they generate the exact same set of strings (language). Why Other Options Are Incorrect: A: Subset implies one is smaller, not equivalent. C: Same alphabet doesn't guarantee same rules."
    },
    {
        "question": "Which OOP concept allow object different classes to be treated as objects of a common Superclass?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Abstraction",
            "B": "Encapsulation",
            "C": "Polymorphism",
            "D": "Inheritance"
        },
        "answer": "C",
        "explanation": "Polymorphism allows objects of different subclasses to be treated uniformly as objects of their common superclass. Why Other Options Are Incorrect: D: Inheritance creates the relationship, Polymorphism utilizes it."
    },
    {
        "question": "In computer networking, refers to how various nodes, devices, and connections on your network are physically or logically arranged in relation to each other:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Network installation",
            "B": "Network protocol",
            "C": "Network topology",
            "D": "Network layer"
        },
        "answer": "C",
        "explanation": "Topology defines the layout (Star, Bus, Ring, Mesh) of the network. Why Other Options Are Incorrect: B: Protocols are rules of communication. D: Layer refers to OSI model levels."
    },
    {
        "question": "The elements must be in sorted order in case of:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Quick search",
            "B": "Selection search",
            "C": "Binary search",
            "D": "Linear search"
        },
        "answer": "C",
        "explanation": "Binary search algorithms rely on dividing the search interval in half, which requires the data to be sorted. Why Other Options Are Incorrect: D: Linear search works on unsorted data. A & B: These are typically sorting algorithms, not search algorithms requiring sorted input."
    },
    {
        "question": "Which scheduling algorithm is commonly associated with the concept of aging, where the priority of a task increases the longer it waits in the ready queue?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Round Robin (RR)",
            "B": "Shortest remaining time first (SRTF)",
            "C": "Shortest job Next (SJN)",
            "D": "Priority scheduling"
        },
        "answer": "D",
        "explanation": "Aging is a technique used in Priority Scheduling to prevent starvation by gradually increasing the priority of waiting processes. Why Other Options Are Incorrect: A: RR uses time slices, not priority aging. B & C: Based on burst time, not wait time priority."
    },
    {
        "question": "Which one the following cryptography system uses the same key for encryption and decryption?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Public key cryptography",
            "B": "Symmetric cryptography",
            "C": "Asymmetric cryptography",
            "D": "Parallel cryptography"
        },
        "answer": "B",
        "explanation": "Symmetric cryptography (e.g., AES, DES) uses a single shared secret key for both encryption and decryption. Why Other Options Are Incorrect: A & C: Asymmetric/Public key cryptography uses a pair of keys (public and private)."
    },
    {
        "question": "What would be the asymptotic time complexity to add a node at the end of singly linked list, if the pointer is initially pointing to the head of the list?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "θ(1)",
            "B": "O(1)",
            "C": "θ(n)",
            "D": "O(n)"
        },
        "answer": "D",
        "explanation": "To add to the end, you must traverse from the head to the tail, which takes O(n) time. If you had a tail pointer, it would be O(1). Why Other Options Are Incorrect: A & B: O(1) is only possible with direct access to the tail."
    },
    {
        "question": "Which SQL command is used to modify existing data in a table?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "MODIFY",
            "B": "ALTER",
            "C": "UPDATE",
            "D": "CHANGE"
        },
        "answer": "C",
        "explanation": "The UPDATE statement is used to modify existing records in a table. Why Other Options Are Incorrect: B: ALTER modifies the table structure (schema), not the data. A & D: Not standard SQL commands for data modification."
    },
    {
        "question": "When is the appropriate time to shut down a system?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Using regular schedules",
            "B": "For maintenance and upgrade",
            "C": "When there is a failure",
            "D": "To check for security alerts"
        },
        "answer": "B",
        "explanation": "Planned shutdowns are typically performed for scheduled maintenance, hardware upgrades, or patching. Why Other Options Are Incorrect: C: A failure causes an unplanned shutdown. D: Security checks usually don't require full shutdown."
    },
    {
        "question": "Which one of the following is not a static check?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Memory access errors",
            "B": "A break instruction that is not in enclosing statement",
            "C": "Uniqueness checks like redefined variables",
            "D": "Type checking for compatibility"
        },
        "answer": "A",
        "explanation": "Memory access errors (like segmentation faults) typically occur at runtime (dynamic), whereas static checks happen during compilation. Why Other Options Are Incorrect: B, C, D: These can all be detected by a compiler before execution."
    },
    {
        "question": "In which phase of the compilation process does the source program get broken into its constituent parts?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Syntax analysis",
            "B": "Synthesis",
            "C": "Semantic analysis",
            "D": "Lexical analysis"
        },
        "answer": "D",
        "explanation": "Lexical Analysis (Scanning) is the first phase, where source code is read and broken into tokens (constituent parts). Why Other Options Are Incorrect: A: Syntax analysis parses tokens into a tree. C: Semantic analysis checks meaning."
    },
    {
        "question": "One of the following is not characteristics of Java?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Java is platform independent",
            "B": "Java is difficult to learn",
            "C": "Java is architecture neutral",
            "D": "Java is object oriented"
        },
        "answer": "B",
        "explanation": "Java was designed to be simple and easy to learn (removing pointers, operator overloading, etc.). Why Other Options Are Incorrect: A, C, D: These are core design goals and features of Java."
    },
    {
        "question": "Which layer of the OSI model ensures that the whole message (group of packets) arrives to the destination intact and in order?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Session layer",
            "B": "Network layer",
            "C": "Transport layer",
            "D": "Data link layer"
        },
        "answer": "C",
        "explanation": "The Transport Layer (e.g., TCP) provides reliable delivery, error correction, and flow control to ensure完整 message delivery. Why Other Options Are Incorrect: B: Network layer handles individual packet routing. D: Data link handles node-to-node frame delivery."
    },
    {
        "question": "The amount of memory needs to run to completion is known as:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Time complexity",
            "B": "Best case",
            "C": "Worst case",
            "D": "Space complexity"
        },
        "answer": "D",
        "explanation": "Space complexity measures the amount of memory space required by an algorithm as a function of the input size. Why Other Options Are Incorrect: A: Time complexity measures execution time."
    },
    {
        "question": "The E-R data model is based on a perception of the real world that consists of a set of basic objects called?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Attributes",
            "B": "Entities",
            "C": "Objects",
            "D": "Classes"
        },
        "answer": "B",
        "explanation": "The Entity-Relationship (ER) model views the world as Entities (objects) and Relationships between them. Why Other Options Are Incorrect: A: Attributes describe entities. C & D: Terms more common in OOP."
    },
    {
        "question": "The first step in access control is:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Audit",
            "B": "Accreditation",
            "C": "Authentication",
            "D": "Authorization"
        },
        "answer": "C",
        "explanation": "Authentication (verifying identity) must happen before Authorization (granting permissions). Why Other Options Are Incorrect: D: Authorization comes second. A: Audit is logging/monitoring."
    },
    {
        "question": "One of the following is not true about the Inheritance?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Allows programmers to customize with actually modifying the original class (the superclass).",
            "B": "A feature that allow us to drive class from another class.",
            "C": "The subclass can add variable, but cannot redefine them.",
            "D": "The derived class (subclass) is allowed to methods or redefine them."
        },
        "answer": "C",
        "explanation": "Subclasses can redefine (override/hide) variables and methods of the superclass. Why Other Options Are Incorrect: A, B, D: These are true characteristics of inheritance."
    },
    {
        "question": "Recursion is a method in which the solution of a problem depends on:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Larger instances of the same problem",
            "B": "Smaller instances of the same problem",
            "C": "Smaller instances of different problems",
            "D": "Larger instances of different problems"
        },
        "answer": "B",
        "explanation": "Recursion solves a problem by breaking it down into smaller instances of the same problem until a base case is reached. Why Other Options Are Incorrect: A: Larger instances would lead to infinite growth. C & D: Recursion requires the same problem type."
    },
    {
        "question": "In asymmetric cryptography, the message is decrypted using:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Receiver's public key",
            "B": "Receiver's private key",
            "C": "Sender's public key",
            "D": "Sender's private key"
        },
        "answer": "B",
        "explanation": "In asymmetric encryption, the sender encrypts with the Receiver's Public Key, and only the Receiver's Private Key can decrypt it. Why Other Options Are Incorrect: A: Public keys are for encryption (or verifying signatures). D: Sender's private key is used for signing, not decrypting messages sent to them."
    },
    {
        "question": "A PC obtains its IP address from a DHCP server. If the PC is taken off the network for repair, what happens to the IP address configuration?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "The IP address is returned to the pool for reuse when the lease expires",
            "B": "The configuration is permanent and nothing changes.",
            "C": "The configuration is held by the server to be reissued when the PC is returned.",
            "D": "The address lease is automatically renewed until the PC is returned."
        },
        "answer": "A",
        "explanation": "DHCP leases are temporary. If the client goes offline and the lease expires, the server reclaims the IP for other users. Why Other Options Are Incorrect: B: DHCP is dynamic, not permanent. D: The client must be online to renew the lease."
    },
    {
        "question": "What is a characteristic feature of round-robin scheduling in both preemptive and non-preemptive forms?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "It guarantees fairness by providing each task with an equal time slice.",
            "B": "It favors short tasks over long tasks.",
            "C": "It assigns priorities to tasks based on their relative importance.",
            "D": "It always selects the task with the shortest remaining time."
        },
        "answer": "A",
        "explanation": "Round Robin assigns a fixed time quantum to each process in a cyclic order, ensuring fairness. Why Other Options Are Incorrect: B & D: These describe Shortest Job/Remaining Time algorithms. C: This describes Priority Scheduling."
    },
    {
        "question": "Which function of modern operating systems involves managing hardware resources such as CPU, memory, and I/O devices?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Process management",
            "B": "File management",
            "C": "Device management",
            "D": "Security management"
        },
        "answer": "A",
        "explanation": "Process Management is the core function that handles CPU scheduling, memory allocation for processes, and coordination of I/O. Why Other Options Are Incorrect: C: Device management is specific to drivers/peripherals, but Process Management covers the broader resource allocation including CPU/Memory."
    },
    {
        "question": "Which one of the following terms refers to the machine on which the requested resource is stored?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Query",
            "B": "Host",
            "C": "Port",
            "D": "Protocol"
        },
        "answer": "B",
        "explanation": "A Host is a computer or device on a network that stores resources and provides services. Why Other Options Are Incorrect: A: Query is a request. C: Port is a communication endpoint. D: Protocol is a set of rules."
    },
    {
        "question": "Why heuristic (A) search method?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "To find the path with the non-optimal searches from node to the goal node.",
            "B": "To speed up search and edge lengths to compute optimal paths.",
            "C": "To find the path with the maximum distance from the start node to the goal node.",
            "D": "To find the path with the maximum cost from the start node to the goal node."
        },
        "answer": "B",
        "explanation": "A* combines actual path cost with a heuristic estimate to find the optimal path efficiently. Why Other Options Are Incorrect: A: A* aims for optimal paths. C & D: We usually want minimum cost/distance, not maximum."
    },
    {
        "question": "When encountering a syntax error in code, what is the first step you should take to solve it?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Use a debugger tool",
            "B": "Rewrite the entire code",
            "C": "Check the code for typos or incorrect syntax",
            "D": "Ignore the error and continue execution"
        },
        "answer": "C",
        "explanation": "Syntax errors prevent compilation. The first step is to read the error message and check for typos or missing symbols. Why Other Options Are Incorrect: A: Debuggers are for runtime logic errors. D: Code cannot run with syntax errors."
    },
    {
        "question": "Which one of the following disk interfaces is used as a standard interface for PC?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "SCSI",
            "B": "IDE",
            "C": "iSCSI",
            "D": "USB"
        },
        "answer": "B",
        "explanation": "IDE (Integrated Drive Electronics), also known as PATA, was the long-standing standard interface for PC hard drives (now largely replaced by SATA). Why Other Options Are Incorrect: A: SCSI is typically for servers. C: iSCSI is for network storage. D: USB is for external peripherals."
    },
    {
        "question": "Which one of the following is an efficient top-down parser?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Non-recursive predictive parser",
            "B": "Shift-reduce parser",
            "C": "LR parser",
            "D": "Recursive-descent parser"
        },
        "answer": "A",
        "explanation": "Non-recursive predictive parsers (LL parsers) are efficient top-down parsers that do not require backtracking. Why Other Options Are Incorrect: B & C: These are bottom-up parsers. D: Recursive-descent can be less efficient due to recursion overhead."
    },
    {
        "question": "Which of the following methods can be used to refresh a webpage?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Location.relocate",
            "B": "Window.referesh",
            "C": "Window. Relocate",
            "D": "Location.Reload"
        },
        "answer": "D",
        "explanation": "In JavaScript, location.reload() is the standard method to refresh the current URL. Why Other Options Are Incorrect: A, B, C: These are not valid JavaScript methods."
    },
    {
        "question": "___ is a system that monitors traffic into and out of a network and automatically alerts personnel when suspicious traffic occur, indicating a possible unauthorized intrusion attempt.",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Router",
            "B": "Anti-virus software",
            "C": "Firewall",
            "D": "IDS"
        },
        "answer": "D",
        "explanation": "An Intrusion Detection System (IDS) monitors traffic for suspicious activity and alerts administrators. Why Other Options Are Incorrect: C: A Firewall blocks traffic based on rules but doesn't necessarily analyze for intrusions deeply. B: Anti-virus scans files for malware."
    },
    {
        "question": "In computers, subtraction is carried out generally by:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "1's complement method",
            "B": "2's complement method",
            "C": "BCD subtraction method",
            "D": "Signed magnitude method"
        },
        "answer": "B",
        "explanation": "Computers use 2's complement arithmetic because it allows subtraction to be performed using addition circuitry and handles zero uniquely. Why Other Options Are Incorrect: A: 1's complement has two representations for zero. D: Signed magnitude is complex for arithmetic logic."
    },
    {
        "question": "If a problem can be solved by combining optimal solutions to non-overlapping problems, the strategy is called:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Dynamic programming",
            "B": "Divide and conquer",
            "C": "Recursion",
            "D": "Greedy"
        },
        "answer": "B",
        "explanation": "Divide and Conquer breaks problems into independent (non-overlapping) subproblems (e.g., Merge Sort). Why Other Options Are Incorrect: A: Dynamic Programming is for overlapping subproblems. D: Greedy makes locally optimal choices."
    },
    {
        "question": "Person A sends a message to person B. while the message is transmitted; person C has gained an access to the message. Which category of an attack is performed by person C?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Interception",
            "B": "Interruption",
            "C": "Fabrication",
            "D": "Modification"
        },
        "answer": "A",
        "explanation": "Interception involves unauthorized access to data (confidentiality breach). Why Other Options Are Incorrect: B: Interruption is availability loss. C: Fabrication is adding fake data. D: Modification is altering data."
    },
    {
        "question": "Which command in Microsoft windows will allow you to verify your IP address, subnet mask, default gateway, and MAC address?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "C:>ipconfig",
            "B": "C:>ping",
            "C": "C:>ipstatus",
            "D": "C:>ipconfig /all"
        },
        "answer": "D",
        "explanation": "ipconfig /all displays the full TCP/IP configuration including physical (MAC) addresses. Why Other Options Are Incorrect: A: ipconfig alone shows only basic IP info. B: ping tests connectivity."
    },
    {
        "question": "If an algorithm has a running time function of 3n^2 + 7n + 12 What will be the complexity class of the running time?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Exponential",
            "B": "Constant",
            "C": "Polynomial",
            "D": "Linear"
        },
        "answer": "C",
        "explanation": "The dominant term is n^2, which makes it a Polynomial time complexity (specifically Quadratic). Why Other Options Are Incorrect: D: Linear is O(n). A: Exponential is O(2^n)."
    },
    {
        "question": "Out of the following life cycle models which one can be considered as the most general model, and the others as specialization of it?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Iterative waterfall Model",
            "B": "Spiral Model",
            "C": "Classical waterfall Model",
            "D": "Prototyping Model"
        },
        "answer": "B",
        "explanation": "The Spiral model is considered a general meta-model that encompasses iteration, risk analysis, and phases found in other models. Why Other Options Are Incorrect: A, C, D: These are more specific approaches compared to the risk-driven generality of Spiral."
    },
    {
        "question": "In which network topology should every computer have N-1 I/O ports when there are N number of computers in the network?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Ring",
            "B": "Mesh",
            "C": "Bus",
            "D": "Star"
        },
        "answer": "B",
        "explanation": "In a Full Mesh topology, every node is connected to every other node, requiring N-1 ports per node. Why Other Options Are Incorrect: A: Ring requires 2 ports. D: Star requires 1 port to the hub."
    },
    {
        "question": "Which one of the following is the output of syntax analysis phase?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Pattern",
            "B": "Syntax tree",
            "C": "Abstract syntax tree",
            "D": "Annotated parse tree"
        },
        "answer": "B",
        "explanation": "Syntax analysis (parsing) produces a Parse Tree (Syntax Tree) representing the grammatical structure. Why Other Options Are Incorrect: C: AST is a simplified version often created later. D: Annotated trees come after semantic analysis."
    },
    {
        "question": "If a sequence of operations -push (1), push (2), pop, push(1), push(2), pop, pop, pop, push(2), pop are performed on a stack, the sequence of popped out values are:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "2,2,1,2,2",
            "B": "2,1,2,2,2",
            "C": "2,2,1,1,2",
            "D": "2,1,2,2,1"
        },
        "answer": "C",
        "explanation": "Push(1) → [1]\\nPush(2) → [1, 2]\\nPop → 2 (Stack: [1])\\nPush(1) → [1, 1]\\nPush(2) → [1, 1, 2]\\nPop → 2 (Stack: [1, 1])\\nPop → 1 (Stack: [1])\\nPop → 1 (Stack: [])\\nPush(2) → [2]\\nPop → 2 (Stack: [])\\nResult: 2, 2, 1, 1, 2. Why Other Options Are Incorrect: A, B, D: Do not match the stack trace."
    },
    {
        "question": "Which class of languages is most suited to be represented by pushdown automata?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Regular language",
            "B": "Recursively enumerable",
            "C": "Unrestricted language",
            "D": "Context free language"
        },
        "answer": "D",
        "explanation": "Pushdown Automata (PDA) have the computational power to recognize Context-Free Languages (CFL). Why Other Options Are Incorrect: A: Regular languages are recognized by Finite Automata. B: Recursively enumerable languages are recognized by Turing Machines."
    },
    {
        "question": "Which tool is used to collect codes separately compiled or assembled in different object files into a file that is directly executable?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Resolver",
            "B": "Assembler",
            "C": "Linker",
            "D": "Loader"
        },
        "answer": "C",
        "explanation": "The Linker combines multiple object files and libraries into a single executable program, resolving external symbols. Why Other Options Are Incorrect: B: Assembler converts assembly to object code. D: Loader puts the executable into memory for running."
    }

]
questions_cs_2017 = [
    {
        "question": "How does AI contribute to gaining insight into human intelligence?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "By replicating human cognitive processes exactly.",
            "B": "By relying solely on predetermined rules and algorithms.",
            "C": "By analyzing large datasets to uncover patterns and correlations.",
            "D": "By disregarding the complexities of human cognition."
        },
        "answer": "C",
        "explanation": "AI systems, particularly machine learning and deep learning models, process vast datasets to identify patterns, correlations, and behavioral trends that mirror human cognitive processes. By comparing AI decision-making pathways with human performance on similar tasks, researchers gain insights into learning mechanisms, reasoning strategies, and problem-solving approaches. This computational modeling approach allows for hypothesis testing about human cognition at scales impossible through traditional psychological methods alone."
    },
    {
        "question": "If a problem can be broken into sub-problems that are reused several times, the problem possesses which property?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Memorization",
            "B": "Optimal substructure",
            "C": "Greedy",
            "D": "Overlapping sub-problems"
        },
        "answer": "D",
        "explanation": "Overlapping sub-problems is a fundamental characteristic of problems suitable for dynamic programming optimization. When a recursive solution repeatedly solves identical subproblems, storing (memozing) previously computed results avoids redundant calculations, dramatically improving time complexity from exponential to polynomial. For example, in computing Fibonacci numbers recursively, fib(5) calls fib(3) multiple times; memoization stores fib(3)'s result after first computation. This property, combined with optimal substructure, defines the applicability of dynamic programming techniques."
    },
    {
        "question": "In knowledge representation (KR), how do we represent \"how to drive a car\"?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Declarative knowledge",
            "B": "Transition knowledge",
            "C": "Procedural knowledge",
            "D": "Information knowledge"
        },
        "answer": "C",
        "explanation": "Procedural knowledge represents \"how to\" perform tasks through sequences of actions, rules, and skills. Driving involves conditional procedures: \"IF traffic light is red THEN stop,\" \"WHILE turning, check mirrors,\" etc. This contrasts with declarative knowledge (facts like \"speed limit is 60 mph\"). In AI systems, procedural knowledge is often encoded as production rules, scripts, or neural network policies. Understanding this distinction is crucial for expert systems, robotics, and cognitive modeling where action sequences must be represented and executed."
    },
    {
        "question": "What is the difference between OLTP and OLAP databases?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "OLTP databases store historical data, while OLAP databases store real-time data.",
            "B": "OLTP databases are optimized for read-heavy workloads, while OLAP databases are optimized for write-heavy workloads.",
            "C": "OLTP databases are used for online transaction processing, while OLAP databases are used for online analytical processing.",
            "D": "OLTP databases are used for online analytical processing, while OLAP databases are used for online transaction processing."
        },
        "answer": "C",
        "explanation": "OLTP (Online Transaction Processing) systems handle high-volume, short atomic transactions (INSERT, UPDATE, DELETE) with emphasis on data integrity, concurrency, and fast response times (e.g., banking transactions, e-commerce orders). They use normalized schemas to minimize redundancy. OLAP (Online Analytical Processing) systems support complex queries, data mining, and business intelligence on historical, aggregated data from multiple sources. They use denormalized schemas (star/snowflake) and columnar storage for fast analytical queries. Understanding this distinction is critical for database architecture decisions in enterprise systems."
    },
    {
        "question": "Which ACID property ensures that a transaction either completes in its entirety or has no effect at all?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Atomicity",
            "B": "Durability",
            "C": "Consistency",
            "D": "Isolation"
        },
        "answer": "A",
        "explanation": "Atomicity guarantees the \"all-or-nothing\" execution of database transactions. If any operation within a transaction fails, the entire transaction is rolled back using undo logs, leaving the database in its pre-transaction state. This prevents partial updates that could violate data integrity (e.g., money debited from one account but not credited to another). Implementation typically uses write-ahead logging (WAL) and two-phase commit protocols. Atomicity is foundational for reliable financial systems, inventory management, and any application requiring data consistency across multiple operations."
    },
    {
        "question": "What is the primary objective of reinforcement learning in artificial intelligence?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "To mimic human decision-making processes",
            "B": "To categorize data into predefined classes or clusters",
            "C": "To identify patterns and correlations in data",
            "D": "To maximize cumulative reward through sequential decision-making"
        },
        "answer": "D",
        "explanation": "Reinforcement Learning (RL) trains agents to make sequences of decisions by interacting with an environment to maximize expected cumulative reward (return). Unlike supervised learning (labeled data) or unsupervised learning (pattern discovery), RL uses trial-and-error with reward signals. Key components: state space, action space, reward function, and policy. Applications include robotics (learning motor control), game AI (AlphaGo), and autonomous systems. The Markov Decision Process (MDP) framework mathematically formalizes RL problems, with algorithms like Q-learning and policy gradients finding optimal policies."
    },
    {
        "question": "If an optimal solution can be created for a problem by constructing optimal solutions for its subproblems, the problem possesses which property?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Greedy",
            "B": "Optimal substructure",
            "C": "Memorization",
            "D": "Overlapping sub-problems"
        },
        "answer": "B",
        "explanation": "Optimal substructure means an optimal solution to a problem contains optimal solutions to its sub-problems. This property enables dynamic programming and greedy algorithms. For example, in the shortest path problem: if the shortest path from A → C passes through B, then the sub-path A → B must also be shortest. This allows building solutions bottom-up. However, optimal substructure alone isn't sufficient for dynamic programming; overlapping sub-problems are also needed to justify memoization. Recognizing this property is essential for selecting appropriate algorithmic strategies."
    },
    {
        "question": "One of the following is not the main advantage of multiprogramming?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Copying one's programs or data; using system resources (CPU, memory, disk space, peripherals) without proper accounting.",
            "B": "The CPU switches from program to program, running each for tens or hundreds of milliseconds.",
            "C": "Attempts to increase CPU utilization by always having something for the CPU to execute.",
            "D": "Makes efficient use of the CPU by overlapping the demands for the CPU and its I/O devices from various users."
        },
        "answer": "A",
        "explanation": "A describes unauthorized resource usage (a security violation), not a benefit of multiprogramming. True advantages: (1) Increased CPU utilization by keeping CPU busy while some processes wait for I/O; (2) Improved system throughput via concurrent execution; (3) Better resource sharing among users; (4) Reduced response time for interactive tasks. Multiprogramming requires memory management, CPU scheduling, and protection mechanisms to prevent the abuse described in option A. Understanding this distinction is crucial for operating system design and security."
    },
    {
        "question": "Which one of the following is not a method of an expression for algorithms?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Natural language",
            "B": "Programming language",
            "C": "Pseudo-code",
            "D": "Flowchart"
        },
        "answer": "B",
        "explanation": "While programming languages implement algorithms, they are not primarily expression methods for algorithm design and communication. Natural language, pseudo-code, and flowcharts are abstraction tools used to describe algorithms independently of implementation details, facilitating analysis, discussion, and verification before coding. Programming languages introduce syntax constraints, language-specific features, and implementation concerns that can obscure algorithmic logic. This distinction is important in computer science education and algorithm design methodology."
    },
    {
        "question": "In a healthcare database system, which concept is crucial for ensuring patient data privacy and security?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Data Warehousing",
            "B": "Data Mining",
            "C": "Data Encryption",
            "D": "Data Replication"
        },
        "answer": "C",
        "explanation": "Data encryption transforms sensitive patient information (PHI) into ciphertext using cryptographic algorithms, ensuring confidentiality even if data is intercepted or accessed unauthorizedly. Encryption applies to data at rest (stored in databases) and data in transit (transmitted over networks). Healthcare systems must comply with regulations like HIPAA, which mandate encryption for protected health information. While warehousing, mining, and replication serve other purposes (analytics, discovery, availability), only encryption directly addresses privacy and security requirements for sensitive medical data."
    },
    {
        "question": "What is a foreign key in a relational database?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "A field in one table that refers to the primary key in another table",
            "B": "A key used for accessing external data sources",
            "C": "A key used for indexing primary keys",
            "D": "A key used for encryption purposes"
        },
        "answer": "A",
        "explanation": "A foreign key establishes referential integrity between tables by referencing the primary key of another table. This constraint ensures that values in the foreign key column exist in the referenced primary key column, preventing orphaned records. For example, an Orders table might have CustomerID as a foreign key referencing Customers.CustomerID. Foreign keys enable JOIN operations for relational queries and enforce business rules at the database level. Understanding foreign keys is fundamental to database normalization and schema design."
    },
    {
        "question": "Which programming paradigm focuses on breaking down problems into smaller, reusable components known as functions or procedures?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Procedural programming",
            "B": "Imperative programming",
            "C": "Object-oriented programming",
            "D": "Functional programming"
        },
        "answer": "A",
        "explanation": "Procedural programming organizes code into procedures (functions/routines) that perform specific tasks, emphasizing step-by-step execution and code reusability through function calls. It follows the imperative paradigm (specifying how to achieve results) but structures code around procedures rather than objects. Examples: C, Pascal. This contrasts with object-oriented programming (organizing around objects/data) and functional programming (emphasizing pure functions and immutability). Procedural programming remains valuable for system programming, embedded systems, and performance-critical applications."
    },
    {
        "question": "Which one of the following is a passive attack?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Masquerade",
            "B": "DoS",
            "C": "Traffic analysis",
            "D": "Reply"
        },
        "answer": "C",
        "explanation": "Passive attacks involve monitoring or eavesdropping on communications without altering data, making them difficult to detect. Traffic analysis examines communication patterns (frequency, timing, volume, source/destination) to infer sensitive information without accessing message content. Active attacks (masquerade/impersonation, DoS/disruption, replay/reply) modify or disrupt data. Defense against passive attacks relies on encryption and traffic padding; active attacks require authentication, integrity checks, and intrusion detection. Understanding attack classifications is essential for security architecture design."
    },
    {
        "question": "Which one of the following is not a step in the merge sort algorithm?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Combine",
            "B": "Conquer",
            "C": "Divide",
            "D": "Analyze"
        },
        "answer": "D",
        "explanation": "1) Divide: split the array into two halves; (2) Conquer: recursively sort each half; (3) Combine: merge the two sorted halves into a single sorted array. \"Analyze\" refers to evaluating algorithm complexity (O(n log n) for merge sort) but is not part of the algorithm's execution steps. Understanding these steps is crucial for implementing divide-and-conquer algorithms and analyzing their time/space complexity."
    },
    {
        "question": "What does the term \"algorithm\" refer to in the context of computer programming?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "A set of rules or instructions for solving a problem",
            "B": "A variable that holds a single piece of data",
            "C": "A function that performs a specific task",
            "D": "A programming language syntax"
        },
        "answer": "A",
        "explanation": "An algorithm is a finite, well-defined sequence of unambiguous instructions that takes input, processes it through deterministic steps, and produces output to solve a specific problem class. Key properties: input, output, definiteness (no ambiguity), finiteness (terminates), and effectiveness (feasible operations). Algorithms are language-independent conceptual solutions; implementations in code are programs. Understanding algorithm fundamentals is essential for problem-solving, complexity analysis, and selecting appropriate computational approaches."
    },
    {
        "question": "Which objective of modern operating systems involves protecting the system and its resources from unauthorized access and malicious attacks?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Enhancing system performance",
            "B": "Ensuring security and protection",
            "C": "Maximizing hardware utilization",
            "D": "Providing a user-friendly interface"
        },
        "answer": "B",
        "explanation": "OS security mechanisms include: authentication (verifying identity), authorization (granting permissions), access control (enforcing policies), encryption (protecting data), and isolation (preventing unauthorized inter-process access). These protect against threats like malware, privilege escalation, and data breaches. Security objectives balance with performance, usability, and functionality. Modern OSes implement security at multiple levels: hardware (TPM), kernel (SELinux), and user space (sandboxing). Understanding OS security is critical for system administration and secure application development."
    },
    {
        "question": "Which one is correct about RISC computers?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "RISC has fewer numbers of registers when compared to CISC.",
            "B": "RISC uses extensive addressing capabilities for memory operations.",
            "C": "RISC uses complex and efficient machine instructions when compared to CISC.",
            "D": "RISC has a hardwired control unit with pipelining processing."
        },
        "answer": "D",
        "explanation": "RISC (Reduced Instruction Set Computer) architecture features: (1) Simple, fixed-length instructions executing in one clock cycle; (2) Hardwired control unit (faster than CISC's microcode); (3) Extensive register files (more registers than CISC, not fewer); (4) Load/store architecture (memory access only via specific instructions); (5) Heavy pipelining for instruction-level parallelism. CISC (Complex Instruction Set Computer) uses variable-length, complex instructions with microcode interpretation. RISC designs (ARM, RISC-V) dominate mobile/embedded systems due to power efficiency; CISC (x86) dominates desktops/servers. Understanding these trade-offs is essential for computer architecture."
    },
    {
        "question": "Which of the following is not a characteristic of NoSQL databases?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Flexibility in data models",
            "B": "High availability",
            "C": "Scalability",
            "D": "Strict schema enforcement"
        },
        "answer": "D",
        "explanation": "NoSQL databases (document, key-value, column-family, graph) prioritize: (1) Schema flexibility (dynamic, evolving data structures); (2) Horizontal scalability (sharding across commodity hardware); (3) High availability (eventual consistency models); (4) Performance for specific access patterns. Strict schema enforcement is a relational database characteristic, ensuring data integrity through predefined table structures. NoSQL sacrifices some consistency for scalability and flexibility (CAP theorem trade-offs). Choosing between SQL/NoSQL depends on application requirements for consistency, scalability, and data structure complexity."
    },
    {
        "question": "What is the name of a grammar in which all attributes of the grammar symbols are synthesized attributes and form of inherited attributes?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "M-attributed grammar",
            "B": "L-attributed grammar",
            "C": "Attributed grammar",
            "D": "S-attributed grammar"
        },
        "answer": "D",
        "explanation": "S-attributed grammars use only synthesized attributes (values computed from children to parent in parse trees), making them suitable for bottom-up parsing (LR parsers). L-attributed grammars allow both synthesized and inherited attributes with restrictions (inherited attributes depend only on left siblings/parent), enabling top-down parsing (LL parsers). Attributed grammars extend context-free grammars with semantic rules for compiler tasks like type checking and code generation. Understanding attribute grammar types is crucial for compiler construction and syntax-directed translation."
    },
    {
        "question": "What is the minimum number of stacks needed by a Finite State Automaton (FSA)?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "1",
            "B": "2",
            "C": "3",
            "D": "0"
        },
        "answer": "D",
        "explanation": "A Finite State Automaton (DFA/NFA) recognizes regular languages using only finite states and transitions based on input symbols—no auxiliary memory (stacks) required. Pushdown Automata (PDA) add one stack to recognize context-free languages. Turing Machines add infinite tape for recursively enumerable languages. The Chomsky hierarchy classifies languages by computational power: Regular (FSA) < Context-Free (PDA) < Context-Sensitive < Recursively Enumerable (TM). Understanding these automata distinctions is fundamental to formal language theory and compiler design."
    },
    {
        "question": "What is the purpose of the switch statement in C++?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "To declare and define functions",
            "B": "To select one of many code blocks to be executed",
            "C": "To execute a block of code repeatedly",
            "D": "To define a loop that repeats until a condition is false"
        },
        "answer": "B",
        "explanation": "The switch statement enables multi-way branching based on an integer/enum expression value, transferring control to the matching case label. It's more efficient than chained if-else statements for discrete values, as compilers can implement it as jump tables. Key considerations: (1) break statements prevent fall-through to subsequent cases; (2) default case handles unmatched values; (3) only integral types allowed. Understanding switch semantics is important for writing clear, efficient control flow in C++ and similar languages."
    },
    {
        "question": "Which of the following is classified as Uninformed (Blind) Search?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Breadth-first search (BFS)",
            "B": "Hill climbing",
            "C": "Heuristic functions",
            "D": "Greedy search"
        },
        "answer": "A",
        "explanation": "Uninformed search algorithms explore state spaces without domain-specific knowledge (heuristics). BFS systematically explores all nodes at depth d before depth d+1, guaranteeing optimality for uniform-cost problems but requiring O(b^d) space. Informed searches (hill climbing, greedy, A*) use heuristic functions estimating distance to goal, improving efficiency but sacrificing guarantees. Understanding search strategy trade-offs (completeness, optimality, time/space complexity) is crucial for AI problem-solving and pathfinding algorithms."
    },
    {
        "question": "Which among the following measures how strongly the elements within a module are related?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Cohesion",
            "B": "Aggregation",
            "C": "Inheritance",
            "D": "Coupling"
        },
        "answer": "A",
        "explanation": "Cohesion measures the functional strength within a module—how closely its responsibilities relate to a single purpose. Types (lowest to highest): coincidental, logical, temporal, procedural, communicational, sequential, functional. High cohesion (functional) improves maintainability, reusability, and testability. Coupling measures interdependence between modules; low coupling is desirable. Understanding cohesion and coupling is fundamental to software engineering and design patterns."
    },
    {
        "question": "What is the term that refers to the collection of data stored in a database at a specific point in time?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Foreign key",
            "B": "An instance",
            "C": "Primary key",
            "D": "Schema"
        },
        "answer": "B",
        "explanation": "A database instance is the actual data content at a specific moment, which changes with transactions. The schema is the logical structure (tables, constraints, relationships) defining how data is organized—relatively static. This distinction mirrors type vs. value in programming: schema is the type definition; instance is the runtime data. Database management systems separate schema definition (DDL) from data manipulation (DML) to support this abstraction. Understanding this is fundamental to database theory and administration."
    },
    {
        "question": "Which data structure permits the deletion of elements from the front and insertion of elements at the rear?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Binary search tree",
            "B": "Dequeues",
            "C": "Stacks",
            "D": "Queues"
        },
        "answer": "D",
        "explanation": "A queue follows FIFO (First-In-First-Out) discipline: enqueue (insert) at rear, dequeue (delete) from front. This models real-world queues (print jobs, task scheduling). Deque (double-ended queue) allows insertion/deletion at both ends. Stack follows LIFO (Last-In-First-Out). Binary search tree maintains sorted order for efficient search/insert/delete. Understanding queue operations and implementations (array-based, linked list, circular buffer) is essential for algorithm design and system programming."
    },
    {
        "question": "Which one of the following commands is used to test reachability of hosts?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "netstat",
            "B": "ping",
            "C": "traceroute",
            "D": "tcpdump"
        },
        "answer": "B",
        "explanation": "The ping command sends ICMP Echo Request messages to a target host and measures round-trip time for Echo Replies, testing basic network connectivity and latency. traceroute shows the path (hops) to a destination; netstat displays active connections and routing tables; tcpdump captures and analyzes network packets. Ping is fundamental for network troubleshooting, but firewalls may block ICMP, requiring alternative tests. Understanding network diagnostic tools is crucial for system administration and network engineering."
    },
    {
        "question": "Which of the following statements is true?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "A module with low cohesion and high coupling is considered functionally independent of other modules.",
            "B": "A functionally dependent module has minimal interaction with other modules.",
            "C": "A module with high cohesion and low coupling is considered functionally dependent on other modules.",
            "D": "Cohesion measures the functional strength of a module."
        },
        "answer": "D",
        "explanation": "Cohesion quantifies how well a module's elements work together toward a single, well-defined purpose. High cohesion means the module has a clear, focused responsibility, improving understandability, reusability, and maintainability. Coupling measures inter-module dependencies; low coupling reduces ripple effects from changes. The ideal: high cohesion + low coupling = functionally independent modules. Options A-C misrepresent these concepts. Understanding cohesion/coupling is fundamental to software engineering and design patterns."
    },
    {
        "question": "What type of grammar is commonly used for syntax analysis?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Context-free grammars",
            "B": "Regular grammars",
            "C": "Non-recursive grammars",
            "D": "Recursive grammars"
        },
        "answer": "A",
        "explanation": "Context-free grammars (CFGs) define programming language syntax and are processed by parsers during compilation. CFGs can express nested structures (expressions, blocks) that regular grammars cannot. Parsers (LL, LR, LALR) convert CFGs into parse trees for semantic analysis. Regular grammars suffice for lexical analysis (token recognition). Understanding grammar types and parser generators (Yacc, ANTLR) is essential for compiler construction and language design."
    },
    {
        "question": "Brute-force attacks are most commonly targeted at which types of access control?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Biometrics and Smart Cards",
            "B": "Passwords and Smart Cards",
            "C": "Passwords and Personal Identification Numbers",
            "D": "Biometrics and Passwords"
        },
        "answer": "C",
        "explanation": "Brute-force attacks systematically try all possible credential combinations. Passwords and PINs are vulnerable due to limited character sets and lengths (e.g., 4-digit PIN has only 10,000 possibilities). Defense strategies: account lockout after failed attempts, strong password policies, multifactor authentication, and rate limiting. Biometrics and smart cards use physical factors or cryptographic tokens, making brute-force impractical. Understanding authentication vulnerabilities is critical for security architecture and risk mitigation."
    },
    {
        "question": "Which of the following diagrams represents the static structure of a system?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Sequence diagram",
            "B": "Use case diagram",
            "C": "Activity diagram",
            "D": "Class diagram"
        },
        "answer": "D",
        "explanation": "Class diagrams (UML) model static structure: classes, attributes, methods, and relationships (inheritance, association, composition). They define the system's blueprint independent of runtime behavior. Dynamic diagrams: sequence (message flow over time), activity (workflow/process), use case (functional requirements from actor perspective). Understanding UML diagram types is essential for software modeling, design documentation, and team communication in object-oriented development."
    },
    {
        "question": "Which scheduling algorithm guarantees that every process receives an equal portion of CPU time?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Round Robin (RR)",
            "B": "First-Come, First-Served (FCFS)",
            "C": "Shortest Job Next (SJN)",
            "D": "Priority Scheduling"
        },
        "answer": "A",
        "explanation": "Round Robin assigns a fixed time quantum to each process in a circular queue, ensuring fairness and preventing starvation. Each process gets equal CPU slices regardless of priority or length. FCFS can cause convoy effect (short jobs wait behind long ones); SJN favors short jobs (may starve long ones); Priority scheduling may starve low-priority processes. RR is ideal for time-sharing systems but requires careful quantum selection: too large → poor response time; too small → excessive context switching overhead."
    },
    {
        "question": "The data structure needed for breadth-first traversal on a graph is:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Stack",
            "B": "Tree",
            "C": "Queue",
            "D": "Array"
        },
        "answer": "C",
        "explanation": "BFS explores nodes level-by-level using a FIFO queue: visit a node, enqueue its unvisited neighbors, then dequeue the next node. This ensures nodes are processed in order of increasing distance from the source, making BFS optimal for shortest-path in unweighted graphs. DFS uses a stack (or recursion) for depth-first exploration. Understanding traversal strategies and their data structure requirements is fundamental to graph algorithms and problem-solving."
    },
    {
        "question": "In PHP, which function initiates a session?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "s_start()",
            "B": "session_start()",
            "C": "start()",
            "D": "session_str()"
        },
        "answer": "B",
        "explanation": "session_start() creates or resumes a session, enabling state management across HTTP requests (which are stateless). It generates a unique session ID (stored in cookies or URL) and initializes the $_SESSION superglobal. Sessions are crucial for user authentication, shopping carts, and maintaining user-specific data across page views. Understanding session handling is essential for PHP web development."
    },
    {
        "question": "Which one of the following places can we not place our JavaScript code?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "In any tag as an attribute",
            "B": "In the <body> tag",
            "C": "In external files",
            "D": "In the <head> tag"
        },
        "answer": "A",
        "explanation": "JavaScript can be placed in <head> (executes before page renders), <body> (executes during/after rendering), or external files (linked via <script src>). While some HTML attributes accept JavaScript snippets (e.g., onclick=\"handleClick()\"), you cannot arbitrarily place full JavaScript code \"in any tag as an attribute\"—only specific event handler attributes support inline JS, and even then it's discouraged for maintainability and security (CSP policies). Understanding script placement affects page loading performance and execution timing."
    },
    {
        "question": "Which one of the following is not a component of the computer system?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "The data unit",
            "B": "The input unit",
            "C": "The control unit",
            "D": "The storage unit"
        },
        "answer": "A",
        "explanation": "Standard von Neumann architecture components: Input unit (receives data), Output unit (sends results), Control Unit (coordinates operations), Arithmetic Logic Unit (processes data), Memory/Storage unit (holds data/instructions). \"Data unit\" is not a standard component—data is processed by the ALU and stored in memory, but there's no distinct \"data unit.\" Understanding computer architecture fundamentals is essential for systems programming and hardware-software interface design."
    },
    {
        "question": "In signal communication, the absolute value of the highest intensity of the signal proportional to the energy it carries is referred to as:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Period",
            "B": "Frequency",
            "C": "Attenuation",
            "D": "Peak-amplitude"
        },
        "answer": "D",
        "explanation": "Peak amplitude is the maximum absolute value of a signal's displacement from zero, directly proportional to signal energy/power (Energy ∝ Amplitude²). Frequency measures cycles per second (Hz); period is time per cycle (1/frequency); attenuation is signal strength loss over distance. Understanding signal properties is crucial for communications engineering, audio processing, and network physical layer design."
    },
    {
        "question": "What is encapsulation in OOP?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Inheritance",
            "B": "Composition",
            "C": "Data hiding and abstraction",
            "D": "Polymorphism"
        },
        "answer": "C",
        "explanation": "Encapsulation bundles data (attributes) and methods (functions) that operate on that data within a class, while restricting direct access to internal state through access modifiers (private/protected/public). This achieves: (1) Data hiding (protecting internal representation); (2) Abstraction (exposing only necessary interfaces); (3) Modularity (isolating changes); (4) Security (preventing invalid state). Encapsulation is foundational to OOP, enabling maintainable, robust software design."
    },
    {
        "question": "Which one of the following is a correct statement?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Turing machine is the least powerful automata",
            "B": "Pushdown automata and FSA have the same power",
            "C": "Regular expression is more powerful that FSA",
            "D": "Deterministic FSA and Nondeterministic FSA are equivalent"
        },
        "answer": "D",
        "explanation": "DFAs and NFAs recognize exactly the same class of languages (regular languages). Any NFA can be converted to an equivalent DFA via subset construction (though DFA may have exponentially more states). The Chomsky hierarchy: Regular languages (FSA) < Context-free (PDA) < Context-sensitive < Recursively enumerable (TM). Thus A, B, C are false. Understanding automata equivalence is fundamental to formal language theory."
    },
    {
        "question": "Which one of the following statements is true?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "The transport layer in the OSI model is connection-oriented and connectionless.",
            "B": "The transport layer in the TCP/IP model is connection-oriented only.",
            "C": "TCP/IP model has seven layers while OSI model has four.",
            "D": "OSI model provides clear distinction between services, interfaces, and protocols while TCP/IP model does not."
        },
        "answer": "A",
        "explanation": "OSI transport layer (Layer 4) supports both connection-oriented (TP0-TP4) and connectionless services. TCP/IP transport layer has TCP (connection-oriented, reliable) and UDP (connectionless, fast). OSI has 7 layers; TCP/IP has 4 (Link, Internet, Transport, Application). OSI clearly separates services (what), interfaces (how to access), and protocols (implementation); TCP/IP blends these. Understanding model differences is crucial for network protocol design and interoperability."
    },
    {
        "question": "How does AI contribute to the study of human behavior and cognition?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "By disregarding human behavior as irrelevant to AI research.",
            "B": "By relying solely on philosophical theories of consciousness.",
            "C": "By providing insights through analyzing vast amounts of behavioral data.",
            "D": "By limiting its scope to deterministic algorithms."
        },
        "answer": "C",
        "explanation": "AI/ML techniques process large-scale behavioral datasets (eye-tracking, clickstreams, neuroimaging, social media) to identify patterns in decision-making, learning, and social interaction. Computational models simulate cognitive processes, enabling hypothesis testing at scales impossible through traditional methods. This bidirectional relationship: AI inspires cognitive theories; cognitive science informs AI architecture. Understanding this synergy is crucial for interdisciplinary research in cognitive science, psychology, and AI ethics."
    },
    {
        "question": "Which backup strategy focuses on backing up only the files that have been modified?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Full backup",
            "B": "Partial backup",
            "C": "Full dump",
            "D": "Incremental backup"
        },
        "answer": "D",
        "explanation": "Incremental backup copies only files changed since the last backup (full or incremental), minimizing storage and time. Restore requires the last full backup plus all subsequent incremental. Differential backup copies changes since last full backup (faster restore, more storage than incremental). Full backup copies everything (simple restore, high resource usage). Backup strategy selection balances RTO (Recovery Time Objective), RPO (Recovery Point Objective), and resource constraints—critical for disaster recovery planning."
    },
    {
        "question": "Which of the following is not considered a characteristic of software?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Maintenance is without spare parts",
            "B": "Software is complex",
            "C": "Software is manufactured",
            "D": "Software is intangible"
        },
        "answer": "C",
        "explanation": "Software is developed/engineered, not manufactured like physical goods. Key characteristics: intangible (logical, not physical), doesn't wear out but deteriorates via changes (\"software entropy\"), maintenance involves rewriting (not replacing parts), complexity grows nonlinearly with size. Understanding software's unique properties is essential for project management, quality assurance, and selecting appropriate development methodologies."
    },
    {
        "question": "Which action in bottom-up parsing moves terminals from the input buffer to the stack?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Accept",
            "B": "Shift",
            "C": "Augment",
            "D": "Reduce"
        },
        "answer": "B",
        "explanation": "In shift-reduce parsing (bottom-up): Shift moves the next input symbol onto the stack; Reduce replaces a handle (right side of production) on the stack with its non-terminal; Accept succeeds when input is fully parsed and stack contains start symbol; Augment refers to grammar modification (adding a new start symbol). Understanding parsing actions is crucial for compiler construction."
    },
    {
        "question": "What is the process of arranging the elements of a specific data structure in a logical order?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Insertion",
            "B": "Traversing",
            "C": "Merging",
            "D": "Sorting"
        },
        "answer": "D",
        "explanation": "Sorting arranges data in a specific order (ascending/descending, alphabetical, custom comparator) to enable efficient searching (binary search), analysis, and presentation. Common algorithms: comparison-based (QuickSort, MergeSort, HeapSort) and non-comparison (CountingSort, RadixSort). Sorting complexity ranges from O(n log n) optimal for comparison sorts to O(n) for specialized cases. Understanding sorting algorithms and their trade-offs is fundamental to algorithm design and data processing."
    },
    {
        "question": "What will be the output of the following JavaScript code? javascript 1234",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "4",
            "B": "8",
            "C": "44",
            "D": "The code contains an error"
        },
        "answer": "B",
        "explanation": "In JavaScript, the + operator performs numeric addition when both operands are numbers, so 4 + 4 = 8. If one operand were a string (\"4\"+4), it would concatenate to \"44\". document.write() outputs the result to the HTML document. Understanding JavaScript's type coercion rules is essential for avoiding subtle bugs in web development."
    },
    {
        "question": "When will an input be accepted by a Turing Machine?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "If the machine halts in a final state",
            "B": "If the machine enters into an infinite loop",
            "C": "If it reaches any state and has no possible move for an input symbol",
            "D": "If the machine consumes all the input symbols in one of the states"
        },
        "answer": "A",
        "explanation": "A Turing Machine accepts an input string if, after processing, it enters a designated accepting (final) state and halts. Rejection occurs if it halts in a non-accepting state or loops infinitely. The halting problem (determining if a TM halts on given input) is undecidable, illustrating fundamental limits of computation. Understanding TM acceptance criteria is crucial for computability theory and complexity class definitions."
    },
    {
        "question": "Which of the following statements about the HTTP protocol is false?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "An HTTP message body can be empty",
            "B": "It is a protocol used for communication between a web browser and a web server",
            "C": "It is a stateless protocol",
            "D": "An HTTP message has a specified minimum size"
        },
        "answer": "D",
        "explanation": "HTTP messages have no minimum size requirement—they can be very small (e.g., a simple GET request with headers only). HTTP is stateless (each request independent), used for web communication, and message bodies can be empty (GET requests typically have no body; POST/PUT may have bodies). Understanding HTTP fundamentals is essential for web development, API design, and network troubleshooting."
    },
    {
        "question": "Which condition in a resource allocation system describes a scenario where a set of processes are waiting for resources held by one another, creating a circular chain?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Hold and wait",
            "B": "No preemption",
            "C": "Mutual exclusion",
            "D": "Circular wait"
        },
        "answer": "D",
        "explanation": "Circular wait is one of four necessary conditions for deadlock: processes form a circular chain where each holds a resource the next needs (P1 waits for R1 held by P2, P2 waits for R2 held by P1). The other conditions: mutual exclusion (resources non-sharable), hold-and-wait (processes hold resources while waiting), no preemption (resources can't be forcibly taken). All four must hold for deadlock to occur. Understanding deadlock conditions is essential for operating system design."
    },
    {
        "question": "What does DOM stand for in HTML?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Document Oriented Management",
            "B": "Document Onload Model",
            "C": "Document Object Model",
            "D": "Document Oriented Model"
        },
        "answer": "C",
        "explanation": "The Document Object Model (DOM) is a programming interface representing HTML/XML documents as a tree of nodes (elements, attributes, text). It enables scripts (JavaScript) to dynamically access, modify, and manipulate document structure, content, and styling. Understanding the DOM is essential for client-side web development, event handling, and creating interactive user experiences."
    },
    {
        "question": "Select the incorrect statement about database languages:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Data Manipulation Language (DML) retrieves information stored in the database.",
            "B": "Data Definition Language (DDL) is used to specify the database schema.",
            "C": "Data Definition Languages (DDL) specify the modification of information stored in the database.",
            "D": "Data Manipulation Language (DML) is a language that enables users to access or manipulate data as organized by the appropriate data model."
        },
        "answer": "C",
        "explanation": "DDL (CREATE, ALTER, DROP) defines/modifies database schema structure (tables, constraints), NOT data modification. DML (SELECT, INSERT, UPDATE, DELETE) manipulates actual data. Option C incorrectly assigns data modification to DDL; that's DML's role. Understanding SQL language categories is fundamental to database design, security (privilege management), and application development."
    },
    {
        "question": "What is everything classified as in the HTML DOM?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Element",
            "B": "Array",
            "C": "Node",
            "D": "Attribute"
        },
        "answer": "C",
        "explanation": "In the DOM tree, every component (elements, attributes, text content, comments) is represented as a Node object. Element nodes represent HTML tags; Text nodes contain character data; Attribute nodes represent element attributes. This uniform Node interface enables consistent traversal (parentNode, childNodes) and manipulation (appendChild, removeChild) across all document components. Understanding the DOM node hierarchy is essential for effective JavaScript DOM manipulation."
    },
    {
        "question": "An operation performed on the contents of a register is known as:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Instruction code",
            "B": "Micro-operation",
            "C": "Registration",
            "D": "Accumulation"
        },
        "answer": "B",
        "explanation": "Micro-operations are elementary operations performed on register contents during the CPU's execute cycle: data transfer (register ↔ register), arithmetic (ADD, SUB), logic (AND, OR), shift operations. They implement machine instructions at the hardware level. Instruction code is the binary representation of an instruction; accumulation refers to specific ADD operations in accumulator-based architectures. Understanding micro-operations is crucial for computer architecture and processor design."
    },
    {
        "question": "Which of the following is not unique for every computer on the network?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "MAC address",
            "B": "IPv4 address",
            "C": "IPv6 address",
            "D": "Subnet mask"
        },
        "answer": "D",
        "explanation": "Subnet masks define the network/host portion of IP addresses and are shared by all devices in the same subnet (e.g., 255.255.255.0 for a /24 network). MAC addresses are globally unique (burned into NIC hardware); IPv4/IPv6 addresses must be unique within their network scope to avoid conflicts. Understanding addressing and subnetting is fundamental to network configuration, routing, and troubleshooting."
    },
    {
        "question": "In PHP, are predefined variables that are accessible throughout your script?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Predefined variables",
            "B": "Reserved variables",
            "C": "Superglobals",
            "D": "Global variables"
        },
        "answer": "C",
        "explanation": "PHP superglobals ($_GET, $_POST, $_SESSION, $_SERVER, $_COOKIE, $_FILES, $_ENV, $_REQUEST, $GLOBALS) are built-in arrays available in all scopes without needing the global keyword. They provide access to form data, server information, cookies, session data, and environment variables. Understanding superglobals is essential for secure PHP web development (e.g., sanitizing $_GET/$_POST inputs to prevent injection attacks)."
    },
    {
        "question": "Polynomial addition is implemented using which data structure?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Stack",
            "B": "Linked List",
            "C": "Queue",
            "D": "Trees"
        },
        "answer": "B",
        "explanation": "Linked lists efficiently represent polynomials: each node stores coefficient and exponent. Addition traverses both lists simultaneously, combining like terms (same exponent) and maintaining sorted order. Linked lists allow dynamic size and efficient insertion/deletion compared to arrays, especially for sparse polynomials (many zero coefficients). Understanding data structure selection for mathematical representations is crucial for scientific computing and algorithm design."
    },
    {
        "question": "Which of the following access control services determines what a subject can do?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Accountability",
            "B": "Audit",
            "C": "Authorization",
            "D": "Authentication"
        },
        "answer": "C",
        "explanation": "Authorization (following authentication) grants or denies permissions to authenticated subjects for specific resources/actions based on policies (RBAC, ABAC, ACLs). Authentication verifies identity (who you are); authorization determines permissions (what you can do); accountability/audit tracks actions for compliance. Understanding the AAA framework (Authentication, Authorization, Accounting) is essential for security architecture and identity management systems."
    },
    {
        "question": "Which of the following is not used to determine the CPU state at the end of the execute cycle?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "The content of certain status conditions",
            "B": "The content of all processor registers",
            "C": "The content of the data bus",
            "D": "The content of the program counter"
        },
        "answer": "C",
        "explanation": "CPU state is saved in registers: program counter (next instruction address), status flags (condition codes: zero, carry, overflow), general-purpose registers, stack pointer. The data bus is a communication pathway for transferring data between CPU, memory, and I/O—its content is transient and not part of the saved CPU state. Understanding CPU state management is crucial for context switching, interrupt handling, and operating system design."
    },
    {
        "question": "Which of the following best describes a database?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "A collection of data organized in a specific structure",
            "B": "A collection of random data",
            "C": "A collection of related files",
            "D": "A collection of unrelated files"
        },
        "answer": "A",
        "explanation": "A database is an organized, structured collection of related data managed by a DBMS, enabling efficient storage, retrieval, manipulation, and integrity enforcement. It's not random (B), not just related files (C—that describes a file system), and definitely not unrelated files (D). Databases provide abstraction, concurrency control, recovery, and query optimization beyond simple file storage. Understanding database fundamentals is essential for data management and application development."
    },
    {
        "question": "Which property of a graph indicates the number of steps required to derive a valid string?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Degree of the vertex",
            "B": "Parent vertex",
            "C": "Root of the graph",
            "D": "Path of a vertex from the root"
        },
        "answer": "D",
        "explanation": "In parse trees (graph representation of grammar derivations), the path length from root to a leaf indicates the number of derivation steps for that terminal symbol. Degree measures edge count at a vertex; parent/root are structural elements. This relates to grammar derivation depth in compiler design and formal language theory. Understanding graph properties in parsing is crucial for compiler construction and syntax analysis."
    },
    {
        "question": "Which function of a modern operating system emphasizes providing users with easy access to application resources?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Device management",
            "B": "File management",
            "C": "Process management",
            "D": "User interface management"
        },
        "answer": "D",
        "explanation": "UI management (CLI, GUI, APIs) provides intuitive interfaces for users to interact with applications and system resources, emphasizing usability, accessibility, and user experience. Device/file/process management handle backend resources; UI management focuses on the human-computer interaction layer. Understanding OS interface design is crucial for system usability and user productivity."
    },
    {
        "question": "Which SQL command is used to retrieve data from a database?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "UPDATE",
            "B": "INSERT",
            "C": "SELECT",
            "D": "DELETE"
        },
        "answer": "C",
        "explanation": "SELECT queries retrieve data from tables based on specified conditions (WHERE), grouping (GROUP BY), sorting (ORDER BY), and joins. INSERT adds new records; UPDATE modifies existing records; DELETE removes records. SELECT is the fundamental read operation in SQL (part of DML). Understanding SQL commands and query optimization is essential for database application development and performance tuning."
    },
    {
        "question": "Which one of the following is not an attack on passwords?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Brute-force Attack",
            "B": "Trojan Login",
            "C": "Logic Bomb",
            "D": "Eavesdropping"
        },
        "answer": "C",
        "explanation": "Logic bombs are malicious code triggered by specific conditions (time/event), not password attacks. Brute-force tries password combinations; Trojan login mimics legitimate login screens to steal credentials; eavesdropping intercepts passwords in transit (network sniffing). Understanding attack vectors is crucial for implementing layered security defenses and user education."
    },
    {
        "question": "One of the following is an example of Deduction Reasoning?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "The grass has been wet every time it has rained. Thus, when it rains, the grass gets wet.",
            "B": "When it rains, the grass gets wet. It rains. Thus the grass is wet.",
            "C": "When it rains, the grass gets wet. The grass is wet. It rains.",
            "D": "When it rains, the grass gets wet. The grass is wet, it must have rained."
        },
        "answer": "B",
        "explanation": "Deductive reasoning applies general rules to specific cases to reach certain conclusions (modus ponens). Option B: General rule (rain → wet grass) + specific fact (raining) → certain conclusion (grass wet). Option A is inductive reasoning (specific observations → general rule). Options C/D commit the fallacy of affirming the consequent (wet grass doesn't necessarily mean rain—could be sprinklers). Understanding logical reasoning types is crucial for AI, formal verification, and critical thinking."
    },
    {
        "question": "What is the command used to change permissions of a file for different users?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Permission",
            "B": "Perm",
            "C": "Modify",
            "D": "Chmod"
        },
        "answer": "D",
        "explanation": "chmod (change mode) in Unix/Linux modifies file permissions for owner/group/others using symbolic (u+rwx) or octal (755) notation. It controls read (r), write (w), execute (x) access. Understanding Unix permissions is essential for system security, multi-user environments, and server administration. Windows uses different ACL-based permission systems."
    },
    {
        "question": "Which of the following is not a property of an algorithm?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Finite",
            "B": "Input and Output",
            "C": "Correct",
            "D": "Ambiguity"
        },
        "answer": "D",
        "explanation": "Algorithms must be: (1) Finite (terminate after finite steps); (2) Definite (unambiguous, precisely defined steps); (3) Effective (feasible operations); (4) Have defined input/output. Ambiguity violates the definiteness property—algorithms must have clear, interpretable instructions. \"Correct\" is desirable but not a formal property (algorithms can be well-defined but incorrect for the intended problem). Understanding algorithm properties is fundamental to computer science."
    },
    {
        "question": "What are the factors to be considered when planning a software development effort?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "People, Problem, Productivity, Performance",
            "B": "People, Problem, Product, Portability",
            "C": "People, Problem, Product, Process",
            "D": "Performance, Problem, Product, Planning"
        },
        "answer": "C",
        "explanation": "Software project planning considers: People (team skills, roles, communication), Problem (requirements, scope, constraints), Product (deliverables, features, quality attributes), Process (methodology, lifecycle, tools). This 4P framework ensures comprehensive planning covering human, technical, and procedural aspects. Understanding project management fundamentals is crucial for successful software delivery."
    },
    {
        "question": "What is the term used to describe a blueprint for creating objects in OOP?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Method",
            "B": "Class",
            "C": "Instance",
            "D": "Object"
        },
        "answer": "B",
        "explanation": "A class defines the structure (attributes) and behavior (methods) that objects created from it will have—it's a template/blueprint. An object is an instance of a class (runtime entity with actual attribute values). Methods are functions within classes; attributes are data members. Understanding class/object distinction is foundational to object-oriented design and implementation."
    },
    {
        "question": "Which OOP principle emphasizes the separation of concerns by dividing a program into smaller, manageable parts?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Inheritance",
            "B": "Modularity",
            "C": "Abstraction",
            "D": "Encapsulation"
        },
        "answer": "B",
        "explanation": "Modularity divides software into independent, interchangeable modules with well-defined interfaces, promoting separation of concerns, reusability, and maintainability. While encapsulation/abstraction support modularity, modularity specifically addresses decomposition into manageable, cohesive parts. Understanding modular design is crucial for large-scale software architecture and team-based development."
    },
    {
        "question": "Which data structure is used to represent the grammatical structure of the source program constructs?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Stack",
            "B": "Queue",
            "C": "Tree",
            "D": "2D-array"
        },
        "answer": "C",
        "explanation": "Parse trees (or abstract syntax trees - ASTs) hierarchically represent the grammatical structure of source code according to grammar rules. Trees naturally model nested language constructs (expressions, statements, blocks). Stacks aid parsing but don't represent final structure; arrays/queues are linear structures unsuited for hierarchical representation. Understanding ASTs is crucial for compiler design, code analysis, and transformation tools."
    },
    {
        "question": "What is the main advantage of using references (&) in C++ compared to pointers?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "References can be dynamically allocated",
            "B": "References are more memory-efficient",
            "C": "References cannot be null",
            "D": "References can access arbitrary memory locations"
        },
        "answer": "C",
        "explanation": "References must be initialized to a valid object and cannot be null or reseated, providing safer, more intuitive aliasing than pointers. This prevents null pointer dereference errors and simplifies syntax (no dereferencing operator needed). Pointers offer more flexibility (dynamic allocation, arithmetic, optional values) but require careful null checks and manual memory management. Understanding reference semantics is essential for writing safe, efficient C++ code."
    },
    {
        "question": "Which one of the following classes of running time functions is the best?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Exponential",
            "B": "Logarithmic",
            "C": "Linear",
            "D": "Polynomial"
        },
        "answer": "B",
        "explanation": "Time complexity ranking (best to worst for large n): O(1) constant < O(log n) logarithmic < O(n) linear < O(n log n) < O(n^2) polynomial < O(2^n) exponential. Logarithmic time grows very slowly with input size (e.g., binary search), making it highly efficient for large datasets. Understanding complexity classes is crucial for algorithm selection and performance optimization."
    },
    {
        "question": "Which tag is used to represent paragraphs?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "<ph>",
            "B": "<ph>",
            "C": "<par>",
            "D": "<pg>"
        },
        "answer": "A",
        "explanation": "The HTML <p> tag defines a paragraph element, automatically adding vertical spacing before/after and semantic meaning for accessibility/SEO. <ph>, <par>, <pg> are not valid HTML tags. Proper semantic markup with <p> improves document structure, accessibility (screen readers), and search engine understanding. Understanding HTML semantics is essential for modern web development. (Note: The options in the source appear as <ph> due to formatting; the correct tag is <p> and answer A corresponds to it.)"
    },
    {
        "question": "Which one of the following is the lowest level in computer architecture?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Hardware",
            "B": "Machine language",
            "C": "High-level language",
            "D": "Assembly language"
        },
        "answer": "A",
        "explanation": "Computer architecture levels (lowest to highest): Hardware (physical circuits, transistors) → Machine language (binary instructions executed by hardware) → Assembly language (mnemonics mapped to machine code) → High-level languages (C++, Java, Python). Hardware is the foundational physical layer executing all higher-level abstractions. Understanding architecture layers is crucial for systems programming, optimization, and hardware-software co-design."
    },
    {
        "question": "Which of the following is a correct statement?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "System threat is a state that exposes the system to possible attacks.",
            "B": "System attack is a set of activities that may expose the system to potential dangers.",
            "C": "Vulnerability is a flaw in the system's design that can be exploited by attackers.",
            "D": "System protection is a process of disconnecting the system from any communication."
        },
        "answer": "C",
        "explanation": "Vulnerability ≡ weakness in design/implementation that can be exploited (e.g., buffer overflow, misconfiguration). Threat ≡ potential danger (actor/event that might exploit vulnerability). Attack ≡ actual exploitation of vulnerability. Protection ≡ measures to prevent/detect/mitigate attacks. Option C correctly defines vulnerability. Understanding security terminology is essential for risk assessment and security architecture."
    },
    {
        "question": "Which of the following is not considered a principle of system administration?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Request-based",
            "B": "Communication",
            "C": "Automation",
            "D": "Simplicity"
        },
        "answer": "A",
        "explanation": "Core sysadmin principles: Automation (reduce manual tasks, ensure consistency), Simplicity (KISS principle—easier to maintain/secure), Communication (documentation, alerts, team coordination), Proactivity (monitoring, capacity planning). \"Request-based\" isn't a recognized principle; system administration should be proactive, not reactive to requests. Understanding these principles is crucial for efficient and reliable system management."
    },
    {
        "question": "What is the name given to built-in functions in assembly code?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Cache",
            "B": "Func",
            "C": "Mnemonics",
            "D": "Register"
        },
        "answer": "C",
        "explanation": "Assembly mnemonics are human-readable abbreviations for machine instructions (e.g., ADD, MOV, JMP, CALL). They map directly to opcodes (binary instruction codes) and make assembly programming feasible. Cache is high-speed memory; registers are CPU storage locations; \"func\" isn't standard assembly terminology. Understanding assembly mnemonics is essential for low-level programming, reverse engineering, and performance optimization."
    },
    {
        "question": "Which one of the following is a correct statement?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Code optimization can only be done before the actual code is generated",
            "B": "Code optimization can only be done after the actual code is generated",
            "C": "Code optimization can be done on the intermediate code",
            "D": "Code optimization cannot be done before the actual code is generated"
        },
        "answer": "C",
        "explanation": "Compiler optimizations occur at multiple stages: source code (language-specific), intermediate representation (IR - machine-independent optimizations like constant folding, dead code elimination), and target code (machine-specific optimizations like register allocation, instruction scheduling). IR optimization is particularly powerful as it's architecture-independent. Understanding compiler phases is crucial for language design and performance-critical software development."
    },
    {
        "question": "What is the purpose of a loop in computer programming?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "To declare variables",
            "B": "To create user interfaces",
            "C": "To define conditional statements",
            "D": "To execute a block of code repeatedly"
        },
        "answer": "D",
        "explanation": "Loops (for, while, do-while) repeat code execution while/until a condition is met, enabling efficient handling of repetitive tasks (processing arrays, reading files, user input validation) without code duplication. Variables are declared separately; conditionals use if/switch; GUIs use specialized libraries. Understanding loop control (initialization, condition, update) is fundamental to algorithm implementation."
    },
    {
        "question": "What is the primary purpose of a variable in computer programming?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "To define functions",
            "B": "To store and manipulate data",
            "C": "To create graphical user interfaces (GUIs)",
            "D": "To execute conditional statements"
        },
        "answer": "B",
        "explanation": "Variables are named memory locations that hold data values which can be read, modified, and used in computations. They enable dynamic data handling, state management, and abstraction over memory addresses. Functions are defined separately; GUIs use specialized frameworks; conditionals use boolean expressions. Understanding variable scope, lifetime, and typing is essential for correct program behavior."
    },
    {
        "question": "The data structure used in the standard implementation of Depth First Search is:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Stack",
            "B": "Linked List",
            "C": "Queue",
            "D": "Array"
        },
        "answer": "A",
        "explanation": "DFS explores as far as possible along each branch before backtracking, naturally implemented with a stack (LIFO)—either explicitly or via recursion (call stack). This contrasts with BFS's queue (FIFO) for level-order traversal. Understanding traversal strategies and their data structure requirements is fundamental to graph algorithms, pathfinding, and tree processing."
    },
    {
        "question": "Which cable type is the best for transmission of data?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Coaxial",
            "B": "Fiber Optic",
            "C": "RJ-45",
            "D": "Twisted pair"
        },
        "answer": "B",
        "explanation": "Fiber optic cables use light signals, offering: highest bandwidth (terabits/sec), longest distance (100+ km without repeaters), immunity to electromagnetic interference (EMI), and best security (hard to tap without detection). Coaxial/twisted pair use electrical signals with lower bandwidth/distance and EMI susceptibility. RJ-45 is a connector type (for twisted pair), not a cable. Understanding physical layer media is crucial for network design and performance planning."
    },
    {
        "question": "The set of rules that govern all aspects of data communication between computers on a network are referred to as:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Language",
            "B": "Syntax",
            "C": "Access methods",
            "D": "Protocol"
        },
        "answer": "D",
        "explanation": "Network protocols (TCP/IP, HTTP, FTP, DNS) define comprehensive rules for data formatting, transmission, synchronization, error handling, addressing, and flow control to ensure successful communication between heterogeneous systems. Syntax is just one aspect (data format); access methods control medium access (CSMA/CD); language is too broad. Understanding protocol stacks is fundamental to network engineering and interoperability."
    },
    {
        "question": "Which type of database replication offers the highest level of data consistency but may introduce higher latency in distributed systems?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Multi-master replication",
            "B": "Asynchronous replication",
            "C": "Synchronous replication",
            "D": "Semi-synchronous replication"
        },
        "answer": "C",
        "explanation": "Synchronous replication commits transactions on all replicas before acknowledging success to the client, ensuring strong consistency (all replicas identical) but adding latency (waiting for slowest replica). Asynchronous replication acknowledges immediately, risking data loss if primary fails before replication. Multi-master allows writes anywhere with eventual consistency. Understanding replication trade-offs (consistency vs. availability vs. latency) is crucial for distributed database design (CAP theorem)."
    },
    {
        "question": "_____ is a special-purpose program or command line interpreter that reads commands typed by a user and executes programs in response to entered commands.",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Kernel",
            "B": "Terminal",
            "C": "Process",
            "D": "Shell"
        },
        "answer": "D",
        "explanation": "The shell (bash, zsh, PowerShell) is a user interface for accessing OS services via command-line or scripting. It interprets commands, manages processes, provides features like piping, redirection, and job control. Kernel is the OS core managing hardware/resources; terminal is the UI window; process is an executing program instance. Understanding shell capabilities is essential for system administration, automation, and DevOps workflows."
    },
    {
        "question": "Which SQL command is used to delete a table from a database?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "REMOVE TABLE",
            "B": "DROP TABLE",
            "C": "ERASE TABLE",
            "D": "DELETE TABLE"
        },
        "answer": "B",
        "explanation": "DROP TABLE permanently removes a table structure and all its data from the database schema. DELETE (without TABLE) removes rows but keeps table structure; DELETE TABLE is invalid syntax. REMOVE/ERASE TABLE are not standard SQL commands. Understanding DDL commands is crucial for database schema management and migration scripts."
    },
    {
        "question": "Which way to define the Scope of a Software Project?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Define Error and Functional dependence of the project.",
            "B": "Define non-Deliverables and Non Functionality.",
            "C": "Define Deliverables, Functionality, Data, and Technical Structure.",
            "D": "Complexity and risk of the project."
        },
        "answer": "C",
        "explanation": "Project scope definition includes: deliverables (tangible outputs), functionality (features/use cases), data requirements (inputs/outputs/storage), and technical architecture (technologies, integrations). This comprehensive approach prevents scope creep and aligns stakeholder expectations. Options A/B/D are incomplete or mis-focused. Understanding scope management is crucial for project success and requirement engineering."
    },
    {
        "question": "What would be more suitable to store items in a shopping cart to be available when the user revisits the site in a couple of days?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Cache",
            "B": "Cookies",
            "C": "Basket",
            "D": "Session"
        },
        "answer": "B",
        "explanation": "Cookies persist on the client's browser beyond the session (with expiration dates), allowing cart data to survive browser closures and days-long gaps. Sessions typically expire when browser closes (unless server-side persistence is added); cache is temporary and browser-managed; \"basket\" isn't a storage mechanism. Understanding client-side storage options (cookies, localStorage, sessionStorage) is essential for stateful web application design."
    },
    {
        "question": "_____ is an operation in which each letter of a plaintext changes its position but retains its identity in cryptographic algorithms.",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Transposition",
            "B": "Substitution",
            "C": "Block cipher",
            "D": "Mono-alphabetic"
        },
        "answer": "A",
        "explanation": "Transposition ciphers rearrange character positions (e.g., rail fence, columnar transposition) while keeping characters unchanged. Substitution replaces characters with others (identity changes, e.g., Caesar cipher). Block cipher is a mode of operation; mono-alphabetic is a substitution type. Understanding cipher types is fundamental to cryptography and security protocol design."
    },
    {
        "question": "In asymmetric cryptography, the message is encrypted using:",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Sender's public key",
            "B": "Receiver's public key",
            "C": "Receiver's private key",
            "D": "Sender's private key"
        },
        "answer": "B",
        "explanation": "Asymmetric encryption uses key pairs: encrypt with receiver's public key → only receiver's private key can decrypt, ensuring confidentiality. Signing uses sender's private key (verified with public key) for authentication/integrity. Encrypting with sender's key doesn't provide confidentiality (anyone with sender's public key could decrypt). Understanding public-key cryptography fundamentals is crucial for secure communication protocols (TLS, PGP)."
    },
    {
        "question": "What does ACID stand for in database transactions?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Atomicity, Consistency, Isolation, Durability",
            "B": "All Columns Indexed and Defined",
            "C": "Automated Control of Inconsistent Data",
            "D": "Advanced Constraints for Improved Data"
        },
        "answer": "A",
        "explanation": "ACID properties ensure reliable transaction processing: Atomicity (all-or-nothing execution), Consistency (valid state transitions preserving invariants), Isolation (concurrent transactions don't interfere), Durability (committed changes persist despite failures). These are fundamental to database integrity, especially in financial systems. Understanding ACID is crucial for transaction design and database selection (ACID vs. BASE trade-offs)."
    },
    {
        "question": "Which of the following key concepts is incorrectly matched in the context of object-oriented programming?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "Method - An action performed by an object.",
            "B": "Class - Holds any values of the object's attributes.",
            "C": "Object - Usually a person, place, or thing.",
            "D": "Attribute - Description of objects in a class."
        },
        "answer": "B",
        "explanation": "Classes define structure/behavior (blueprint); OBJECTS hold actual attribute values (instances). Option B incorrectly assigns instance data to the class definition. Methods are actions; objects are instances; attributes describe properties. Understanding OOP fundamentals is essential for accurate modeling and programming."
    },
    {
        "question": "You are the administrator of an Active Directory domain. A user reports that they are unable to change their password, and no other users are experiencing this issue. What is the most likely cause of the problem?",
        "options": ["A", "B", "C", "D"],
        "choices": {
            "A": "He is not a member of the domain.",
            "B": "He is a member of the Administrators group.",
            "C": "Insufficient login credentials.",
            "D": "The property \"User cannot change password\" has been enabled when created."
        },
        "answer": "D",
        "explanation": "Since only one user is affected, the issue is user-specific. Active Directory has a per-user setting \"User cannot change password\" (in Account properties → Account tab). Domain membership (A) would affect all users; Admins group (B) can change passwords; insufficient credentials (C) would prevent login entirely, not just password change. Understanding AD user management is crucial for enterprise system administration and troubleshooting."
    }
]
questions_cs_2018 = [
  {
    "question": "Consider the following CSS:\n```css\nnav ul{\n  list-style-type: none;\n  margin: 0;\n  padding: 0;\n}\n```\nWhat problem does this solve when creating a navigation bar?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Removes bullet points and default spacing, allowing custom layout",
      "B": "Aligns the navbar to the right of the page",
      "C": "Adds hover effects to list items",
      "D": "Converts the list into a dropdown menu"
    },
    "answer": "A",
    "explanation": "By default, `<ul>` (unordered lists) have bullet points (`list-style-type`) and browser-default margins/padding. Setting these to `none` or `0` resets the styling, allowing the developer to create a custom horizontal or vertical navigation layout without default indentation or bullets. Alignment is handled by `text-align` or Flexbox/Grid, not list-style. Hover effects require the `:hover` pseudo-class. Dropdowns require additional CSS (visibility/display) and often JavaScript."
  },
  {
    "question": "Which AI approach most directly supports understanding biological intelligence behavior as a scientific goal?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Weak AI",
      "B": "Applied AI",
      "C": "Cognitive AI",
      "D": "Strong AI"
    },
    "answer": "C",
    "explanation": "Cognitive AI focuses on simulating human thought processes and understanding biological intelligence mechanisms (how humans think/learn). Weak AI (Narrow AI) focuses on specific tasks without genuine understanding. Applied AI focuses on practical commercial applications. Strong AI refers to machines with consciousness/sentience, which is a philosophical goal rather than a scientific study of biological behavior."
  },
  {
    "question": "In client-server database architecture, what is the primary role of the server?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Provide the GUI for end users",
      "B": "Initiate all network connections and poll clients for updates",
      "C": "Store and manage shared data, enforce ACID properties, and process client requests",
      "D": "Cache all user sessions locally for offline access"
    },
    "answer": "C",
    "explanation": "The database server is responsible for data storage, concurrency control, enforcing ACID (Atomicity, Consistency, Isolation, Durability) properties, and answering queries from clients. The GUI is typically handled by the client application. Clients usually initiate connections to the server. Caching sessions locally is a client-side or middleware function, not the primary DB server role."
  },
  {
    "question": "Which automaton is powerful enough to recognize the language $L=\\{a^n b^n c^n \\mid n \\ge 1\\}$?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "DFA",
      "B": "Linear Bounded Automaton (LBA)",
      "C": "NFA",
      "D": "Pushdown Automaton (PDA)"
    },
    "answer": "B",
    "explanation": "The language $\\{a^n b^n c^n\\}$ is a Context-Sensitive Language (CSL). It requires memory proportional to the input length to count three different symbols. LBAs recognize CSLs. PDAs can only handle Context-Free Languages (like $a^n b^n$). DFA/NFA recognize Regular Languages (cannot count). PDA recognizes Context-Free Languages (cannot match three dependent counts)."
  },
  {
    "question": "In two-phase locking (2PL), during which phase may a transaction acquire locks but not release any?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Growing phase",
      "B": "Commit phase",
      "C": "Validation phase",
      "D": "Shrinking phase"
    },
    "answer": "A",
    "explanation": "In the Growing Phase, a transaction can obtain locks but cannot release any. In the Shrinking Phase, it can release locks but cannot obtain new ones. This ensures serializability. In the Shrinking phase, locks are released, not acquired. Commit and Validation phases are not standard phases of the 2PL protocol."
  },
  {
    "question": "To extend the connectivity of processor bus we use:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "SCSI",
      "B": "PCI",
      "C": "Controllers",
      "D": "Multi bus"
    },
    "answer": "D",
    "explanation": "A Multi-bus architecture allows multiple buses to connect different components, extending connectivity and bandwidth beyond a single system bus. SCSI and PCI are specific types of buses/interfaces, not the general concept of extending connectivity via multiple buses. Controllers manage devices but don't inherently extend bus topology."
  },
  {
    "question": "Combinational circuit differ from sequential circuit primarily because:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Combinational circuit cannot be built using logic circuit",
      "B": "The output of combinational circuit depends only on the present input, not on past output.",
      "C": "Sequential circuit have no feedback while combinational circuit do",
      "D": "The combinational circuit requires clock signal, but sequential circuit do not"
    },
    "answer": "B",
    "explanation": "Combinational logic outputs depend only on current inputs. Sequential logic outputs depend on current inputs and past states (memory), often requiring a clock. Both are built using logic gates. Sequential circuits have feedback (memory); combinational do not. Sequential circuits typically require clocks; combinational do not."
  },
  {
    "question": "Why is Greedy Best-First Search not guaranteed to be optimal or complete?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "It ignores path cost g(n) and relies only on h(n)",
      "B": "It always chooses the shallowest node",
      "C": "It expands nodes in FIFO order",
      "D": "It requires full knowledge of the goal state in advance"
    },
    "answer": "A",
    "explanation": "Greedy Best-First Search uses only the heuristic $h(n)$ (estimated cost to goal) and ignores $g(n)$ (cost so far). This can lead it down infinite paths or suboptimal paths if the heuristic is misleading. Choosing the shallowest node is Breadth-First Search. FIFO is Breadth-First Search. It does not require full knowledge, just a heuristic function."
  },
  {
    "question": "From the following statement which is correct about `this` pointer in C++?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "This pointer passed as hidden argument in all non-static member functions of the class.",
      "B": "This pointer passed as hidden argument in all static variables of the class.",
      "C": "This pointer passed as hidden argument in all static function of the class.",
      "D": "This pointer passed as hidden argument in all function of the class."
    },
    "answer": "A",
    "explanation": "The `this` pointer is a hidden parameter passed to all non-static member functions. It points to the object invoking the function. Static functions belong to the class, not an object, so they do not have a `this` pointer. Static members/functions do not have access to `this`. Only non-static functions have `this`."
  },
  {
    "question": "In class diagram, if class Car has solid diamond points to class Engine, what does this indicates?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Car uses Engine temporarily",
      "B": "Engine can exist independently of the Car",
      "C": "Engine is the part of Car and cannot exist without it",
      "D": "Car inherits from Engine"
    },
    "answer": "C",
    "explanation": "A solid diamond represents Composition, a strong form of aggregation where the part (Engine) cannot exist independently of the whole (Car). Temporary use or independent existence describes Aggregation (hollow diamond). Inheritance is represented by a solid line with a hollow triangle arrow."
  },
  {
    "question": "The amount of time the algorithm takes on the smallest possible set of inputs is called:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Average time",
      "B": "Small time",
      "C": "Worst time",
      "D": "Best time"
    },
    "answer": "D",
    "explanation": "Best-case complexity measures the minimum time an algorithm takes, usually occurring on the most favorable input (e.g., finding an item at the first position in a list). Average case is the expected time over all inputs. Worst case is the maximum time."
  },
  {
    "question": "For a weak entity set to be meaningful, it must be associated with another entity set, called the:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Identifying set",
      "B": "Strong entity set",
      "C": "Neighbor set",
      "D": "Owner set"
    },
    "answer": "B",
    "explanation": "A weak entity cannot be uniquely identified by its own attributes alone; it depends on a Strong entity set (owner) for identification. \"Identifying set\" is not the standard term (though it identifies the weak entity). Neighbor set and Owner set are not standard ER model terminology."
  },
  {
    "question": "Which one of the following is not the application level service?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Proxies and agents",
      "B": "Installing a new service",
      "C": "E-mail configuration",
      "D": "Quality of service"
    },
    "answer": "B",
    "explanation": "Installing a service is a system administration task, not a network application-level service like email, proxies, or QoS management. Proxies and agents, e-mail configuration, and quality of service are services provided at the application layer of networking."
  },
  {
    "question": "A language that allows the DBA or user to describe and name the entities, attributes, and relationships required for the application is:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Transaction control language (TCL)",
      "B": "Data control language (DCL)",
      "C": "Data Manipulation Language (DML)",
      "D": "Data Definition Language (DDL)"
    },
    "answer": "D",
    "explanation": "DDL (e.g., `CREATE`, `ALTER`, `DROP`) is used to define the database schema (structure), including entities and attributes. TCL manages transactions (`COMMIT`, `ROLLBACK`). DCL manages access rights (`GRANT`, `REVOKE`). DML manipulates data (`SELECT`, `INSERT`, `UPDATE`)."
  },
  {
    "question": "Which one of the following is linear data structure?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Tree",
      "B": "Array",
      "C": "Queue",
      "D": "Linked list"
    },
    "answer": "B",
    "explanation": "While Queue and Linked List are also linear, Array is the most fundamental linear structure where elements are stored in contiguous memory locations. Tree is non-linear (hierarchical). Queue and Linked List are linear, but Array is the base implementation for many."
  },
  {
    "question": "What is the main purpose of syntax-directed translation in a compiler?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "To interleave semantic analysis with syntax analysis using attributes attached to grammar symbols",
      "B": "To generate optimized machine code directly",
      "C": "To tokenize the source code",
      "D": "To replace the parser with a finite automaton"
    },
    "answer": "A",
    "explanation": "Syntax-directed translation uses the structure of the parse tree to guide semantic analysis and intermediate code generation by associating attributes with grammar symbols. Optimization happens later. Tokenization is Lexical Analysis. Parsers are more complex than finite automata."
  },
  {
    "question": "What will be the output of the following program segment?\n```java\npublic class Calculation{\n  public static void main(String[] args){\n    int sum= 0;\n    for(int j= 1; j<=10; j++){\n      sum= sum+ j;\n    }\n    System.out.println(sum);\n  }\n}\n```",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "55",
      "B": "44",
      "C": "33",
      "D": "66"
    },
    "answer": "A",
    "explanation": "The loop sums integers from 1 to 10. Sum = 1+2+3+...+10 = 55. 44, 33, 66 are mathematical errors."
  },
  {
    "question": "Which keyword is used in Java to create a subclass that inherits from a superclass?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Inherits",
      "B": "Superclass",
      "C": "Extends",
      "D": "Implements"
    },
    "answer": "C",
    "explanation": "In Java, `extends` is used for class inheritance. `implements` is used for interfaces. Inherits and Superclass are not valid Java keywords for inheritance."
  },
  {
    "question": "What is the output of the following C++ code fragment?\n```cpp\nint a=6, b=8;\nint x=2, y=4;\nint c=(x>y?(a--, x):(b--, y));\ncout<<\"a=\"<<a;\ncout<<\" b=\"<<b;\ncout<<\" c=\"<<c;\n```",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "a=6 b=5 c=4",
      "B": "a=6 b=7 c=5",
      "C": "a=8 b=6 c=5",
      "D": "a=6 b=7 c=4"
    },
    "answer": "D",
    "explanation": "Condition `x>y` (2>4) is False. Else branch executes: `(b--, y)`. b decrements from 8 to 7. The value of the expression is y which is 4. So c=4. a remains 6. Result: a=6 b=7 c=4. Options A, B, C incorrectly track variable changes."
  },
  {
    "question": "___________is a collection of related fields that can be treated as a unit by some application program.",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Rows",
      "B": "Field",
      "C": "Record",
      "D": "Database"
    },
    "answer": "C",
    "explanation": "A Record (or Tuple) is a collection of related fields (e.g., Name, Age, ID) representing a single entity instance. Rows are records in a table context, but \"Record\" is the general definition. A field is a single data item. A database is a collection of tables."
  },
  {
    "question": "Syntax directed translation uses:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Purely lexical rules",
      "B": "Backtracking algorithms",
      "C": "Grammar without attributes",
      "D": "Grammar with semantic rule"
    },
    "answer": "D",
    "explanation": "It attaches semantic rules to grammar productions to perform actions (like type checking or code generation) during parsing. Lexical rules are for tokens. Backtracking is a parsing strategy, not the definition of SDT. Attributes are essential for SDT."
  },
  {
    "question": "Which one of the following is the first operation or step in CPU instruction cycle?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Executing the instruction",
      "B": "Handling interrupt",
      "C": "Decoding the instruction",
      "D": "Fetching the instruction"
    },
    "answer": "D",
    "explanation": "The Instruction Cycle begins with Fetch (getting the instruction from memory), followed by Decode, then Execute. Interrupts are checked typically after execution or during the cycle, not the first step."
  },
  {
    "question": "Which search strategy tries to expand the node that is closest to the goal, on the grounds that this is likely to lead to a solution quickly; Thus, it evaluates nodes by using just the heuristic function: $f(n)= h(n)$.",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Uniform-cost search",
      "B": "Greedy best-first search",
      "C": "Depth-first search",
      "D": "A* search"
    },
    "answer": "B",
    "explanation": "Greedy Best-First Search uses only the heuristic $h(n)$ to prioritize nodes closest to the goal, ignoring the cost to reach the node. Uniform-cost search uses path cost $g(n)$. A* uses $f(n) = g(n) + h(n)$. Depth-first search ignores heuristics."
  },
  {
    "question": "Which one of the following is a top-down parser without backtracking?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "LR parser",
      "B": "Brute force parser",
      "C": "Operator precedence parser",
      "D": "Predictive parser"
    },
    "answer": "D",
    "explanation": "A Predictive Parser (specifically LL(1)) is a recursive descent parser that does not require backtracking. LR is a bottom-up parser. Brute force implies backtracking. Operator precedence is bottom-up."
  },
  {
    "question": "How many layers are there in OSI reference model?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "7",
      "B": "6",
      "C": "5",
      "D": "4"
    },
    "answer": "A",
    "explanation": "The OSI model has 7 layers: Physical, Data Link, Network, Transport, Session, Presentation, Application. TCP/IP has 4 layers. 6 and 5 are incorrect counts."
  },
  {
    "question": "Which one of the following is a computer structural component that provides for communication among CPU, main memory and I/O?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "System unit",
      "B": "Computer network",
      "C": "CPU",
      "D": "System interconnection"
    },
    "answer": "D",
    "explanation": "System Interconnection (often the System Bus) facilitates communication between the major components (CPU, Memory, I/O). System unit is the case. Network connects computers, not internal components. CPU is a component, not the connection medium."
  },
  {
    "question": "Assume that we are able to specify that Mr. Getahun can view the database record, but cannot change the value of the record. Which security management technique was used in this scenario?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Access Control",
      "B": "Availability",
      "C": "Non-repudiation",
      "D": "Integrity"
    },
    "answer": "A",
    "explanation": "Access Control defines who can access what resources and what operations (Read, Write) they can perform. Availability ensures systems are up. Non-repudiation prevents denying actions. Integrity ensures data is not altered unauthorizedly, but Access Control enforces the rule."
  },
  {
    "question": "Suppose, a developer proposes using deferred update with no checkpoints in a high-transaction OLTP system. What is the most serious drawback?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Log scans become prohibitively expensive after long uptime",
      "B": "Increased disk I/O due to frequent page copying",
      "C": "Shared locks cannot be used",
      "D": "View serializability cannot be ensured"
    },
    "answer": "A",
    "explanation": "Without checkpoints, the recovery log grows indefinitely. During recovery, the system must scan the entire log from the beginning, which becomes extremely slow (expensive) over time. Deferred update actually reduces disk I/O during normal operation. Shared locks and view serializability are unrelated to the checkpointing mechanism."
  },
  {
    "question": "Which one of the following function of operating system is categorized under process management?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Allocates the device in the efficient way",
      "B": "De-allocates the resources.",
      "C": "Allocates the memory when the process requests it to do so.",
      "D": "Allocates the processor(CPU) to a process"
    },
    "answer": "D",
    "explanation": "Process Management specifically handles CPU scheduling and allocation of the processor to processes. Device allocation is Device Management. Memory allocation is Memory Management. De-allocating resources is general resource management."
  },
  {
    "question": "Which of the following statements is TRUE?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Every regular language is context-free.",
      "B": "Every context-free language is regular.",
      "C": "Every context-sensitive language is regular.",
      "D": "Every recursively enumerable language is recursive."
    },
    "answer": "A",
    "explanation": "The Chomsky Hierarchy states that Regular Languages are a subset of Context-Free Languages. Therefore, every regular language is context-free. CFLs include non-regular languages (e.g., $a^n b^n$). Context-sensitive is higher than Regular. Recursively Enumerable includes non-recursive languages (undecidable)."
  },
  {
    "question": "___________ is a data transfer method in computer organization and architecture that allows an I/O device to transfer data directly to or from memory without the involvement of the CPU.",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Asynchronous data transfer",
      "B": "Direct Memory Access (DMA)",
      "C": "Interrupt-driven transfer",
      "D": "Programmed I/O transfer"
    },
    "answer": "B",
    "explanation": "DMA allows hardware subsystems to access main system memory independently of the CPU, improving performance. Asynchronous, interrupt-driven, and programmed I/O all involve the CPU in the data transfer process."
  },
  {
    "question": "Which one of the following php method is used to retrieve the information from the form control through the parameters sent in the URL?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "$_REQUEST[]",
      "B": "$_POST[]",
      "C": "$_GET[]",
      "D": "isset()"
    },
    "answer": "C",
    "explanation": "The `$_GET` superglobal collects data sent via the URL query string (HTTP GET method). `$_POST` collects data from the request body. `$_REQUEST` contains both GET and POST. `isset()` checks if a variable is set."
  },
  {
    "question": "Which statement is NOT true about digital signature?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Digital signature is not encryption algorithm",
      "B": "In digital signature Sender encrypts message with its private key",
      "C": "In digital signature Sender encrypts message with its public key",
      "D": "Digital signature provides authentication services"
    },
    "answer": "C",
    "explanation": "In digital signatures, the sender signs (encrypts the hash) with their Private Key. The receiver verifies with the Sender's Public Key. Encrypting with the public key is for confidentiality, not signing. Digital signature uses encryption primitives but serves a different purpose (authentication/integrity). It provides authentication services. Statement B is true, statement C is false."
  },
  {
    "question": "Which one of the following ip address class uses first two octets for network addresses and last two for host addressing?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Class C",
      "B": "Class D",
      "C": "Class A",
      "D": "Class B"
    },
    "answer": "D",
    "explanation": "Class B addresses use the first 16 bits (2 octets) for Network ID and the last 16 bits for Host ID. Class A uses 1 octet for Network. Class C uses 3 octets for Network. Class D is for Multicast."
  },
  {
    "question": "Which of the following best defines a heuristic in the context of AI search?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "A function that estimates how close a state is to the goal",
      "B": "A guaranteed optimal path to the goal",
      "C": "A method that always avoids revisiting states",
      "D": "A brute-force enumeration of all possible states"
    },
    "answer": "A",
    "explanation": "A heuristic function $h(n)$ provides an estimated cost from node $n$ to the goal, guiding the search efficiently. Heuristics do not guarantee optimality (unless admissible/consistent in A*). Avoiding revisiting states and brute-force enumeration describe specific algorithms, not the definition of a heuristic."
  },
  {
    "question": "Which one of the following party performs the technical evaluation work, using the evidence supplied by the developers, and additional testing of the product, to confirm that it satisfies the functional and assurance requirements specified in the security target?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Evaluator",
      "B": "Certifier",
      "C": "Sponsor",
      "D": "Developer"
    },
    "answer": "A",
    "explanation": "In security certification schemes (like Common Criteria), the Evaluator is the independent party that tests and evaluates the product. Certifier makes the final decision based on the evaluator's report. Developer creates the product."
  },
  {
    "question": "Assume that you have a huge company like university; bank industry, etc. have their own data center to store and control the different type of the data. Which type of RAID technology is the most preferable to use?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "RAID level 3",
      "B": "RAID level 1",
      "C": "RAID level 2",
      "D": "RAID level 0"
    },
    "answer": "B",
    "explanation": "RAID 1 (Mirroring) provides high redundancy and reliability, which is critical for banks/universities. RAID 0 has no redundancy (high risk). RAID 2 and 3 are less common for critical primary storage compared to mirroring or RAID 5/6."
  },
  {
    "question": "Which analysis technique is INAPPROPRIATE for determining the lower bound of comparison-based sorting, and why?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Decision tree model — because it assumes only array indexing is allowed",
      "B": "Recurrence relations — because sorting isn't naturally recursive",
      "C": "Asymptotic analysis — because it ignores constants",
      "D": "Decision tree model — because it gives an information-theoretic lower bound of $\\Omega(n \\log n)$"
    },
    "answer": "B",
    "explanation": "While recurrence relations analyze specific algorithms (like Merge Sort), the Decision Tree Model is the standard proof for the general lower bound of any comparison sort. The option suggests Recurrence is inappropriate because not all sorts are recursive, but the main reason Decision Tree is preferred is its information-theoretic proof. Option D describes why Decision Tree is appropriate, not inappropriate."
  },
  {
    "question": "In CSS, which property is used to change the text color of an element?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "text-color",
      "B": "font-color",
      "C": "color",
      "D": "Foreground"
    },
    "answer": "C",
    "explanation": "The `color` property sets the foreground color of an element's text content. text-color and font-color are invalid CSS properties. Foreground is not a CSS property."
  },
  {
    "question": "From the flowing function which one is used to create the table:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "CREATE table_name(column_name, column type);",
      "B": "CREATE table_name(column_type, column name);",
      "C": "CREATE TABLE table_name(column_name, column type);",
      "D": "CREATE TABLE table_name(column_type, column name);"
    },
    "answer": "C",
    "explanation": "The correct SQL syntax is `CREATE TABLE`, followed by the table name, then columns defined as `name type`. Options A and B are missing the `TABLE` keyword. Option D has column definition order reversed (type before name)."
  },
  {
    "question": "What is the primary function of an operating system?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "To connect to the internet",
      "B": "To create documents and spreadsheets",
      "C": "To design computer hardware",
      "D": "To act as an intermediary between users and computer hardware"
    },
    "answer": "D",
    "explanation": "The OS manages hardware resources and provides services to application software and users. Connecting to the internet and creating documents are tasks for specific applications. Hardware design is engineering, not OS function."
  },
  {
    "question": "How much time units or $T(n)$ taken to compute the following piece of code?\n```cpp\nint total(int n) {\n  int sum=0;\n  for(int i=1;i<=n;i++)\n    sum=sum+1;\n  return sum;\n}\n```",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "$5n+5$",
      "B": "$4n^2+4$",
      "C": "$6n+2$",
      "D": "$4n+4$"
    },
    "answer": "C",
    "explanation": "Initialization: 1 unit. Loop condition check: $n+1$ units. Increment: $n$ units. Body (addition): $n$ units. Return: 1 unit. Total approximates to linear complexity. $6n+2$ is a common step-counting result for this specific curriculum. It is not quadratic. Options A and D give different step counts."
  },
  {
    "question": "An object oriented principle that contains information in an object, exposing only selected information is:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Abstraction",
      "B": "Inheritance",
      "C": "Polymorphism",
      "D": "Encapsulation"
    },
    "answer": "D",
    "explanation": "Encapsulation bundles data and methods together and restricts direct access to some of an object's components (data hiding). Abstraction hides complexity, but Encapsulation specifically hides data. Inheritance is about reuse. Polymorphism is about multiple forms."
  },
  {
    "question": "Stack is follows____policy:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "LIFO",
      "B": "FIFO",
      "C": "FILO",
      "D": "FCFS"
    },
    "answer": "A",
    "explanation": "Stack stands for Last-In, First-Out (LIFO). The last element added is the first one removed. FIFO/FCFS is for Queues. FILO is synonymous with LIFO, but LIFO is the standard term."
  },
  {
    "question": "From the following alternatives which one is FALSE about database system?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "It is very difficult to protect a file under the system",
      "B": "In database system the user is not required to write the procedures",
      "C": "In database system, DBMS provides a good protection mechanism.",
      "D": "It contains a wide variety of sophisticated techniques to store and retrieve the data."
    },
    "answer": "A",
    "explanation": "DBMS provides robust security and protection mechanisms, making it easier to protect data compared to traditional file systems. Thus, statement A is false. Options B, C, D are true advantages of DBMS."
  },
  {
    "question": "Which one of the following is categorized under Log based Recovery Techniques in database?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Recovery in Multi-database Systems",
      "B": "ARIES Recovery Algorithm",
      "C": "Shadow Paging Technique",
      "D": "Deferred Database Modification"
    },
    "answer": "B",
    "explanation": "ARIES (Algorithm for Recovery and Isolation Exploiting Semantics) is a prominent log-based recovery algorithm. Shadow Paging is a separate technique not relying on logs. Deferred modification is a policy, not the algorithm itself."
  },
  {
    "question": "What is the first step to convert context free grammar(CFG) into Greibach Normal Form (GNF)?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Convert the grammar into CNF",
      "B": "If any production rule in the grammar is not in GNF form, convert it.",
      "C": "Convert the grammar into GNF",
      "D": "If the grammar exists left recursion, eliminate it."
    },
    "answer": "D",
    "explanation": "To convert to GNF, you must first eliminate Left Recursion and then ensure every production starts with a terminal. CNF conversion is not a prerequisite for GNF. Options B and C are vague statements."
  },
  {
    "question": "A user installs a new printer. The OS automatically detects and configures it. This is an example of:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Plug-and-play functionality",
      "B": "Manual driver installation",
      "C": "Manual hardware management",
      "D": "Resource allocation"
    },
    "answer": "A",
    "explanation": "Plug-and-Play (PnP) allows the OS to automatically detect and configure hardware devices without user intervention. Manual driver installation and manual hardware management contradict \"automatically\". Resource allocation is too general."
  },
  {
    "question": "Which of the following is NOT property of an algorithm?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Finiteness",
      "B": "Definiteness",
      "C": "Correctness",
      "D": "Platform dependence"
    },
    "answer": "D",
    "explanation": "Algorithms should be independent of the platform (language/machine). Platform dependence is not a defining property. Finiteness, Definiteness, and Correctness (Effectiveness) are essential properties."
  },
  {
    "question": "Which Redundant Array of Independent Disks(RAID) is known by striping with parity and fault tolerance?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "RAID 2",
      "B": "RAID 1",
      "C": "RAID 5",
      "D": "RAID 0"
    },
    "answer": "C",
    "explanation": "RAID 5 uses block-level striping with distributed parity, providing both performance and fault tolerance. RAID 0 is striping without parity (no fault tolerance). RAID 1 is mirroring. RAID 2 is bit-level striping with Hamming code (rare)."
  },
  {
    "question": "Assume that you are computer science expert and you need to develop large programs within short period of time. Finally, you have planned to provide portable program to the concerned body. Which type of programming language is preferable for the above scenario?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Low level",
      "B": "Machine level",
      "C": "High level",
      "D": "Assembly"
    },
    "answer": "C",
    "explanation": "High-level languages (like Java, Python) are portable, easier to write, and faster to develop than low-level languages. Low-level/Machine/Assembly are hardware-specific and harder to write."
  },
  {
    "question": "Which type of heuristic search strategy that evaluates nodes by combining $g(n)$, the cost to reach the node, and $h(n)$, the cost to get from the node to the goal: $f(n)= g(n)+ h(n)$?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "A* search",
      "B": "Greedy Best-First Search",
      "C": "Uniform-cost search",
      "D": "Depth-first search"
    },
    "answer": "A",
    "explanation": "A* Search uses the evaluation function $f(n) = g(n) + h(n)$ to find the optimal path. Greedy Best-First uses only $h(n)$. Uniform-cost uses only $g(n)$. Depth-first ignores costs."
  },
  {
    "question": "If input is \"a\" is for syntax tree, which function is used to create tree?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "mknode(num, value)",
      "B": "mkleaf(num, value)",
      "C": "mkleaf(id, entry)",
      "D": "mknode(op, left, right)"
    },
    "answer": "D",
    "explanation": "Typically, operands like \"a\" are leaves (`mkleaf`). However, in some specific compiler implementations or exam contexts, `mknode` might be used generically. The provided key selects D. Options B and C suggest `mkleaf` for identifiers, but follow the key for the exam. Option A implies numbers."
  },
  {
    "question": "Suppose Mr. Negesa might act as Mr. Dereje and send message to Registrar X, the registrar might be lead to believe that message indeed come from Mr. Dereje. What types of attack Mr. Negesa has committed?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Denial of service",
      "B": "Modification of message",
      "C": "Masquerade",
      "D": "Replay"
    },
    "answer": "C",
    "explanation": "Masquerade involves one entity pretending to be another entity to gain unauthorized access or trust. DoS stops service. Modification changes content. Replay re-sends valid data."
  },
  {
    "question": "From the following statement which one is disadvantage of waterfall model?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "model is simple and easy to understand and use",
      "B": "It is easy manage due to the rigidity of the model",
      "C": "Not suitable for projects where requirements are at a moderate to high risk of changing",
      "D": "In this model phases are processed and completed one at a time"
    },
    "answer": "C",
    "explanation": "The Waterfall model is rigid. Once a phase is completed, it is hard to go back. This makes it unsuitable for changing requirements. Options A, B, D are characteristics or advantages, not disadvantages."
  },
  {
    "question": "Consider a directed line(->) from the relationship set advisor to both entity sets instructor and student. This indicates_________ cardinality:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Many to one",
      "B": "Many to many",
      "C": "One to one",
      "D": "One to many"
    },
    "answer": "A",
    "explanation": "In ER diagrams, arrows often indicate \"One\". If Advisor points to Instructor and Student, it implies an Advisor advises one Student and is one Instructor (Many-to-One depending on direction interpretation). ER notation varies, but the key indicates Many-to-One. Many-to-many is usually represented by lines without arrows. One-to-one and one-to-many depend on specific arrow direction conventions."
  },
  {
    "question": "In a system, resources cannot be forcibly taken from processes; they must be released voluntarily. Which deadlock condition does this represent?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "No Preemption",
      "B": "Hold and Wait",
      "C": "Mutual Exclusion",
      "D": "Circular Wait"
    },
    "answer": "A",
    "explanation": "No Preemption means resources cannot be forcibly removed from a process holding them; they must be released voluntarily. Hold and Wait: process holds resources while waiting for others. Mutual Exclusion: only one process can use a resource at a time. Circular Wait: a chain of processes waiting for each other."
  },
  {
    "question": "Which statement is WRONGLY described about code generation?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Code generation can be considered as the start phase of compilation",
      "B": "The target program is the output of the code generator",
      "C": "The code generation phase needs complete error-free intermediate code as an input requires",
      "D": "It used to produce the target code for three-address statements."
    },
    "answer": "A",
    "explanation": "Code generation is one of the final phases of compilation, not the start. Lexical analysis is the start. Options B, C, D are true descriptions of code generation."
  },
  {
    "question": "___________is a service that allows organizations and individuals to post a website or a web page onto the Internet.",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Web hosting",
      "B": "Internet service provider",
      "C": "Web client",
      "D": "Domain name registration"
    },
    "answer": "A",
    "explanation": "Web Hosting provides the server space and technology needed to make a website accessible on the Internet. ISP provides internet access. Client browses the web. Domain name registration reserves the name, not the hosting."
  },
  {
    "question": "In singly linked list, the node contains:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Data and index",
      "B": "Data and one pointer( the next node)",
      "C": "Only data",
      "D": "Data and two pointers"
    },
    "answer": "B",
    "explanation": "A singly linked list node contains Data and a Pointer to the next node. Arrays use indexes. Doubly linked lists use two pointers."
  },
  {
    "question": "Which of the following statement is non-functional requirement?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "The system allow user to generate PDF report.",
      "B": "The system respond to user's request within 2 second under normal load",
      "C": "The system allow user to store data on relational database",
      "D": "The system allow user to submit emergency report"
    },
    "answer": "B",
    "explanation": "Non-functional requirements describe how the system performs (performance, security, reliability). Response time is a performance constraint. Options A, C, D describe what the system does (Functional requirements)."
  },
  {
    "question": "In object design, what does the contract typically includes?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "The class diagram and sequence diagram",
      "B": "Project budget and timeline",
      "C": "Invariants, preconditions, post conditions",
      "D": "The use case names and actors role"
    },
    "answer": "C",
    "explanation": "Design by Contract uses Invariants (always true), Preconditions (before execution), and Postconditions (after execution) to define method behavior. Diagrams are models, not the contract logic itself. Project budget and timeline are project management details. Use case names and actors are requirements analysis details."
  },
  {
    "question": "Which of the following OSI layers is NOT correctly matched to its corresponding data Units(PDU)?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Application layer---> Data",
      "B": "Transport layer---> Segment",
      "C": "Physical layer---> Bit",
      "D": "Network layer---> Frame"
    },
    "answer": "D",
    "explanation": "The Network Layer PDU is a Packet. The Data Link Layer PDU is a Frame. Options A, B, C are correctly matched."
  },
  {
    "question": "Which data structure follows LIFO principle?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Graphs",
      "B": "Queues",
      "C": "Stacks",
      "D": "Trees"
    },
    "answer": "C",
    "explanation": "Stacks operate on Last-In, First-Out (LIFO). Queues are FIFO. Graphs and Trees are non-linear structures."
  },
  {
    "question": "Consider the following code snippet:\n```java\nclass Animal{ void sound(){ System.out.println(\"Animal sound\");}}\nclass Dog extends Animal{ void sound(){ System.out.println(\"Bark!\");}}\n```\nWhich OOP concept is illustrated when Dog provides its own version of sound?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Method overriding",
      "B": "Method overloading",
      "C": "Abstraction",
      "D": "Encapsulation"
    },
    "answer": "A",
    "explanation": "Method Overriding occurs when a subclass provides a specific implementation of a method that is already defined in its superclass. Overloading is same name, different parameters in the same class. Abstraction and Encapsulation are different OOP concepts."
  },
  {
    "question": "Which type of grammar is used to generate all possible patterns of strings in a given formal language?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Context-free",
      "B": "Context-sensitive",
      "C": "Recursively enumerable",
      "D": "Regular"
    },
    "answer": "C",
    "explanation": "Recursively Enumerable languages (Type 0) are the most general class, recognized by Turing Machines, capable of generating all computable patterns. Context-free, context-sensitive, and regular are subsets of Recursively Enumerable languages."
  },
  {
    "question": "Which tool is used to troubleshoot the network connectivity?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Ipconfig",
      "B": "Ping",
      "C": "Encryption",
      "D": "Firewall"
    },
    "answer": "B",
    "explanation": "Ping sends ICMP echo requests to test reachability and latency between hosts. Ipconfig shows configuration, doesn't test connectivity actively. Encryption and Firewall are security tools."
  },
  {
    "question": "The time complexity for binary search is:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "$O(n \\cdot \\log(n)^2)$",
      "B": "$O(n^2)$",
      "C": "$O(n)$",
      "D": "$O(\\log n)$"
    },
    "answer": "D",
    "explanation": "Binary search divides the search interval in half each step, resulting in logarithmic time complexity $O(\\log n)$. Linear search is $O(n)$. Quadratic algorithms (e.g., Bubble Sort) are $O(n^2)$."
  },
  {
    "question": "Which type of access specifier is accessible within the same package or subclasses in a different package?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Public",
      "B": "Default",
      "C": "Private",
      "D": "Protected"
    },
    "answer": "D",
    "explanation": "Protected members are accessible within the same package and by subclasses in other packages. Public is accessible everywhere. Default is only within the same package. Private is only within the same class."
  },
  {
    "question": "What is the basic goal of Normalization?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "To decrease data integrity",
      "B": "To reduce redundancy",
      "C": "To maximize transitive dependency",
      "D": "To increase dependency"
    },
    "answer": "B",
    "explanation": "Normalization organizes data to reduce redundancy and improve data integrity by minimizing duplicate data. It increases integrity, not decreases. It aims to remove undesirable dependencies, not maximize them."
  },
  {
    "question": "Which protocol is mostly used for communication between client and server in a web application?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "FTP",
      "B": "SMTP",
      "C": "HTTP",
      "D": "SSH"
    },
    "answer": "C",
    "explanation": "HTTP (HyperText Transfer Protocol) is the foundation of data communication for the World Wide Web. FTP is for file transfer. SMTP is for email. SSH is for secure remote login."
  },
  {
    "question": "Which of the following layers is responsible for encryption, translation and compression?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Presentation layer",
      "B": "Data link layer",
      "C": "Transport layer",
      "D": "Network layer"
    },
    "answer": "A",
    "explanation": "The Presentation Layer (Layer 6) handles data formatting, encryption, compression, and translation. Data link, transport, and network layers handle framing, reliability, and routing respectively."
  },
  {
    "question": "What is the extension of JavaScript file?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": ".javaS",
      "B": ".JS",
      "C": ".java",
      "D": ".CSS"
    },
    "answer": "B",
    "explanation": "JavaScript files typically use the .js extension. .java is for Java source files. .CSS is for Cascading Style Sheets."
  },
  {
    "question": "Why is perception still a challenge for AI—even though systems can recognize faces?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Because perception is unrelated to reasoning",
      "B": "Because AI lacks actuators",
      "C": "Because perception requires common-sense knowledge and robust natural language understanding in open ended worlds",
      "D": "Because sensors are too expensive"
    },
    "answer": "C",
    "explanation": "True perception involves understanding context, common sense, and ambiguous real-world data, which is harder than simple pattern recognition (like faces). Options A, B, D are not the primary theoretical challenges."
  },
  {
    "question": "Which service used to translate domain names to ip address?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "HTTPS",
      "B": "DHCP",
      "C": "HTTP",
      "D": "DNS"
    },
    "answer": "D",
    "explanation": "DNS (Domain Name System) resolves human-readable domain names (e.g., google.com) to IP addresses. DHCP assigns IP addresses to devices. HTTPS and HTTP are web protocols."
  },
  {
    "question": "Which one of following monitors incoming and outgoing network traffic and decides whether to allow or block specific traffic based on a defined set of security rules?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Intrusion detection system(IDS)",
      "B": "Proxy server",
      "C": "Virtual Private network",
      "D": "Firewall"
    },
    "answer": "D",
    "explanation": "A Firewall filters network traffic based on security rules. IDS detects but doesn't necessarily block. Proxy acts as an intermediary. VPN encrypts connections."
  },
  {
    "question": "Consider attributes ID, CITY and NAME. Which one of this can be considered as a super key?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "NAME",
      "B": "ID",
      "C": "CITY",
      "D": "CITY, ID"
    },
    "answer": "D",
    "explanation": "A Super Key is any set of attributes that uniquely identifies a row. While ID alone might be a candidate key, CITY, ID together definitely form a super key (superset of a key). If ID is unique, it is also a super key, but D is explicitly a combination ensuring uniqueness. Name and City are likely not unique."
  },
  {
    "question": "You want to ensure that a method calculateTax() in class Employee cannot be overridden by any subclass. What declaration achieves this?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Abstract double calculateTax();",
      "B": "Final double calculateTax(){...}",
      "C": "Private double calculateTax(){...}",
      "D": "Static double calculateTax(){...}"
    },
    "answer": "B",
    "explanation": "The `final` keyword prevents a method from being overridden by subclasses. Abstract methods must be overridden. Private methods are not visible to subclasses to override. Static methods are hidden, not overridden."
  },
  {
    "question": "Which one of the following identifier name is INVALID in C++ programming language?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "delete",
      "B": "for_cpp",
      "C": "jan2025",
      "D": "Hello"
    },
    "answer": "A",
    "explanation": "`delete` is a reserved keyword in C++ used for memory deallocation. Keywords cannot be used as identifiers. Options B, C, D are valid identifier names."
  },
  {
    "question": "Which one of the following UML building block that defines the static part of the model and represents physical and conceptual elements?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Structural things",
      "B": "Behavioral things",
      "C": "An notational things",
      "D": "Grouping things"
    },
    "answer": "A",
    "explanation": "Structural things (like Classes, Interfaces, Components) represent the static parts of a UML model. Behavioral things (Interactions, State Machines) represent dynamic parts. Grouping things (Packages) organize elements."
  },
  {
    "question": "Which scenario is best suited for UDP rather than TCP protocol?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Live video streaming",
      "B": "Email transmission",
      "C": "Downloading the files",
      "D": "Database update"
    },
    "answer": "A",
    "explanation": "UDP is connectionless and faster, suitable for real-time streaming where occasional packet loss is preferable to latency (unlike TCP which retransmits). Email, file downloading, and database updates require reliable delivery (TCP)."
  },
  {
    "question": "Which type of transparency in distributed database system distributes a relation into sub relations where each sub relation is defined by a subset of the columns of the original relation?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Replication",
      "B": "Location",
      "C": "Horizontal",
      "D": "Vertical"
    },
    "answer": "D",
    "explanation": "Vertical Fragmentation splits a table by columns (attributes). Horizontal fragmentation splits by rows. Replication copies data. Location transparency hides the location of data."
  },
  {
    "question": "In which of the following Learning methods an agent receives feedback in the form of rewards or penalties to maximize cumulative reward?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Supervised learning",
      "B": "Reinforcement learning",
      "C": "Semi-supervised learning",
      "D": "Unsupervised learning"
    },
    "answer": "B",
    "explanation": "Reinforcement Learning involves an agent learning to make decisions by receiving rewards or penalties from the environment. Supervised learning uses labeled data. Unsupervised learning uses unlabeled data to find patterns."
  },
  {
    "question": "After deploying a new software system, users reports that the system slows during peak hour. Which software quality attribute primarily affected?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Maintainability",
      "B": "Performance",
      "C": "Reliability",
      "D": "Usability"
    },
    "answer": "B",
    "explanation": "Performance refers to the responsiveness and resource usage of a system under load. Slowing down indicates a performance issue. Maintainability is ease of modification. Reliability is ability to function without failure. Usability is ease of use."
  },
  {
    "question": "Which one of the following is WRONGLY stated about an importance of security policy?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "To help minimize risk.",
      "B": "To ensure the confidentiality, integrity and availability of data.",
      "C": "To coordinate and enforce a security program across an organization.",
      "D": "To use the system in a passive way"
    },
    "answer": "D",
    "explanation": "Security policies are active guidelines to protect assets. Using a system \"passively\" is not a goal of security policy. Options A, B, C are core goals of security policies."
  },
  {
    "question": "Which of the following is NOT a task of the lexical analyzer?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Generating parse trees",
      "B": "Correlating errors with line numbers",
      "C": "Entering identifiers into the symbol table",
      "D": "Stripping whitespace and comments"
    },
    "answer": "A",
    "explanation": "Generating parse trees is the task of the Syntax Analyzer (Parser). The Lexical Analyzer produces tokens. Correlating errors with line numbers, entering identifiers into the symbol table, and stripping whitespace/comments are tasks performed during lexical analysis."
  },
  {
    "question": "Which sorting algorithm compares each pair of adjacent elements from the beginning of an array and, if they are in reversed order, swaps them; if at least one swaps has been done, repeat step 1.",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Insertion sort",
      "B": "Bubble sort",
      "C": "Selection sort",
      "D": "Shell sort"
    },
    "answer": "B",
    "explanation": "This describes Bubble Sort, which repeatedly steps through the list, compares adjacent elements and swaps them if they are in the wrong order. Insertion sort builds the final sorted array one item at a time. Selection sort selects the minimum element."
  },
  {
    "question": "Which one of the following computer security goal prevents the disclosure of sensitive information to unauthorized users or systems on computer networks?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Confidentiality",
      "B": "Integrity",
      "C": "Cyberspace",
      "D": "Availability"
    },
    "answer": "A",
    "explanation": "Confidentiality ensures that information is not disclosed to unauthorized individuals. Integrity ensures data is not altered. Availability ensures access when needed."
  },
  {
    "question": "Assume that you have IPv4 addresses in binary notation `11000001 10000011 00011011 11111111` and you are requested to change into dotted decimal notation. What is the equivalent IP address in decimal dotted notation?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "192.174.27.255",
      "B": "192.134.67.254",
      "C": "193.130.28.254",
      "D": "193.131.27.255"
    },
    "answer": "D",
    "explanation": "11000001 = 128+64+1 = 193, 10000011 = 128+2+1 = 131, 00011011 = 16+8+2+1 = 27, 11111111 = 255. Result: 193.131.27.255. Options A, B, C have incorrect binary-to-decimal conversion."
  },
  {
    "question": "You have given that Grammar $G1 = (\\{S, A, B\\}, \\{a, b\\}, S, \\{S \\to AB, A \\to a, B \\to b\\})$. Which one is terminal symbol in the give?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "a, b",
      "B": "S",
      "C": "$S \\to AB, A \\to a, B \\to b$",
      "D": "S, A, B"
    },
    "answer": "A",
    "explanation": "Terminals are the basic symbols from which strings are formed (lowercase usually). Non-terminals (uppercase) are variables. Here, `a` and `b` are terminals. S, A, B are Non-terminals. The productions are $S \\to AB$, $A \\to a$, $B \\to b$."
  },
  {
    "question": "Among the following one is NOT the application of queue in the real world.",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "It is used in operating systems for handling interrupts.",
      "B": "It is used to maintain the play list in media players in order",
      "C": "It is used in Depth First search",
      "D": "It is widely used as waiting lists for a single shared resource"
    },
    "answer": "C",
    "explanation": "Depth First Search (DFS) uses a Stack, not a Queue. Breadth First Search (BFS) uses a Queue. Options A, B, D are standard applications of Queues (FIFO)."
  },
  {
    "question": "Which one of the following is disadvantage of circuit switching?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Predictable performance",
      "B": "Low latency",
      "C": "Guaranteed bandwidth",
      "D": "Limited scalability"
    },
    "answer": "D",
    "explanation": "Circuit switching dedicates a path for the duration of the call. This limits the number of simultaneous connections the network can handle (Limited Scalability). Predictable performance, low latency, and guaranteed bandwidth are advantages of circuit switching."
  },
  {
    "question": "A developer stores user login status in both `$_SESSION['user_id']` on the server `document.cookie=\"logged_in=1\"` on the client. An attacker tampers with cookies to set `logged_in=1` without authenticating. Which statement is the most accurate?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "The system is vulnerable — cookie-only checks bypass server session validation",
      "B": "The system is secure — session data cannot be forged without the server-side secret",
      "C": "The system is vulnerable only if session_id is exposed",
      "D": "The system is secure if HTTPS is used"
    },
    "answer": "A",
    "explanation": "If the application relies on the client-side cookie `logged_in=1` for authorization without verifying the server-side `$_SESSION`, it is vulnerable. Client-side data cannot be trusted. Option B assumes the cookie is not checked directly. HTTPS protects transmission, not logic flaws."
  },
  {
    "question": "The language $L=\\{ww^R \\mid w \\in \\{a, b\\}^*\\}$ (even-length palindromes) is:",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Regular",
      "B": "Non-deterministic CFL but not deterministic",
      "C": "Deterministic CFL",
      "D": "Context-sensitive but not context-free"
    },
    "answer": "B",
    "explanation": "Palindromes require matching the second half to the reverse of the first. A Deterministic PDA cannot know where the middle is without a marker. Thus, it is a Non-deterministic CFL. Regular languages cannot count/match halves. It is Context-Free, so not context-sensitive."
  },
  {
    "question": "______________is one of the candidate keys chosen by the database designer to uniquely identify the entity set.",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Super key",
      "B": "Candidate key",
      "C": "Social security key",
      "D": "Primary key"
    },
    "answer": "D",
    "explanation": "A Primary Key is selected from the set of Candidate Keys to uniquely identify records in a table. Super keys may contain extra attributes. Candidate keys are potential primary keys. Social security key is a specific example, not the general term."
  },
  {
    "question": "Which of the following statement about function overloading is TRUE?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Overload function have same name but different parameters/type",
      "B": "Overload function is not supported",
      "C": "Overload function must have different return type",
      "D": "Overload function must have the same number of parameters"
    },
    "answer": "A",
    "explanation": "Function Overloading allows multiple functions with the same name but different parameter lists (type or number). It is supported in C++, Java, etc. Return type alone cannot distinguish overloads. Number of parameters can differ."
  },
  {
    "question": "How does an operating system improve efficiency in a multi-user environment?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "By allowing only one user to access the system at a time",
      "B": "By disabling all background services",
      "C": "By using time-sharing and process scheduling to allocate CPU time fairly among users and processes",
      "D": "By requiring manual intervention for each task"
    },
    "answer": "C",
    "explanation": "Time-sharing and Scheduling allow the OS to switch between tasks quickly, giving the illusion of simultaneous execution and fair resource allocation. Option A describes single-user batch processing. Options B and D reduce efficiency."
  },
  {
    "question": "Which one of the following is not feature of dynamic web page?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Contents can be generated on-the-fly",
      "B": "Changing content or lively",
      "C": "Contain the same prebuilt content each time the page is loaded",
      "D": "Ability to connect to a database"
    },
    "answer": "C",
    "explanation": "Dynamic pages generate content on-the-fly. Containing the same prebuilt content each time is a feature of Static web pages. Options A, B, D are features of dynamic pages."
  },
  {
    "question": "Why should form `<input>` elements include an associated `<label>` with the for attribute?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "It enables offline form storage",
      "B": "It encrypts user data",
      "C": "It increases form submission speed",
      "D": "It improves accessibility: screen readers announce the label when the input is focused"
    },
    "answer": "D",
    "explanation": "Labels are crucial for Accessibility. They allow screen readers to describe the input field to visually impaired users. Labels do not affect storage, encryption, or speed."
  },
  {
    "question": "Which tool is used to collect codes separately compiled or assembled in different object files into a file that is directly executable?",
    "options": ["A", "B", "C", "D"],
    "choices": {
      "A": "Resolver",
      "B": "Assembler",
      "C": "Linker",
      "D": "Loader"
    },
    "answer": "C",
    "explanation": "The Linker combines multiple object files and libraries into a single executable program, resolving external symbols between them. Assembler converts assembly to object code. Loader places the executable into memory for running. Resolver is part of the linking process but not the tool name."
  } 
]
# Information Technology exams (placeholder – add real questions)
questions_it_2015 = []   # 2015 IT exam
questions_it_2016 = []   # 2016 IT exam
questions_it_2017 = []   # 2017 IT exam

exams_by_field = {
    "CS": {
        "2016": questions_cs_2016,
        "2017": questions_cs_2017,
        "2018": questions_cs_2018,
    },
    "IT": {
        "2015": questions_it_2015,
        "2016": questions_it_2016,
        "2017": questions_it_2017,
    },
}
# --------------------------------

# ---------- PERSISTENT USER DATA ----------
USER_DATA_FILE = "users.json"

def load_user_data():
    try:
        with open(USER_DATA_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_user_data(data):
    with open(USER_DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

user_data_store = load_user_data()
# ------------------------------------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show field selection buttons."""
    keyboard = [
        [InlineKeyboardButton("💻 Computer Science", callback_data="field_CS")],
        [InlineKeyboardButton("📡 Information Technology", callback_data="field_IT")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🎓 እንኳን ወደ CSExitExam Bot በደህና መጡ!\n\n"
        " 3 የሙከራ ጥያቄዎች አልዎት.\n"
        "ወደ ሙሉ የexit ጥያቄዎች ለማለፍ, 100 ብር ብቻ መክፈል ይጠበቅብዎታል.\n\n"
        "Please select which year's exam you want to take:",
        reply_markup=reply_markup
    )

async def field_selection_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """When user selects a field, show available years."""
    query = update.callback_query
    await query.answer()

    field = query.data.split("_")[1]  # "CS" or "IT"
    context.user_data['selected_field'] = field

    # Show years available for this field
    years = list(exams_by_field[field].keys())
    keyboard = []
    for year in years:
        keyboard.append([InlineKeyboardButton(f"📅 {year} Exit Exam", callback_data=f"year_{field}_{year}")])
    reply_markup = InlineKeyboardMarkup(keyboard)

    await query.edit_message_text(
        f"📚 {field} Exams – Choose a year:",
        reply_markup=reply_markup
    )

async def year_selection_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """When user selects a year, start the exam (or show 'coming soon')."""
    query = update.callback_query
    await query.answer()

    # Callback data format: year_CS_2016
    parts = query.data.split("_")
    field = parts[1]
    year = parts[2]

    context.user_data['selected_field'] = field
    context.user_data['selected_year'] = year

    # Get the question list
    questions = exams_by_field.get(field, {}).get(year, [])

    if not questions:
        await query.edit_message_text(
            f"⚠️ The {year} {field} exam is not yet available. Please check back later!"
        )
        return

    # Check payment / trial
    user_id = str(update.effective_user.id)
    record = user_data_store.get(user_id, {"paid": False, "trial_used": 0, "last_index": 0, "score": 0})

    if not record["paid"] and record["trial_used"] >= TRIAL_LIMIT:
        # Ask for payment
        await query.edit_message_text(
            "⚠️ ለ ሙከራ የተፈቀዱት ጥያቄዎችን ጨርሰዋል.\n\n"
            "ሙሉውን ጥያቄ ከነ ማብራርያው ለማግኘት 100 ብር ብቻ ይክፈሉ:\n"
            "🏦 CBE Account: 1000713235001 Mr Fasil degife\n"
            "📱 Telebirr: 0961764025  Fasil degife\n\n"
            "ከ ከፈሉ ቦሃላ, ስክሪንሹቱን እዚሁ bot ላይ ይላኩት. ወድያው ሁሉም ጥያቄዎች ክፍት ይሆናሉ ያለገደብ ይጠቀማሉ."
        )
        return

    # Start the exam
    context.user_data['q_index'] = 0
    context.user_data['score'] = 0
    context.user_data['user_id'] = user_id
    await show_question(update, context, edit_message=query.message)

async def show_question(update: Update, context: ContextTypes.DEFAULT_TYPE, edit_message=None):
    q_index = context.user_data['q_index']
    field = context.user_data['selected_field']
    year = context.user_data['selected_year']
    questions = exams_by_field[field][year]

    if q_index >= len(questions):
        # Exam finished
        score = context.user_data['score']
        total = len(questions)
        text = f"✅ {field} {year} Exam completed!\n\nYour score: {score} / {total}\n\nType /start to choose another exam."
        if edit_message:
            await edit_message.edit_text(text)
        else:
            await update.effective_message.reply_text(text)
        return

    q = questions[q_index]
    keyboard = []
    for opt in q['options']:
        if opt in q['choices']:
            keyboard.append([InlineKeyboardButton(f"{opt}. {q['choices'][opt]}", callback_data=opt)])
    reply_markup = InlineKeyboardMarkup(keyboard)

    question_text = f"📝 {field} {year} – Question {q_index + 1} of {len(questions)}:\n\n{q['question']}"

    if edit_message:
        await edit_message.edit_text(question_text, reply_markup=reply_markup)
    else:
        await update.effective_message.reply_text(question_text, reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    # Handle field selection
    if query.data.startswith("field_"):
        await field_selection_handler(update, context)
        return

    # Handle year selection
    if query.data.startswith("year_"):
        await year_selection_handler(update, context)
        return

    # Handle "Next" button
    if query.data == "next":
        await show_question(update, context, edit_message=query.message)
        return

    # Handle answer selection
    user_id = str(update.effective_user.id)
    record = user_data_store.get(user_id, {"paid": False, "trial_used": 0, "last_index": 0, "score": 0})
    field = context.user_data['selected_field']
    year = context.user_data['selected_year']
    questions = exams_by_field[field][year]
    q_index = context.user_data.get('q_index', 0)

    if q_index >= len(questions):
        await query.edit_message_text("Exam already finished. Use /start to choose another exam.")
        return

    q = questions[q_index]
    selected = query.data
    correct = q.get('answer', '?')

    # Build review message
    msg = f"📝 {field} {year} – Question {q_index + 1}:\n\n{q['question']}\n\n"
    for opt in q['options']:
        if opt in q['choices']:
            msg += f"{opt}. {q['choices'][opt]}\n"
    msg += "\n"

    if correct == '?':
        msg += f"⚠️ No correct answer provided.\n\n{q['explanation']}"
    elif selected == correct:
        context.user_data['score'] = context.user_data.get('score', 0) + 1
        msg += f"✅ Correct!\n\n{q['explanation']}"
    else:
        msg += f"❌ Wrong. Correct answer: {correct}\n\n{q['explanation']}"

    # Increment index
    next_index = q_index + 1
    context.user_data['q_index'] = next_index

    # Update trial usage if not paid
    if not record["paid"]:
        record["trial_used"] = record.get("trial_used", 0) + 1
        record["last_index"] = next_index
        record["score"] = context.user_data['score']
        user_data_store[user_id] = record
        save_user_data(user_data_store)

    # Check if trial ended
    if not record["paid"] and record["trial_used"] >= TRIAL_LIMIT:
        payment_msg = msg + "\n\n---\n⚠️ You have used all free questions.\n\nTo continue with all exams, please pay 100 ETB to:\n🏦 CBE: 1000713235001\n📱 Telebirr: 0961764025\n\nThen send a screenshot here. An admin will verify and grant access."
        await query.edit_message_text(payment_msg)
    else:
        next_button = InlineKeyboardMarkup([
            [InlineKeyboardButton("➡️ Next Question", callback_data="next")]
        ])
        await query.edit_message_text(msg, reply_markup=next_button)

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Forward payment screenshot to admin."""
    user = update.effective_user
    await update.message.reply_text("📸 Screenshot received. Admin will verify your payment shortly.")

    caption = f"Payment screenshot from {user.full_name} (ID: {user.id})"
    await context.bot.send_photo(
        chat_id=ADMIN_CHAT_ID,
        photo=update.message.photo[-1].file_id,
        caption=caption
    )

async def grant_access(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Admin command to grant full access to a user."""
    if update.effective_user.id != ADMIN_CHAT_ID:
        await update.message.reply_text("⛔ Unauthorized.")
        return

    if not context.args:
        await update.message.reply_text("Usage: /grant <user_id>")
        return

    target_user_id = context.args[0]
    if target_user_id in user_data_store:
        user_data_store[target_user_id]["paid"] = True
    else:
        user_data_store[target_user_id] = {"paid": True, "trial_used": 0, "last_index": 0, "score": 0}
    save_user_data(user_data_store)

    await update.message.reply_text(f"✅ User {target_user_id} has been granted full access to all exams.")
    try:
        await context.bot.send_message(
            chat_id=int(target_user_id),
            text="✅ Payment verified! You now have full access to all exams.\n\nType /start to choose an exam."
        )
    except:
        pass

async def lock_access(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Admin command to revoke full access."""
    if update.effective_user.id != ADMIN_CHAT_ID:
        await update.message.reply_text("⛔ Unauthorized.")
        return

    if not context.args:
        await update.message.reply_text("Usage: /lock <user_id>")
        return

    target_user_id = context.args[0]
    if target_user_id in user_data_store:
        user_data_store[target_user_id]["paid"] = False
        save_user_data(user_data_store)
        await update.message.reply_text(f"🔒 User {target_user_id} has been locked.")
        try:
            await context.bot.send_message(
                chat_id=int(target_user_id),
                text="⚠️ Your access has been revoked. Contact admin if this is a mistake."
            )
        except:
            pass
    else:
        await update.message.reply_text(f"User {target_user_id} not found.")

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("grant", grant_access))
    app.add_handler(CommandHandler("lock", lock_access))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))

    print("🤖 Bot is running... Press Ctrl+C to stop.")
    app.run_polling()

if __name__ == "__main__":
    main()