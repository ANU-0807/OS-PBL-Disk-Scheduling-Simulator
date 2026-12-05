# Project Blueprint: Disk Scheduling Simulator (Python 3)

**Course:** Operating System, Mini PBL (Project 4: Disk Scheduling Simulator)
**Student:** `<Your Name>` | **SAP ID:** `<Your SAP ID>` | **Faculty:** `<Faculty Name>`
**Submission type:** Individual

This is the master plan for Parts 2 to 6. Later parts must follow it. If something changes, update this file first.

---

## 1. Project specification

### 1.1 What the program does
It simulates how a disk's read/write head moves to serve a queue of cylinder requests. It runs three algorithms on the same input and shows, for each one, the service order and the total head movement.

### 1.2 Inputs

| Input | Rule | Example |
|---|---|---|
| Initial head position | Integer, 0 to 199 | `53` |
| Request queue | One or more integers, each 0 to 199, separated by spaces or commas | `98 183 37 122 14 124 65 67` |
| SCAN direction | `left` (toward 0) or `right` (toward 199) | `left` |

### 1.3 Outputs (for each algorithm)
1. Name of the algorithm
2. Service sequence (the order in which requests are served)
3. Head path (for SCAN: shows the boundary visit; for the others it equals the service sequence)
4. Movement for each step (for example, 53 -> 98 = 45)
5. Total head movement in cylinders

At the end, a small **comparison table** shows all three totals and names the algorithm with the lowest total.

### 1.4 Features (kept small on purpose)
- Command-line program. No GUI and no external libraries.
- Disk size fixed at **cylinders 0 to 199** (constant `MAX_CYLINDER = 199`).
- Input validation with clear error messages and re-prompting.
- Option to run again with new input.

### 1.5 Out of scope
C-SCAN/LOOK, seek time in milliseconds, rotational latency, a GUI, reading from files, and requests arriving over time.

---

## 2. Folder structure and file contents

Submission folder name (from the guidelines): `OS_PBL_Group_<No>_Disk_Scheduling`

```
OS_PBL_Group_<No>_Disk_Scheduling/
├── src/
│   └── main.py
├── tests/
│   └── test_disk_scheduling.py
├── docs/
│   ├── Project_Report.docx
│   ├── Project_Report.pdf
│   ├── flowchart.png
│   ├── VIVA_QUESTIONS.md
│   └── screenshots/
├── TEST_CASES.md
├── README.md
└── .gitignore
```

