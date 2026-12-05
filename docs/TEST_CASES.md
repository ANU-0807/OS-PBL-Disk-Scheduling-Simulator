# Test Cases and Verification: Disk Scheduling Simulator

**Student:** `<Your Name>` | **SAP ID:** `<Your SAP ID>` | **Course:** Operating System Mini PBL

Disk: cylinders 0 to 199. SCAN goes to the disk boundary before reversing. SSTF ties go to the request that is first in the original queue (see `Project_Blueprint.md`).

## 1. How these results were verified

1. **Expected results were calculated by hand first**, step by step, from the algorithm rules, before looking at the program's output.
2. **`src/main.py` was then run** on each test case, and its service sequence and total were compared with the hand-calculated values. All 15 comparisons (5 test cases x 3 algorithms) matched.
3. **Automated tests** in `tests/test_disk_scheduling.py` check the same values. All 30 tests passed when run.
4. The "Actual program output" blocks below were captured by running `main.py` in a Linux environment with Python 3.13, feeding each input through standard input. The output is identical when you run the program yourself on Windows.
5. **Screenshots are not included.** You need to take them yourself on your own computer (see section 5).

## 2. Summary of results

Total head movement, in cylinders:

| Test case | Head | Queue | SCAN dir | FCFS | SSTF | SCAN | Lowest |
|---|---|---|---|---|---|---|---|
| TC1 | 53 | 98 183 37 122 14 124 65 67 | left | 640 | 236 | 236 | SSTF and SCAN |
| TC2 | 53 | 98 183 37 122 14 124 65 67 | right | 640 | 236 | 331 | SSTF |
| TC3 | 50 | 40 60 | left | 30 | 30 | 110 | FCFS and SSTF |
| TC4 | 50 | 10 20 | right | 50 | 40 | 338 | SSTF |
| TC5 | 100 | 100 150 50 50 | right | 150 | 150 | 248 | FCFS and SSTF |

## 3.1 TC1: Standard textbook example, SCAN direction left

**Purpose:** Basic check of all three algorithms with SCAN going left.

**Input**

- Initial head position: `53`
- Request queue: `98 183 37 122 14 124 65 67`
- SCAN direction: `left`

**Expected result (calculated by hand)**

| Algorithm | Service sequence | Head movement calculation | Total |
|---|---|---|---|
| FCFS | 98 -> 183 -> 37 -> 122 -> 14 -> 124 -> 65 -> 67 | 45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = 640 | **640** |
| SSTF | 65 -> 67 -> 37 -> 14 -> 98 -> 122 -> 124 -> 183 | 12 + 2 + 30 + 23 + 84 + 24 + 2 + 59 = 236 | **236** |
| SCAN | 37 -> 14 -> 65 -> 67 -> 98 -> 122 -> 124 -> 183 | 16 + 23 + 14 + 65 + 2 + 31 + 24 + 2 + 59 = 236 (53 to 0 = 53, then 0 to 183 = 183) | **236** |

**Actual program output (captured from `main.py`)**

```text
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
```

**Result:** Actual output matched the expected values for FCFS, SSTF and SCAN. **Status: PASS**

**Observation:** SSTF and SCAN tie for the lowest total, so both are listed as best.

**Screenshot:** `docs/screenshots/TC1.png` (to be taken by you)

---

## 3.2 TC2: Same input as TC1, SCAN direction right

**Purpose:** Shows that the SCAN direction changes the result, while FCFS and SSTF stay the same.

**Input**

- Initial head position: `53`
- Request queue: `98 183 37 122 14 124 65 67`
- SCAN direction: `right`

**Expected result (calculated by hand)**

| Algorithm | Service sequence | Head movement calculation | Total |
|---|---|---|---|
| FCFS | 98 -> 183 -> 37 -> 122 -> 14 -> 124 -> 65 -> 67 | same as TC1 | **640** |
| SSTF | 65 -> 67 -> 37 -> 14 -> 98 -> 122 -> 124 -> 183 | same as TC1 | **236** |
| SCAN | 65 -> 67 -> 98 -> 122 -> 124 -> 183 -> 37 -> 14 | 12 + 2 + 31 + 24 + 2 + 59 + 16 + 162 + 23 = 331 (53 to 199 = 146, then 199 to 14 = 185) | **331** |

**Actual program output (captured from `main.py`)**

