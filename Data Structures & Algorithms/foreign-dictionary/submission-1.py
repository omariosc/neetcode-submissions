from collections import deque
class Solution:
    def foreignDictionary(self,words):
        adj={c:set() for word in words for c in word}
        indegree={c:0 for c in adj}
        for a,b in zip(words,words[1:]):
            for x,y in zip(a,b):
                if x!=y:
                    if y not in adj[x]:
                        adj[x].add(y)
                        indegree[y]+=1
                    break
            else:
                if len(a)>len(b):
                    return ''
        queue=deque(c for c in indegree if indegree[c]==0)
        res=[]
        while queue:
            c=queue.popleft()
            res.append(c)
            for neighbor in adj[c]:
                indegree[neighbor]-=1
                if indegree[neighbor]==0:
                    queue.append(neighbor)
        return ''.join(res) if len(res)==len(adj) else ''