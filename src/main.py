"""
Disk Scheduling Simulator (FCFS, SSTF, SCAN)
Operating System Mini PBL - Project 4

Author  : <Your Name>   (SAP ID: <Your SAP ID>)
Language: Python 3 (standard library only)

The program reads the initial head position, a request queue and the SCAN
direction. It then runs FCFS, SSTF and SCAN and shows, for each algorithm,
the service sequence, the head movement at every step and the total head
movement. At the end it prints a comparison table.

Disk size: cylinders 0 to 199.
"""

MIN_CYLINDER = 0
MAX_CYLINDER = 199


# ---------------------------------------------------------------------------
# Helper function
# ---------------------------------------------------------------------------
def total_movement(start, path):
    """Add up |new position - old position| for every move along the path."""
    total = 0
    current = start
    for position in path:
        total = total + abs(position - current)
        current = position
    return total


# ---------------------------------------------------------------------------
# The three scheduling algorithms
# ---------------------------------------------------------------------------
def fcfs(head, requests):
    """FCFS: serve the requests exactly in the order they arrived."""
    sequence = list(requests)               # copy, so the original is not changed
    total = total_movement(head, sequence)
    return sequence, total


def sstf(head, requests):
    """SSTF: always serve the pending request closest to the current head.

    Tie rule: if two requests are the same distance away, the one that comes
    first in the original queue is chosen. min() returns the first smallest
    item it finds, and 'pending' keeps the original order, so this works.
    """
    pending = list(requests)                # requests not yet served
    sequence = []
    current = head
    total = 0

    while len(pending) > 0:
        # find the nearest pending request (first one wins on a tie)
        nearest = min(pending, key=lambda r: abs(r - current))
        total = total + abs(nearest - current)
        current = nearest
        sequence.append(nearest)
        pending.remove(nearest)             # removes one copy (duplicates are safe)

    return sequence, total


def scan_sweeps(head, requests, direction):
    """Split the requests into the first sweep and the second sweep for SCAN.

    Returns (first_sweep, second_sweep, boundary).
    A request at the same cylinder as the head belongs to the first sweep.
    """
    if direction == "left":
        # go down to 0 first, serving requests at or below the head
        first = sorted([r for r in requests if r <= head], reverse=True)
        second = sorted([r for r in requests if r > head])
        boundary = MIN_CYLINDER
    else:
        # go up to 199 first, serving requests at or above the head
        first = sorted([r for r in requests if r >= head])
        second = sorted([r for r in requests if r < head], reverse=True)
        boundary = MAX_CYLINDER
    return first, second, boundary


def scan(head, requests, direction):
    """SCAN (elevator): move to the disk boundary, then reverse.

    The head always travels to the boundary (0 or 199), even if no request is
    near it, and that distance is counted. After reversing, it stops at the
    last request (it does not go to the other end).

    Returns (service sequence, head path including the boundary, total).
    """
    first, second, boundary = scan_sweeps(head, requests, direction)
    path = first + [boundary] + second      # the boundary visit is part of the path
    sequence = first + second               # the boundary is NOT a served request
    total = total_movement(head, path)
    return sequence, path, total


# ---------------------------------------------------------------------------
# Input functions (each one keeps asking until the input is valid)
# ---------------------------------------------------------------------------
def read_head():
    """Read the initial head position (integer 0 to 199)."""
    while True:
        text = input("Enter initial head position (0-199): ").strip()
        try:
            value = int(text)
        except ValueError:
            print("  Error: please enter a whole number, e.g. 53.")
            continue
        if value < MIN_CYLINDER or value > MAX_CYLINDER:
            print("  Error: head position must be between 0 and 199.")
            continue
        return value


def read_requests():
    """Read the request queue. Spaces and/or commas can separate the numbers."""
    while True:
        text = input("Enter request queue (e.g. 98 183 37 122 14 124 65 67): ")
        parts = text.replace(",", " ").split()
        if len(parts) == 0:
            print("  Error: the request queue cannot be empty.")
            continue

        requests = []
        valid = True
        for part in parts:
            try:
                value = int(part)
            except ValueError:
                print("  Error: '" + part + "' is not a whole number.")
                valid = False
                break
            if value < MIN_CYLINDER or value > MAX_CYLINDER:
                print("  Error: request " + str(value) +
                      " is out of range. Valid range is 0 to 199.")
                valid = False
                break
            requests.append(value)

        if valid:
            return requests