```text
Initial head position : 53
Request queue         : 98 183 37 122 14 124 65 67
SCAN direction        : right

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
SCAN (Elevator, direction: right)
============================================================
Service sequence : 65 -> 67 -> 98 -> 122 -> 124 -> 183 -> 37 -> 14
Head movement step by step:
  53 -> 65 = 12
  65 -> 67 = 2
  67 -> 98 = 31
  98 -> 122 = 24
  122 -> 124 = 2
  124 -> 183 = 59
  183 -> 199 = 16   (disk boundary)
  199 -> 37 = 162
  37 -> 14 = 23
Total head movement = 331 cylinders

============================================================
COMPARISON
============================================================
Algorithm         Total head movement
----------------------------------------
FCFS              640
SSTF              236
SCAN (right)      331
----------------------------------------
Lowest total head movement: SSTF (236)
```

**Result:** Actual output matched the expected values for FCFS, SSTF and SCAN. **Status: PASS**

**Observation:** SCAN going right costs 331, compared with 236 going left, for the same queue.

**Screenshot:** `docs/screenshots/TC2.png` (to be taken by you)

---

## 3.3 TC3: SSTF tie-breaking

**Purpose:** 40 and 60 are both 10 cylinders from the head. SSTF must pick 40, the first in the queue.

**Input**

- Initial head position: `50`
- Request queue: `40 60`
- SCAN direction: `left`

**Expected result (calculated by hand)**

| Algorithm | Service sequence | Head movement calculation | Total |
|---|---|---|---|
| FCFS | 40 -> 60 | 10 + 20 = 30 | **30** |
| SSTF | 40 -> 60 | 10 + 20 = 30 | **30** |
| SCAN | 40 -> 60 | 10 + 40 + 60 = 110 (50 to 40, 40 to boundary 0, then 0 to 60) | **110** |

**Actual program output (captured from `main.py`)**

```text
Initial head position : 50
Request queue         : 40 60
SCAN direction        : left

============================================================
FCFS (First Come First Served)
============================================================
Service sequence : 40 -> 60
Head movement step by step:
  50 -> 40 = 10
  40 -> 60 = 20
Total head movement = 30 cylinders

============================================================
SSTF (Shortest Seek Time First)
============================================================
Service sequence : 40 -> 60
Head movement step by step:
  50 -> 40 = 10
  40 -> 60 = 20
Total head movement = 30 cylinders

============================================================
SCAN (Elevator, direction: left)
============================================================
Service sequence : 40 -> 60
Head movement step by step:
  50 -> 40 = 10
  40 -> 0 = 40   (disk boundary)
  0 -> 60 = 60
Total head movement = 110 cylinders

============================================================
COMPARISON
============================================================
Algorithm         Total head movement
----------------------------------------
FCFS              30
SSTF              30
SCAN (left)       110
----------------------------------------
Lowest total head movement: FCFS and SSTF (30)
```

**Result:** Actual output matched the expected values for FCFS, SSTF and SCAN. **Status: PASS**

**Observation:** SCAN is much higher here because it must travel to the boundary at 0 first.

**Screenshot:** `docs/screenshots/TC3.png` (to be taken by you)

---

## 3.4 TC4: SCAN with no requests ahead of the head

**Purpose:** All requests are behind the head. SCAN still goes to the boundary (199) first.

**Input**

- Initial head position: `50`
- Request queue: `10 20`
- SCAN direction: `right`

**Expected result (calculated by hand)**

| Algorithm | Service sequence | Head movement calculation | Total |
|---|---|---|---|
| FCFS | 10 -> 20 | 40 + 10 = 50 | **50** |
| SSTF | 20 -> 10 | 30 + 10 = 40 | **40** |
| SCAN | 20 -> 10 | 149 + 179 + 10 = 338 (50 to 199 = 149, then 199 to 20 = 179, then 20 to 10 = 10) | **338** |

**Actual program output (captured from `main.py`)**

```text
Initial head position : 50
Request queue         : 10 20
SCAN direction        : right

============================================================
FCFS (First Come First Served)
============================================================
Service sequence : 10 -> 20
Head movement step by step:
  50 -> 10 = 40
  10 -> 20 = 10
Total head movement = 50 cylinders

============================================================
SSTF (Shortest Seek Time First)
============================================================
Service sequence : 20 -> 10
Head movement step by step:
  50 -> 20 = 30
  20 -> 10 = 10
Total head movement = 40 cylinders

============================================================
SCAN (Elevator, direction: right)
============================================================
Service sequence : 20 -> 10
Head movement step by step:
  50 -> 199 = 149   (disk boundary)
  199 -> 20 = 179
  20 -> 10 = 10
Total head movement = 338 cylinders

============================================================
COMPARISON
============================================================
Algorithm         Total head movement
----------------------------------------
FCFS              50
SSTF              40
SCAN (right)      338
----------------------------------------
Lowest total head movement: SSTF (40)
```

**Result:** Actual output matched the expected values for FCFS, SSTF and SCAN. **Status: PASS**

**Observation:** SCAN is the worst here, because the head travels to the far boundary even though no request is there.

