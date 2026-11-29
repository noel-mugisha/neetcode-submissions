class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool: 
        a, b, c = target
        found = [False, False, False]

        for x, y, z in triplets:
            temp = x > a or y > b or z > c
            if temp:
                continue

            if x == a:
                found[0] = True 
            if y == b:
                found[1] = True
            if z == c:
                found[2] = True

        return all(found)