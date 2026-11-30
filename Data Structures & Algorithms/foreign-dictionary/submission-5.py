class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = defaultdict(set)
        # {
        #  'a': []
        #  'b': []
        # }

        for w in words:
            for l in w:
                adj[l] = set()
        
        w1 = words[0]
        for w2 in words[1:]:
            minLen = min(len(w1), len(w2))

            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""
            
            for i in range(minLen):
                if w1[i] != w2[i]:
                    adj[w1[i]].add(w2[i])
                    break

            w1 = w2
        
        res = []
        seen = set()
        visiting = set()

        def dfs(cur):
            if cur in visiting:
                return False
            
            if cur in seen:
                return True
            
            visiting.add(cur)

            for c in adj[cur]:
                if not dfs(c):
                    return False
            
            visiting.remove(cur)
            seen.add(cur)
            res.append(cur)

            return True
        
        for c in adj:
            if not dfs(c):
                return ""
        
        return "".join(res[::-1])