"""Case 2.19.9: rebuild the public review of three bugs (Anthropic, 17 September 2025).

Stated inputs come from the review and the status page. The two models are ours and say so:
1. touched(): how many users meet at least one bad answer when each request, or each session, is a new draw.
2. answers_needed(): how large a test must be to notice a fault that hits a share f of requests and costs D points on those.
"""
import math
import random
from datetime import date

START = date(2025, 8, 5)                                   # first misrouted requests
BUGS = [("Wrong servers", date(2025, 8, 5), date(2025, 9, 4), date(2025, 9, 16)), ("Corrupted output", date(2025, 8, 25), date(2025, 9, 2), None), ("Lossy search for the top token", date(2025, 8, 25), date(2025, 9, 12), None)]
SHARE_START, SHARE_PEAK, BEDROCK, VERTEX = .008, .16, .0018, .000004
Z = 1.959964 + .841621                                     # 95% confidence, 80% power
FLIPS = 2 * (.0778 + .0668 + .0721 + .0813) / 4            # share of questions on which two runs of one model disagree, Epoch AI logs


def touched(share, draws):
    return 1 - (1 - share) ** draws


def draws_for(target, share):
    return math.log(1 - target) / math.log(1 - share)


def simulate(sticky, users, sessions=21, requests=40, seed=1):
    """Equal users, 30 days: 17 sessions at 0.8%, then 4 at an average of 4%. Returns share of users touched, share of bad requests, bad requests for each touched user."""
    r = random.Random(seed); hit = bad = 0
    for _ in range(users):
        b = 0
        for s in range(sessions):
            f = SHARE_START if s < 17 else .04
            b += (requests if r.random() < f else 0) if sticky else sum(r.random() < f for _ in range(requests))
        bad += b; hit += b > 0
    return hit / users, bad / (users * sessions * requests), bad / hit


def answers_needed(share, points):
    d = share * points / 100
    return Z ** 2 * FLIPS / d ** 2


def change(a, b):
    """Change between two pooled pass rates in points, with the 95% margin."""
    p, q = a[0] / a[1], b[0] / b[1]
    return 100 * (q - p), 196 * math.sqrt(p * (1 - p) / a[1] + q * (1 - q) / b[1])


SPRING = ((649, 1159), (829, 1476))                        # MarginLab, before 4 March 2026; 4 March to 7 April
MAY = ((750, 1146), (128, 250))                            # 21 April to 22 May; 23 to 27 May 2026

if __name__ == "__main__":
    a, fix, done = BUGS[0][1], BUGS[0][2], BUGS[0][3]
    print("bug 1: days until the fix", (fix - a).days, "| until the rollout ended", (done - a).days, "| all three live, days", (date(2025, 9, 2) - date(2025, 8, 26)).days + 1)
    print("peak against start", round(SHARE_PEAK / SHARE_START), "| against Bedrock", round(SHARE_PEAK / BEDROCK), "| against Vertex, more than", round(SHARE_PEAK / VERTEX), "| Bedrock against Vertex", round(BEDROCK / VERTEX))
    print("blind routing: 30% touched after", round(draws_for(.3, SHARE_START)), "requests; after 200:", round(touched(SHARE_START, 200), 2), "; after 1,000:", round(touched(SHARE_START, 1000), 4))
    for st, n in ((False, 3000), (True, 20000)):
        print("sticky" if st else "blind", [round(x, 4) for x in simulate(st, n)])
    for f in (SHARE_START, SHARE_PEAK):
        print(f"share {f:.1%}, 50 points lost: average moves {f * 50:.1f} points, answers needed on each side {answers_needed(f, 50):,.0f}")
    print("spring 2026", [round(x, 1) for x in change(*SPRING)], "| May 2026", [round(x, 1) for x in change(*MAY)])
