# Disk Scheduling Simulator

A simple Python 3 program that simulates **FCFS**, **SSTF** and **SCAN** disk scheduling and compares how far the disk head moves for each one.

> Operating System Mini PBL, Project 4: Disk Scheduling Simulator

## Student Details

| Item | Details |
|---|---|
| Name | `<Your Name>` |
| SAP ID | `<Your SAP ID>` |
| Course / Semester | `<Course / Semester>` |
| Faculty | `<Faculty Name>` |
| Institution | `<Institution Name>` |
| Submission Date | `<Date>` |
| GitHub Repository | <https://github.com/ANU-0807/OS-PBL-Disk-Scheduling-Simulator> |

## Introduction

A hard disk reads and writes data using a moving read/write head. When many programs ask for data at different places on the disk, the operating system must decide **in which order to serve the requests**. A good order reduces head movement and makes disk access faster. This decision is called **disk scheduling**.

This project takes the head's starting position, a queue of cylinder requests and a SCAN direction. It then runs three disk scheduling algorithms and shows the service order, the head movement at every step and the total head movement. The disk has **cylinders 0 to 199**.

## Objectives

1. Understand how disk scheduling affects head movement.
2. Implement the FCFS, SSTF and SCAN algorithms in Python.
3. Calculate and display the total head movement for each algorithm.
4. Compare the algorithms on the same input and test them with different cases.

## Operating System Concepts Used

- **Disk structure:** a disk is divided into cylinders (tracks). Here they are numbered 0 to 199.
- **Seek:** moving the head from one cylinder to another.
- **Seek distance (head movement):** the number of cylinders crossed, which is `|new position - old position|`.
- **Total head movement:** the sum of all seek distances. A smaller total means less seek time.
- **Disk scheduling:** choosing the order in which pending requests are served.

## Algorithms

### 1. FCFS (First Come First Served)
Requests are served in exactly the order they arrive.
- Simple and fair, but it can cause a lot of unnecessary head movement.

### 2. SSTF (Shortest Seek Time First)
From the current head position, the pending request with the **smallest distance** is served next.
- Usually gives much less head movement than FCFS.
- **Tie rule in this project:** if two requests are equally far away, the one that appears **first in the original queue** is chosen.
- A request far from the head may wait a long time (starvation).

### 3. SCAN (Elevator algorithm)
The head moves in the chosen direction (`left` toward 0, or `right` toward 199), serving requests on the way, like a lift.
- **In this project, the head always goes all the way to the disk boundary (0 or 199)** before reversing. That distance is included in the total.
- After reversing, it serves the remaining requests and stops at the last one.
- A request at the head's own position is served first, with 0 movement.

## Features

- Runs FCFS, SSTF and SCAN on the same input.
- Shows the service sequence, the head movement for each step and the total head movement.
- Shows a comparison table and names the algorithm with the lowest total.
- Checks every input and asks again if it is wrong (the program does not crash).
- Accepts requests separated by spaces and/or commas, and accepts duplicate requests.
- Lets you run again with new input without restarting.
- Uses only the Python standard library, with no installation of extra packages.

## Folder Structure

```
OS-PBL-Disk-Scheduling-Simulator/
├── src/
│   └── main.py                      # the simulator (all 3 algorithms)
├── tests/
│   └── test_disk_scheduling.py      # 30 automated tests (unittest)
├── docs/
│   ├── PROJECT_BLUEPRINT.md         # project plan, algorithm rules and pseudocode
│   ├── TEST_CASES.md                # 5 test cases with inputs and outputs
│   └── screenshots/                 # screenshots of the test cases
├── README.md                        # this file
└── .gitignore                       # files Git should ignore
```

## Requirements

| Requirement | Details |
|---|---|
| Language | Python 3 |
| Python version | 3.8 or later (check with `python --version`) |
| Operating system | Windows (also works on Linux and macOS) |
| External libraries | None. Only the standard library is used. |

If Python is not installed, download it from <https://www.python.org/downloads/>. During installation, **tick "Add Python to PATH"**.

## How to Run (Windows)

1. **Get the project.** Either download the folder as a ZIP from GitHub and extract it, or clone it:
   ```
   git clone https://github.com/ANU-0807/OS-PBL-Disk-Scheduling-Simulator.git
   ```
2. **Open Command Prompt** (press the Windows key, type `cmd`, press Enter).
3. **Go to the `src` folder** (use your own path):
   ```
   cd path\to\OS-PBL-Disk-Scheduling-Simulator\src
   ```
   Tip: you can also open the folder in File Explorer, click the address bar, type `cmd` and press Enter.
4. **Run the program:**
   ```
   python main.py
   ```
   If `python` is not recognised, try `py main.py`.
