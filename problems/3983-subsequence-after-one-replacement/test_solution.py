from itertools import combinations, product
from solution import Solution

solve = Solution().canMakeSubsequence

def brute(s, t):
    return any(sum(a != b for a, b in zip(s, seq)) <= 1
               for seq in combinations(t, len(s)))

cases = [("abc","xayc",True), ("abc","axy",False),
         ("abc","axbyc",True), ("abcd","abc",False),
         ("a","z",True), ("abc","ayxxc",True)]
for s,t,expected in cases:
    assert solve(s,t) == expected, (s,t)
words = ["".join(chars) for n in range(7) for chars in product("ab", repeat=n)]
for s in words:
    for t in words:
        assert solve(s,t) == brute(s,t), (s,t)
print(f"Passed {len(cases)} examples and {len(words)**2} exhaustive cases.")
