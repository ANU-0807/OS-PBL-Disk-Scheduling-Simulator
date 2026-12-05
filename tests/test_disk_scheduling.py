"""
Automated tests for the Disk Scheduling Simulator (src/main.py).

Uses only Python's built-in unittest module.

Every expected value below was worked out BY HAND first (see TEST_CASES.md),
so the tests check main.py against independent answers.

Run from the project's main folder (the one that contains src and tests):
    python -m unittest discover -s tests -v
"""

import contextlib
import io
import os
import sys
import unittest
from unittest import mock

# Make "import main" find src/main.py, wherever the tests are started from.
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))

import main  # noqa: E402  (this is src/main.py)


# The standard example queue used in TC1 and TC2
QUEUE_1 = [98, 183, 37, 122, 14, 124, 65, 67]


# ---------------------------------------------------------------------------
# TC1: standard example, SCAN direction = left
# ---------------------------------------------------------------------------
class TestTC1StandardLeft(unittest.TestCase):
    head = 53

    def test_fcfs(self):
        seq, total = main.fcfs(self.head, QUEUE_1)
        self.assertEqual(seq, [98, 183, 37, 122, 14, 124, 65, 67])
        self.assertEqual(total, 640)

    def test_sstf(self):
        seq, total = main.sstf(self.head, QUEUE_1)
        self.assertEqual(seq, [65, 67, 37, 14, 98, 122, 124, 183])
        self.assertEqual(total, 236)

    def test_scan_left(self):
        seq, path, total = main.scan(self.head, QUEUE_1, "left")
        self.assertEqual(seq, [37, 14, 65, 67, 98, 122, 124, 183])
        self.assertEqual(path, [37, 14, 0, 65, 67, 98, 122, 124, 183])
        self.assertEqual(total, 236)   # 53 to 0 = 53, then 0 to 183 = 183


# ---------------------------------------------------------------------------
# TC2: same input as TC1, SCAN direction = right
# ---------------------------------------------------------------------------
class TestTC2StandardRight(unittest.TestCase):
    head = 53

    def test_fcfs_and_sstf_do_not_depend_on_direction(self):
        self.assertEqual(main.fcfs(self.head, QUEUE_1)[1], 640)
        self.assertEqual(main.sstf(self.head, QUEUE_1)[1], 236)

    def test_scan_right(self):
        seq, path, total = main.scan(self.head, QUEUE_1, "right")
        self.assertEqual(seq, [65, 67, 98, 122, 124, 183, 37, 14])
        self.assertEqual(path, [65, 67, 98, 122, 124, 183, 199, 37, 14])
        self.assertEqual(total, 331)   # 53 to 199 = 146, then 199 to 14 = 185


# ---------------------------------------------------------------------------
# TC3: SSTF tie-breaking (head 50, requests 40 and 60 are both 10 away)
# ---------------------------------------------------------------------------
class TestTC3SstfTie(unittest.TestCase):
    head = 50

    def test_tie_picks_first_in_original_queue(self):
        # 40 comes first in the queue, so 40 is served first
        seq, total = main.sstf(self.head, [40, 60])
        self.assertEqual(seq, [40, 60])
        self.assertEqual(total, 30)

    def test_tie_with_queue_order_reversed(self):
        # now 60 comes first in the queue, so 60 is served first
        seq, total = main.sstf(self.head, [60, 40])
        self.assertEqual(seq, [60, 40])
        self.assertEqual(total, 30)

    def test_fcfs(self):
        seq, total = main.fcfs(self.head, [40, 60])
        self.assertEqual(seq, [40, 60])
        self.assertEqual(total, 30)

    def test_scan_left(self):
        seq, path, total = main.scan(self.head, [40, 60], "left")
        self.assertEqual(seq, [40, 60])
        self.assertEqual(path, [40, 0, 60])
        self.assertEqual(total, 110)   # 10 + 40 + 60


# ---------------------------------------------------------------------------
# TC4: SCAN with no requests ahead of the head (head 50, right, requests 10 20)
# ---------------------------------------------------------------------------
class TestTC4NothingAhead(unittest.TestCase):
    head = 50
    queue = [10, 20]

    def test_fcfs(self):
        seq, total = main.fcfs(self.head, self.queue)
        self.assertEqual(seq, [10, 20])
        self.assertEqual(total, 50)    # 40 + 10

    def test_sstf(self):
        seq, total = main.sstf(self.head, self.queue)
        self.assertEqual(seq, [20, 10])
        self.assertEqual(total, 40)    # 30 + 10

    def test_scan_still_goes_to_boundary(self):
        seq, path, total = main.scan(self.head, self.queue, "right")
        self.assertEqual(seq, [20, 10])
        self.assertEqual(path, [199, 20, 10])
        self.assertEqual(total, 338)   # 149 + 179 + 10


