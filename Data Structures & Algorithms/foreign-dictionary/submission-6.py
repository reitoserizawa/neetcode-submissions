class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c: set() for w in words for c in w}
        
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
        
        visiting = set()
        seen = set()
        res = []

        def dfs(c):
            if c in visiting:
                return False
            
            if c in seen:
                return True
            
            visiting.add(c)

            for l in adj[c]:
                if not dfs(l):
                    return False
                
            visiting.remove(c)
            seen.add(c)
            res.append(c)

            return True
        
        for c in adj:
            if not dfs(c):
                return ""
        
        return "".join(res[::-1])