| Path | Contents | Made in |
|---|---|---|
| `src/main.py` | All code: 3 algorithm functions, input validation, output display, `main()` | Part 2 |
| `tests/test_disk_scheduling.py` | Automated tests using Python's built-in `unittest`, which check the algorithm results | Part 3 |
| `TEST_CASES.md` | 4 or 5 test cases with input, expected output and actual output | Part 3 |
| `docs/screenshots/` | Screenshots of the program running each test case (taken by you, since I can't take them for you) | Part 3, by you |
| `README.md` | Title, student details, language, requirements, run steps, sample output | Part 4 |
| `.gitignore` | Ignores `__pycache__/`, `*.pyc` and similar | Part 4 |
| `docs/Project_Report.docx` | Editable report, 5 to 8 pages, 11 sections (see section 8) | Part 5 |
| `docs/Project_Report.pdf` | PDF export of the report, which is what the guidelines require for submission | Part 5, exported by you |
| `docs/flowchart.png` | Flowchart of the main program flow | Part 6 |
| `docs/VIVA_QUESTIONS.md` | Viva questions and answers | Part 6 |

Naming note: the screenshot suggested `PROJECT_REPORT.pdf`. I use the Word file as the editable source and the PDF as the submission copy.

---

## 3. Key terms (used in the code, report and viva)

- **Cylinder:** a track position on the disk. Here: 0 to 199.
- **Head movement (seek distance):** the distance in cylinders between two consecutive head positions, always `|new - old|`.
- **Total head movement:** the sum of all head movements. A smaller total is better.
- **Service sequence:** the order in which the requests are served.

---

## 4. How each algorithm works in this project

### 4.1 FCFS (First Come First Served)
Serve requests exactly in the order they appear in the queue.
Total movement = |h - r1| + |r1 - r2| + |r2 - r3| + ...

### 4.2 SSTF (Shortest Seek Time First)
From the current head position, repeatedly pick the pending request with the smallest distance, serve it, and move the head there.
**Tie rule (decided):** if two pending requests are the same distance away, pick the one that appears **first in the original queue**.

### 4.3 SCAN (Elevator)
1. The head moves in the chosen direction and serves every request on the way, in the order it meets them.
2. **The head always goes all the way to the disk boundary** (0 for left, 199 for right), even if no request is near it. That distance counts toward the total.
3. The head then reverses and serves the remaining requests in the order it meets them.
4. After the reversal, the head stops at the last request. It does not travel to the other end.

The boundary visit appears in the head path, but it is not a "served request" and does not appear in the service sequence, unless the user actually has a request at that cylinder.

---

## 5. Pseudocode

### 5.1 Helper: total movement
```
function total_movement(start, path):
    total = 0
    current = start
    for each position p in path:
        total = total + |p - current|
        current = p
    return total
```

### 5.2 FCFS
```
function FCFS(head, requests):
    sequence = copy of requests
    total = total_movement(head, sequence)
    return sequence, total
```

### 5.3 SSTF
```
function SSTF(head, requests):
    pending = copy of requests
    sequence = empty list
    current = head
    total = 0
    while pending is not empty:
        pick the request in pending with the smallest |request - current|
            (if tied, pick the one that comes first in pending, which keeps the original order)
        total = total + |request - current|
        current = request
        add request to sequence
        remove that one request from pending
    return sequence, total
```

### 5.4 SCAN
```
function SCAN(head, requests, direction):
    if direction == "left":
        first_sweep  = requests with value <= head, sorted from high to low
        second_sweep = requests with value >  head, sorted from low to high
        boundary = 0
    else:   # right
        first_sweep  = requests with value >= head, sorted from low to high
        second_sweep = requests with value <  head, sorted from high to low
        boundary = 199

    path = first_sweep + [boundary] + second_sweep
    sequence = first_sweep + second_sweep
    total = total_movement(head, path)
    return sequence, path, total
```

### 5.5 Main flow
```
repeat:
    head      = read and validate head (0..199)
    requests  = read and validate queue (each 0..199, not empty)
    direction = read and validate direction (left/right)

    for each algorithm in [FCFS, SSTF, SCAN]:
        run algorithm
        display sequence, step movements and total

    display comparison table and the best algorithm
    ask: "Run again? (y/n)"
until user says n
```

---

## 6. Overall working flow

```
START
  |
  v
Read head position  --invalid--> show error, ask again
  |
  v
Read request queue  --invalid--> show error, ask again
  |
  v
Read SCAN direction --invalid--> show error, ask again
  |
  v
Run FCFS --> display
  |
  v
Run SSTF --> display
  |
  v
Run SCAN --> display
  |
  v
Show comparison table
  |
  v
Run again? --yes--> back to "Read head position"
  |no
  v
END
```

The graphical flowchart (`flowchart.png`) will be drawn from this in Part 6.

---

## 7. Assumptions and edge cases

### 7.1 Assumptions
1. The disk has cylinders 0 to 199, so there are 200 positions.
2. All requests are already in the queue when the simulation starts.
3. Moving one cylinder costs one unit of head movement. Seek time in ms is ignored.
4. All three algorithms start from the same head position and the same queue.
5. A request at the head's current position is served first, with 0 movement.

### 7.2 Edge cases and decided behaviour

| Case | Behaviour |
|---|---|
| Empty queue | Rejected. The user is asked again. |
| Head or request below 0 or above 199 | Rejected with a message showing the valid range. |
| Non-numeric input (e.g. `abc`) | Rejected with a message. The program does not crash. |
| Direction not `left` or `right` (case-insensitive) | Rejected. The user is asked again. |
| Duplicate requests (e.g. `50 50 70`) | Allowed. Each is served in turn and appears in the sequence. A repeated position adds 0 movement. |
| Request equal to the head position | Served first with 0 movement (in SCAN, it is in the first sweep). |
| SSTF tie | The request earliest in the original queue is chosen. |
| SCAN with no requests ahead of the head | The head still goes to the boundary, then reverses. |
| SCAN when the head is already on the boundary (e.g. head 0, direction left) | Movement to the boundary is 0, then it reverses. |
| Request exactly at 0 or 199 | Served normally. No extra boundary distance is added when the head is already there. |
| Single request | Works normally for all three algorithms. |
| Extra spaces or commas in the queue | Both are accepted as separators. |

### 7.3 Worked example (checked)

Input: head = 53, queue = `98 183 37 122 14 124 65 67`

| Algorithm | Service sequence | Total head movement |
|---|---|---|
| FCFS | 98, 183, 37, 122, 14, 124, 65, 67 | **640** |
| SSTF | 65, 67, 37, 14, 98, 122, 124, 183 | **236** |
| SCAN (left) | 37, 14, 65, 67, 98, 122, 124, 183 (path passes through 0) | **236** |
| SCAN (right) | 65, 67, 98, 122, 124, 183, 37, 14 (path passes through 199) | **331** |

How the figures are derived:
- SCAN (left): 53 -> 0 is 53, and 0 -> 183 is 183, so the total is 236.
- SCAN (right): 53 -> 199 is 146, and 199 -> 14 is 185, so the total is 331.

I confirmed these figures with a short scratch calculation script, which is not the project code. The real program will be run and tested in Part 3.

---

## 8. Report plan (Part 5)

Format follows the sample reports: Times New Roman 10.5 pt, Letter page size, cover table, numbered headings. Single student, with no group member section.

| # | Section | Content |
|---|---|---|
| Cover | Title, course, student name and SAP ID, faculty, date | Placeholders |
| 1 | Introduction | Why disk scheduling matters, seek time |
| 2 | Problem Statement | Given head and queue, find the service order and total movement |
| 3 | Objectives | 3 to 4 points |
| 4 | OS Concepts Used | Disk structure, FCFS, SSTF, SCAN |
| 5 | Methodology and Algorithm | Steps, pseudocode and flowchart |
| 6 | Implementation | Python 3, functions, key code |
| 7 | Test Data and Results | Test case outputs and screenshots |
| 8 | Testing | Test case table |
| 9 | Conclusion and Learning Outcomes | What was achieved and learned |
| 10 | Limitations and Future Scope | e.g. add C-SCAN and LOOK |
| 11 | References | Silberschatz, Galvin and Gagne (*Operating System Concepts*) and class notes |

---

## 9. Test plan (Part 3)

| ID | Purpose | Input |
|---|---|---|
| TC1 | Standard textbook case, SCAN left | head 53, `98 183 37 122 14 124 65 67`, left |
| TC2 | Same queue, SCAN right | same, right |
| TC3 | SSTF tie-break | head 50, `40 60`, either direction |
| TC4 | SCAN with nothing ahead of the head | head 50, `10 20`, right |
| TC5 | Duplicate request and request at head | head 100, `100 150 50 50`, right |

For each test case, the real output will be produced by running the program, compared with a hand-calculated expected result, and listed in `TEST_CASES.md`.

---

## 10. Rules for the remaining parts

1. Follow the function names and behaviour in this blueprint.
2. Code stays beginner-friendly: plain functions, no classes, comments on every function.
3. Outputs are never invented. Only real program runs are reported.
4. Personal details stay as placeholders: `<Your Name>`, `<Your SAP ID>`, `<Faculty Name>`, `<Group No>`, `<Date>`.
5. After each part, wait for your approval before the next.
