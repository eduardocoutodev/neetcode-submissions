class UnionFind:
    def __init__(self, n):
        self.par = {}
        self.rank = {}

        for i in range(n):
            self.par[i] = i
            self.rank[i] = 0

    def find(self, n: int) -> int:
        p = self.par[n]
        while p != self.par[p]:
            # grandchildren looks up directly grandparen
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]

        return p

    def union(self, p: int, q: int) -> bool:
        pParent , qParent = self.find(p), self.find(q)

        if pParent == qParent:
            return False

        if self.rank[pParent] > self.rank[qParent]:
            self.par[qParent] = pParent
        elif self.rank[qParent] > self.rank[pParent]:
            self.par[pParent] = qParent
        else:
            self.rank[qParent] += 1
            self.par[pParent] = qParent

        return True

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        unionFind = UnionFind(n)

        nForests = 0
        for src, desc in edges:
            if unionFind.union(src, desc):
                nForests += 1

        return n - nForests