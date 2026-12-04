class Solution:
    def buildMatrix(self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]) -> List[List[int]]:
        rowAdj = defaultdict(set)
        for r1, r2 in rowConditions:
            rowAdj[r1].add(r2)
        
        colAdj = defaultdict(set)
        for c1, c2 in colConditions:
            colAdj[c1].add(c2)

        def dfs(adj, cur, arr, visiting, seen):
            if cur in visiting:
                return False
            
            if cur in seen:
                return True

            visiting.add(cur)
            
            for nxt in adj[cur]:
                if not dfs(adj, nxt, arr, visiting, seen):
                    return False

            visiting.remove(cur)
            arr.append(cur)
            seen.add(cur)

            return True
    
        rowRes = []
        rowVisiting = set()
        rowSeen = set()
        for i in range(1, k+1):
            if not dfs(rowAdj, i, rowRes, rowVisiting, rowSeen):
                return []

        colRes = []
        colVisiting = set()
        colSeen = set()
        for i in range(1, k+1):
            if not dfs(colAdj, i, colRes, colVisiting, colSeen):
                return []
        
        res = [[0] * k for _ in range(k)]
        rowRes.reverse()
        colRes.reverse()

        for i in range(1, k+1):
            rInd = rowRes.index(i)
            cInd = colRes.index(i)
            res[rInd][cInd] = i
        return res