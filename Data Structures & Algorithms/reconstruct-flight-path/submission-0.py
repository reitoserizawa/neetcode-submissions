class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = defaultdict(list)
        for frm, to in tickets:
            adj[frm].append(to)
        
        for k in adj:
            adj[k].sort(reverse=True)
        
        res = []

        def dfs(cur):
            while adj[cur]:
                nxt = adj[cur].pop()
                dfs(nxt)
            res.append(cur)
        
        dfs("JFK")
        return res[::-1]