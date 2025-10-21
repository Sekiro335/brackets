import sys
import heapq


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    it = iter(data)
    try:
        n = next(it)
        k = next(it)
    except StopIteration:
        print(-1)
        return

    # Read container masses
    a = []
    for _ in range(n):
        try:
            a.append(next(it))
        except StopIteration:
            # Not enough numbers
            print(-1)
            return

    # Read per-kg prices for trucks (assume number of trucks equals n)
    b = [x for x in it]
    if len(b) < n:
        # If input is malformed (fewer than n prices), fail gracefully
        print(-1)
        return
    b = b[:n]

    # Sort containers by mass descending (heaviest first)
    a.sort(reverse=True)
    # Sort truck prices ascending for two-pointer sweep
    b.sort()

    total_cost = 0
    j = 0  # pointer over prices b
    # max-heap of candidate prices not exceeding k // mass
    heap = []  # store negatives to simulate max-heap

    for mass in a:
        # Add all trucks affordable for this mass (price <= k // mass)
        limit = k // mass
        while j < n and b[j] <= limit:
            heapq.heappush(heap, -b[j])
            j += 1
        if not heap:
            print(-1)
            return
        best_price = -heapq.heappop(heap)
        total_cost += mass * best_price

    print(total_cost)


if __name__ == "__main__":
    solve()