# ---------------------------------------------------------------------------
# TC5: duplicate requests and a request at the current head
#      (head 100, right, requests 100 150 50 50)
# ---------------------------------------------------------------------------
class TestTC5DuplicatesAndRequestAtHead(unittest.TestCase):
    head = 100
    queue = [100, 150, 50, 50]

    def test_fcfs(self):
        seq, total = main.fcfs(self.head, self.queue)
        self.assertEqual(seq, [100, 150, 50, 50])
        self.assertEqual(total, 150)   # 0 + 50 + 100 + 0

    def test_sstf(self):
        # 100 first (distance 0). Then 150 and 50 are both 50 away:
        # 150 comes first in the original queue, so 150 is chosen.
        seq, total = main.sstf(self.head, self.queue)
        self.assertEqual(seq, [100, 150, 50, 50])
        self.assertEqual(total, 150)   # 0 + 50 + 100 + 0

    def test_scan_right(self):
        seq, path, total = main.scan(self.head, self.queue, "right")
        self.assertEqual(seq, [100, 150, 50, 50])
        self.assertEqual(path, [100, 150, 199, 50, 50])
        self.assertEqual(total, 248)   # 0 + 50 + 49 + 149 + 0

    def test_duplicates_are_kept(self):
        # both copies of 50 must appear in every sequence
        for seq in (main.fcfs(self.head, self.queue)[0],
                    main.sstf(self.head, self.queue)[0],
                    main.scan(self.head, self.queue, "right")[0]):
            self.assertEqual(seq.count(50), 2)
            self.assertEqual(len(seq), len(self.queue))


# ---------------------------------------------------------------------------
# Extra edge cases: SCAN boundary behaviour and general safety checks
# ---------------------------------------------------------------------------
class TestExtraEdgeCases(unittest.TestCase):

    def test_scan_head_already_on_left_boundary(self):
        # head 0, direction left: movement to the boundary is 0, then reverse
        seq, path, total = main.scan(0, [10, 5], "left")
        self.assertEqual(seq, [5, 10])
        self.assertEqual(path, [0, 5, 10])
        self.assertEqual(total, 10)

    def test_scan_head_already_on_right_boundary(self):
        seq, path, total = main.scan(199, [150, 100], "right")
        self.assertEqual(seq, [150, 100])
        self.assertEqual(path, [199, 150, 100])
        self.assertEqual(total, 99)

    def test_scan_requests_at_both_boundaries(self):
        # head 100, right, requests at 199 and 0: the boundary step adds 0
        seq, path, total = main.scan(100, [199, 0], "right")
        self.assertEqual(seq, [199, 0])
        self.assertEqual(path, [199, 199, 0])
        self.assertEqual(total, 298)   # 99 + 0 + 199

    def test_single_request_equal_to_head(self):
        self.assertEqual(main.fcfs(10, [10]), ([10], 0))
        self.assertEqual(main.sstf(10, [10]), ([10], 0))
        self.assertEqual(main.scan(10, [10], "left"), ([10], [10, 0], 10))

    def test_original_queue_is_not_changed(self):
        queue = [90, 10, 50]
        main.fcfs(40, queue)
        main.sstf(40, queue)
        main.scan(40, queue, "left")
        self.assertEqual(queue, [90, 10, 50])

    def test_total_movement_helper(self):
        self.assertEqual(main.total_movement(53, [98, 183]), 45 + 85)
        self.assertEqual(main.total_movement(5, []), 0)


# ---------------------------------------------------------------------------
# Input validation tests.
# input() is replaced by a fake list of typed answers, and the printed error
# messages are captured so we can check them.
# ---------------------------------------------------------------------------
def run_with_typed(function, typed_answers):
    """Call function() while 'typing' the given answers.
    Returns (value returned, everything the function printed)."""
    printed = io.StringIO()
    with mock.patch("builtins.input", side_effect=typed_answers):
        with contextlib.redirect_stdout(printed):
            value = function()
    return value, printed.getvalue()


class TestInputValidation(unittest.TestCase):

    def test_empty_queue_is_rejected_then_valid_accepted(self):
        value, text = run_with_typed(main.read_requests, ["", "   ", "5 7"])
        self.assertEqual(value, [5, 7])
        self.assertEqual(text.count("cannot be empty"), 2)

    def test_request_out_of_range_is_rejected(self):
        value, text = run_with_typed(main.read_requests, ["10 200", "-1 5", "199 0"])
        self.assertEqual(value, [199, 0])
        self.assertIn("out of range", text)

    def test_non_numeric_request_is_rejected(self):
        value, text = run_with_typed(main.read_requests, ["10 abc", "4.5", "10"])
        self.assertEqual(value, [10])
        self.assertIn("not a whole number", text)

    def test_commas_and_extra_spaces_are_accepted(self):
        value, _ = run_with_typed(main.read_requests, ["  98,183 ,, 37  "])
        self.assertEqual(value, [98, 183, 37])

    def test_duplicates_are_accepted_in_input(self):
        value, _ = run_with_typed(main.read_requests, ["50 50 70"])
        self.assertEqual(value, [50, 50, 70])

    def test_head_validation(self):
        value, text = run_with_typed(main.read_head, ["abc", "-5", "200", "53"])
        self.assertEqual(value, 53)
        self.assertIn("whole number", text)
        self.assertIn("between 0 and 199", text)

    def test_head_boundary_values_are_valid(self):
        self.assertEqual(run_with_typed(main.read_head, ["0"])[0], 0)
        self.assertEqual(run_with_typed(main.read_head, ["199"])[0], 199)

    def test_direction_validation(self):
        value, text = run_with_typed(main.read_direction, ["up", "", "LEFT"])
        self.assertEqual(value, "left")        # upper case is accepted
        self.assertIn("'left' or 'right'", text)

        value, _ = run_with_typed(main.read_direction, [" Right "])
        self.assertEqual(value, "right")


if __name__ == "__main__":
    unittest.main(verbosity=2)
