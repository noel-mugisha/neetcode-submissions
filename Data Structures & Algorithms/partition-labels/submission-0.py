class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        n, res = len(s), []
        l = r = 0 
        _map = {s[i]: i for i in range(n)}
        
        for c, i in enumerate(s):
            _map[c] = i

        for i in range(n):
            r = max(r, _map[s[i]])
            if i == r:
                res.append(r - l + 1)
                l = i + 1

        return res
        