import sys


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    m = int(data[0])
    p = int(data[1])

    g = gcd(m, p)
    m_over_g = m // g
    p_over_g = p // g

    # They meet at the fountain iff both m/g and p/g are odd
    if (m_over_g & 1) == 1 and (p_over_g & 1) == 1:
        # Minimal time is lcm(m, p) = m // g * p
        ans = (m // g) * p
        print(ans)
    else:
        print(-1)


if __name__ == "__main__":
    solve()