5. **Enter the three inputs when asked:**
   - Initial head position, a whole number from 0 to 199 (e.g. `53`)
   - Request queue, numbers from 0 to 199 (e.g. `98 183 37 122 14 124 65 67`)
   - SCAN direction: `left` or `right`
6. Read the results. When asked `Run again? (y/n)`, type `y` to try new input or `n` to exit.

## How to Run the Automated Tests

1. Open Command Prompt in the **main project folder** (the one that contains `src` and `tests`).
2. Run:
   ```
   python -m unittest discover -s tests -v
   ```
   If `python` is not recognised, try `py -m unittest discover -s tests -v`.
3. A successful run ends with:
   ```
   Ran 30 tests in ...s

   OK
   ```

## Sample Input and Output

**Input:** head = `53`, queue = `98 183 37 122 14 124 65 67`, direction = `left`

```text
============================================================
DISK SCHEDULING SIMULATOR  (FCFS, SSTF, SCAN)
============================================================

Disk cylinders: 0 to 199
Enter initial head position (0-199): 53
Enter request queue (e.g. 98 183 37 122 14 124 65 67): 98 183 37 122 14 124 65 67
Enter SCAN direction (left/right): left

Initial head position : 53
Request queue         : 98 183 37 122 14 124 65 67
SCAN direction        : left

============================================================
FCFS (First Come First Served)
============================================================
Service sequence : 98 -> 183 -> 37 -> 122 -> 14 -> 124 -> 65 -> 67
Head movement step by step:
  53 -> 98 = 45
  98 -> 183 = 85
  183 -> 37 = 146
  37 -> 122 = 85
  122 -> 14 = 108
  14 -> 124 = 110
  124 -> 65 = 59
  65 -> 67 = 2
Total head movement = 640 cylinders

============================================================
SSTF (Shortest Seek Time First)
============================================================
Service sequence : 65 -> 67 -> 37 -> 14 -> 98 -> 122 -> 124 -> 183
Head movement step by step:
  53 -> 65 = 12
  65 -> 67 = 2
  67 -> 37 = 30
  37 -> 14 = 23
  14 -> 98 = 84
  98 -> 122 = 24
  122 -> 124 = 2
  124 -> 183 = 59
Total head movement = 236 cylinders

============================================================
SCAN (Elevator, direction: left)
============================================================
Service sequence : 37 -> 14 -> 65 -> 67 -> 98 -> 122 -> 124 -> 183
Head movement step by step:
  53 -> 37 = 16
  37 -> 14 = 23
  14 -> 0 = 14   (disk boundary)
  0 -> 65 = 65
  65 -> 67 = 2
  67 -> 98 = 31
  98 -> 122 = 24
  122 -> 124 = 2
  124 -> 183 = 59
Total head movement = 236 cylinders

============================================================
COMPARISON
============================================================
Algorithm         Total head movement
----------------------------------------
FCFS              640
SSTF              236
SCAN (left)       236
----------------------------------------
Lowest total head movement: SSTF and SCAN (left) (236)

Run again? (y/n): n
Thank you. Exiting the simulator.
```

The SCAN line `14 -> 0 = 14 (disk boundary)` shows the head going to the boundary before reversing. That distance is counted in the total.

## Testing Summary

Five test cases were calculated by hand and compared with the program's output. All matched, and all 30 automated tests passed. Full details, inputs and outputs are in [`docs/TEST_CASES.md`](docs/TEST_CASES.md).

| Test case | Head | Queue | SCAN direction | FCFS | SSTF | SCAN | What it checks |
|---|---|---|---|---|---|---|---|
| TC1 | 53 | 98 183 37 122 14 124 65 67 | left | 640 | 236 | 236 | Standard example |
| TC2 | 53 | 98 183 37 122 14 124 65 67 | right | 640 | 236 | 331 | SCAN direction changes the result |
| TC3 | 50 | 40 60 | left | 30 | 30 | 110 | SSTF tie-breaking |
| TC4 | 50 | 10 20 | right | 50 | 40 | 338 | SCAN with no requests ahead |
| TC5 | 100 | 100 150 50 50 | right | 150 | 150 | 248 | Duplicates and a request at the head |

(Values are the total head movement in cylinders.)

## Assumptions and Limitations

- The disk has cylinders 0 to 199, and every move of one cylinder costs one unit.
- All requests are present from the start, and no new requests arrive during the simulation.
- Seek time in milliseconds and rotational delay are not modelled.
- Only FCFS, SSTF and SCAN are implemented. C-SCAN and LOOK are possible future additions.

## References

1. Silberschatz, A., Galvin, P. B. and Gagne, G., *Operating System Concepts*, 10th Edition.
2. Class notes and lecture material on disk scheduling.