def read_direction():
    """Read the SCAN direction: 'left' (toward 0) or 'right' (toward 199)."""
    while True:
        text = input("Enter SCAN direction (left/right): ").strip().lower()
        if text == "left" or text == "right":
            return text
        print("  Error: please type 'left' or 'right'.")


# ---------------------------------------------------------------------------
# Output functions
# ---------------------------------------------------------------------------
def display_result(name, head, sequence, path, total, boundary_index=None):
    """Print the service sequence, every head movement and the total.

    path           : the positions the head visits, in order
    boundary_index : position in 'path' of the SCAN boundary visit (or None)
    """
    print()
    print("=" * 60)
    print(name)
    print("=" * 60)
    print("Service sequence : " + " -> ".join(str(r) for r in sequence))
    print("Head movement step by step:")

    current = head
    for i in range(len(path)):
        position = path[i]
        distance = abs(position - current)
        note = ""
        if boundary_index is not None and i == boundary_index:
            note = "   (disk boundary)"
        print("  " + str(current) + " -> " + str(position) +
              " = " + str(distance) + note)
        current = position

    print("Total head movement = " + str(total) + " cylinders")


def display_comparison(results):
    """Print a comparison table. 'results' is a list of (name, total)."""
    print()
    print("=" * 60)
    print("COMPARISON")
    print("=" * 60)
    print("{:<18}{}".format("Algorithm", "Total head movement"))
    print("-" * 40)
    for name, total in results:
        print("{:<18}{}".format(name, total))
    print("-" * 40)

    # find the lowest total (more than one algorithm can tie)
    lowest = min(total for name, total in results)
    best = [name for name, total in results if total == lowest]
    print("Lowest total head movement: " + " and ".join(best) +
          " (" + str(lowest) + ")")


# ---------------------------------------------------------------------------
# Main program
# ---------------------------------------------------------------------------
def run_simulation():
    """Read input once, run all three algorithms and show the results."""
    print()
    print("Disk cylinders: 0 to 199")
    head = read_head()
    requests = read_requests()
    direction = read_direction()

    print()
    print("Initial head position : " + str(head))
    print("Request queue         : " + " ".join(str(r) for r in requests))
    print("SCAN direction        : " + direction)

    # FCFS (path is the same as the service sequence)
    fcfs_seq, fcfs_total = fcfs(head, requests)
    display_result("FCFS (First Come First Served)",
                   head, fcfs_seq, fcfs_seq, fcfs_total)

    # SSTF (path is the same as the service sequence)
    sstf_seq, sstf_total = sstf(head, requests)
    display_result("SSTF (Shortest Seek Time First)",
                   head, sstf_seq, sstf_seq, sstf_total)

    # SCAN (the path includes the boundary visit)
    scan_seq, scan_path, scan_total = scan(head, requests, direction)
    first, second, boundary = scan_sweeps(head, requests, direction)
    display_result("SCAN (Elevator, direction: " + direction + ")",
                   head, scan_seq, scan_path, scan_total,
                   boundary_index=len(first))

    display_comparison([("FCFS", fcfs_total),
                        ("SSTF", sstf_total),
                        ("SCAN (" + direction + ")", scan_total)])


def main():
    print("=" * 60)
    print("DISK SCHEDULING SIMULATOR  (FCFS, SSTF, SCAN)")
    print("=" * 60)

    try:
        while True:
            run_simulation()
            print()
            answer = input("Run again? (y/n): ").strip().lower()
            if answer != "y":
                break
    except (EOFError, KeyboardInterrupt):
        # input ended or Ctrl+C was pressed: exit politely instead of crashing
        print()

    print("Thank you. Exiting the simulator.")


if __name__ == "__main__":
    main()