**Screenshot:** `docs/screenshots/TC4.png` (to be taken by you)

---

## 3.5 TC5: Duplicate requests and a request at the current head

**Purpose:** Request 100 is at the head (0 movement), 50 appears twice, and SSTF has a tie (150 and 50 are both 50 away).

**Input**

- Initial head position: `100`
- Request queue: `100 150 50 50`
- SCAN direction: `right`

**Expected result (calculated by hand)**

| Algorithm | Service sequence | Head movement calculation | Total |
|---|---|---|---|
| FCFS | 100 -> 150 -> 50 -> 50 | 0 + 50 + 100 + 0 = 150 | **150** |
| SSTF | 100 -> 150 -> 50 -> 50 | 0 + 50 + 100 + 0 = 150 (tie between 150 and 50: 150 is first in the queue) | **150** |
| SCAN | 100 -> 150 -> 50 -> 50 | 0 + 50 + 49 + 149 + 0 = 248 (100, 150, boundary 199, then 50 and 50) | **248** |

**Actual program output (captured from `main.py`)**

```text
Initial head position : 100
Request queue         : 100 150 50 50
SCAN direction        : right

============================================================
FCFS (First Come First Served)
============================================================
Service sequence : 100 -> 150 -> 50 -> 50
Head movement step by step:
  100 -> 100 = 0
  100 -> 150 = 50
  150 -> 50 = 100
  50 -> 50 = 0
Total head movement = 150 cylinders

============================================================
SSTF (Shortest Seek Time First)
============================================================
Service sequence : 100 -> 150 -> 50 -> 50
Head movement step by step:
  100 -> 100 = 0
  100 -> 150 = 50
  150 -> 50 = 100
  50 -> 50 = 0
Total head movement = 150 cylinders

============================================================
SCAN (Elevator, direction: right)
============================================================
Service sequence : 100 -> 150 -> 50 -> 50
Head movement step by step:
  100 -> 100 = 0
  100 -> 150 = 50
  150 -> 199 = 49   (disk boundary)
  199 -> 50 = 149
  50 -> 50 = 0
Total head movement = 248 cylinders

============================================================
COMPARISON
============================================================
Algorithm         Total head movement
----------------------------------------
FCFS              150
SSTF              150
SCAN (right)      248
----------------------------------------
Lowest total head movement: FCFS and SSTF (150)
```

**Result:** Actual output matched the expected values for FCFS, SSTF and SCAN. **Status: PASS**

**Observation:** Both copies of 50 are served. The repeated 50 adds 0 movement. FCFS and SSTF tie for lowest.

**Screenshot:** `docs/screenshots/TC5.png` (to be taken by you)

---

## 4. Automated tests (`tests/test_disk_scheduling.py`)

The test file contains 30 tests in 7 groups: one for each of TC1 to TC5, one for extra edge cases and one for input validation. All 30 passed when run.

| Required edge case | Where it is tested |
|---|---|
| SSTF tie-breaking | TC3 (both queue orders), TC5 |
| Duplicate requests | TC5, and `test_duplicates_are_accepted_in_input` |
| Request at the current head | TC5, and `test_single_request_equal_to_head` |
| Empty queue validation | `test_empty_queue_is_rejected_then_valid_accepted` (empty and spaces-only input) |
| SCAN goes to the boundary | TC1, TC2, TC4 |
| SCAN head already on a boundary | `test_scan_head_already_on_left_boundary`, `..._right_boundary` |
| Requests at cylinders 0 and 199 | `test_scan_requests_at_both_boundaries` |
| Out-of-range, non-numeric, decimal and invalid direction input | `TestInputValidation` group |
| Original queue is not changed | `test_original_queue_is_not_changed` |

I also deliberately broke a copy of `main.py` in two ways (SSTF choosing the last tied request, and SCAN not counting the boundary). The tests failed both times (3 and 9 failures), which shows they detect real mistakes. The real `main.py` was not changed.

**To run them on Windows**, open Command Prompt in the project's main folder (the one containing `src` and `tests`) and run:

```
python -m unittest discover -s tests -v
```

A passing run ends with `Ran 30 tests` and `OK`.

## 5. How to take the screenshots (to do yourself)

1. Open Command Prompt in the `src` folder and run `python main.py`.
2. Type the input of a test case (head, queue, direction). The input is listed under each test case above.
3. When the full result and the comparison table are visible, take a screenshot (Windows key + Shift + S).
4. Save it as `docs/screenshots/TC1.png`, `TC2.png` and so on. Type `n` when asked "Run again?".
5. Also take one screenshot of the automated tests passing (`docs/screenshots/automated_tests.png`).
6. If the output is longer than the window, make the window taller or capture it in two screenshots.

Do not submit screenshots that you did not take yourself.
