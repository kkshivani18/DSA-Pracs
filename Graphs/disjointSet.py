# Disjoint Set | Union by Rank | Union by Size | Path Compression

class DisjointSet:
    def __init__(self, n):
        # 1-indexed DSU 
        self.parent = [i for i in range(n + 1)]
        self.rank = [0] * (n + 1)
        self.size = [1] * (n + 1)

    # Find with path compression
    def findUPar(self, node):
        if node == self.parent[node]:
            return node
        self.parent[node] = self.findUPar(self.parent[node])
        return self.parent[node]

    # Union by Rank
    def unionByRank(self, u, v):
        pu = self.findUPar(u)
        pv = self.findUPar(v)

        if pu == pv:
            return

        if self.rank[pu] < self.rank[pv]:
            self.parent[pu] = pv
        elif self.rank[pv] < self.rank[pu]:
            self.parent[pv] = pu
        else:
            self.parent[pv] = pu
            self.rank[pu] += 1

    # Union by Size
    def unionBySize(self, u, v):
        pu = self.findUPar(u)
        pv = self.findUPar(v)

        if pu == pv:
            return

        if self.size[pu] < self.size[pv]:
            self.parent[pu] = pv
            self.size[pv] += self.size[pu]
        else:
            self.parent[pv] = pu
            self.size[pu] += self.size[pv]


if __name__ == "__main__":
    ds = DisjointSet(7)

    ds.unionByRank(1, 2)
    ds.unionByRank(2, 3)
    ds.unionByRank(4, 5)
    ds.unionByRank(6, 7)
    ds.unionByRank(5, 6)

    print(ds.findUPar(3) == ds.findUPar(7)) 

    ds.unionByRank(3, 7)

    print(ds.findUPar(3) == ds.findUPar(7))  
