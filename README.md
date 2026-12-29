# CampusFind – Lost and Found Management System

**A Data Structures and Algorithms Mini Project**

**University:** Chanakya University, Bangalore  
**Course:** B.Tech – V Semester  
**Academic Year:** 2026–2027  
**Project Name:** CampusFind  
**Submission Date:** 28 December 2026

---

Live Application URL:
https://dsa-project-muzh.onrender.com

GitHub Repository: 
https://github.com/premkumar7995/DSA_project



## 1. Project Overview

CampusFind is a web-based Lost and Found Management System designed to help students and campus members report, search, and recover lost belongings within a university campus.

The project demonstrates the practical application of Data Structures and Algorithms (DSA) through a simple web application. It provides an organized platform for reporting lost and found items, searching records, suggesting possible matches, managing claims, and restoring deleted records.

The main objective is to connect theoretical DSA concepts with a real-world campus problem.

## 2. Objectives

- Provide a centralized platform for lost and found items.
- Allow users to report lost and found belongings.
- Implement searching and sorting using DSA techniques.
- Suggest possible matches based on item categories.
- Manage item claims using a FIFO queue.
- Support undo functionality using a LIFO stack.
- Display algorithm performance and execution time.
- Demonstrate the practical use of data structures in a real-world application.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database management |
| HTML | Web page structure |
| CSS | User interface styling |
| JavaScript | Frontend interaction |
| Git | Version control |
| GitHub | Source code hosting |

## 4. Data Structures and Algorithms Implemented

### F1 – Linked List (CRUD Operations)

A linked list is used to demonstrate the management of lost and found item records.

Operations:
- Create new item records.
- Read and display records.
- Update existing records.
- Delete item records.

### F2 – Searching Algorithms

The project implements:

- Linear Search: Searches records sequentially.
- Custom Hash Table: Uses hashing to locate records efficiently.

The implementation handles collisions and unsuccessful searches.

### F3 – Sorting Algorithms

Two sorting algorithms are implemented:

- Bubble Sort
- Insertion Sort

Records can be sorted using item names and dates.

### F4 – Hash Table and Matching System

A category-based hash table is used to organize items.

The matching system suggests possible lost and found item matches based on category and predefined rules.

**Note:** Suggested matches are only recommendations and do not prove ownership.

### F5 – FIFO Queue (Claim Management)

A First In, First Out (FIFO) queue is used to manage item claims.

- Claims are added to the queue.
- Claims are processed in their submission order.
- A reviewer can approve or reject a claim.
- An item is marked as returned only after approval.

### F6 – LIFO Stack (Undo Operation)

A Last In, First Out (LIFO) stack is used to demonstrate undo functionality.

- Deleted records can be restored.
- The most recently deleted record is restored first.
- Related indexes are updated when records are restored.

### F7 – Performance Analysis

The application displays algorithm performance information, including:

- Execution time.
- Number of comparisons where applicable.
- Input size.
- Performance comparison for different record counts.

Benchmark input sizes include:
- 50 records
- 100 records
- 500 records

## 5. Project Folder Structure

```text
DSA_project/
│
└── CampusFind/
    │
    ├── app.py
    ├── database.py
    ├── dsa.py
    ├── requirements.txt
    ├── README.md
    ├── Procfile
    ├── TEST_RESULTS.txt
    ├── CampusFind_Final_report.docx
    │
    ├── templates/
    │   ├── base.html
    │   ├── index.html
    │   ├── items.html
    │   ├── report.html
    │   ├── matches.html
    │   ├── claims.html
    │   └── performance.html
    │
    ├── static/
    │   └── style.css
    │
    ├── screenshots/
    │   ├── 01_dashboard overview.png
    │   ├── 02_report item.png
    │   ├── 03_explore.png
    │   ├── 04_claims.png
    │   ├── 05_dsa performance.png
    │   ├── 06.1_dsa performance.png
    │   ├── 07_undo.png
    │   └── 08_test result.png
    │
    └── tests/
        └── test_dsa.py
```

## 6. Installation and Setup

### Prerequisites

Install the following before running the project:

- Python 3.10 or later
- Git
- A web browser

### Step 1: Clone the Repository

```bash
git clone https://github.com/premkumar7995/DSA_project.git
```

### Step 2: Navigate to the Project Folder

```bash
cd DSA_project/CampusFind
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

### Step 5: Open the Application

Open your browser and visit:

```text
http://127.0.0.1:5000
```

The application should now be available locally.

## 7. Running Tests

Run the automated DSA tests using:

```bash
python -m unittest discover -s tests -v
```

The project test evidence records:

- 8 tests passed.
- 0 tests failed.
- 1 warning.

The test results are also included in `TEST_RESULTS.txt`.

## 8. Performance Analysis

The application includes performance comparisons for different input sizes.

The recorded benchmark values are:

| Records | Bubble Sort (ms) | Insertion Sort (ms) | Linear Search (ms) |
|---:|---:|---:|---:|
| 50 | 0.2628 | 0.1316 | 0.0084 |
| 100 | 0.9015 | 1.0064 | 0.0306 |
| 500 | 66.2956 | 31.7890 | 0.1721 |

Execution times may vary depending on hardware, system load, and runtime environment.

## 9. Time Complexity Analysis

| Algorithm / Data Structure | Average or Typical Time Complexity |
|---|---|
| Linked List Traversal | O(n) |
| Linear Search | O(n) |
| Hash Table Search | O(1) average, O(n) worst case |
| Bubble Sort | O(n²) |
| Insertion Sort | O(n²) |
| Queue Enqueue | O(1) |
| Queue Dequeue | O(1) |
| Stack Push | O(1) |
| Stack Pop | O(1) |

Actual complexity depends on the operation and implementation details.

## 10. Testing Scenarios

The project requirements include testing the following scenarios:

- Duplicate item names.
- Unsuccessful searches.
- No matching lost and found items.
- Empty queue operations.
- Empty stack operations.
- Multiple item claims.
- Undo after deleting an item.
- Performance comparison for different input sizes.

Automated test results and manual testing evidence should be considered separately.

## 11. Screenshots

Screenshots demonstrating the application are available in the `screenshots/` folder.

They include:

1. Dashboard overview.
2. Report item page.
3. Explore items page.
4. Claims management page.
5. DSA performance page.
6. Additional performance results.
7. Undo operation.
8. Test results.

## 12. Limitations

- Matching suggestions are based on predefined rules and do not guarantee item ownership.
- The project uses a basic claim review workflow.
- Performance measurements depend on the execution environment.
- The project is intended as an academic demonstration rather than a production-ready university-wide service.
- Public demonstrations should use synthetic data instead of real personal information.

## 13. Future Enhancements

- User authentication and role-based access.
- Image-based item matching.
- Email or notification alerts.
- Improved claim verification.
- Advanced search filters.
- Mobile-friendly interface.
- More detailed performance analysis.

## 14. Live Project

**Live Application URL:**
https://dsa-project-muzh.onrender.com

**GitHub Repository:**  
https://github.com/premkumar7995/DSA_project

## 15. Conclusion

CampusFind demonstrates how fundamental Data Structures and Algorithms can be applied to solve a practical campus problem.

The project combines linked lists, hash tables, searching algorithms, sorting algorithms, FIFO queues, and LIFO stacks in a web-based Lost and Found Management System.

It provides practical experience in Python programming, database integration, web development, algorithm implementation, testing, and version control.
