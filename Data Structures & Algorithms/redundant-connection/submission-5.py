class Solution:
    def findRedundantConnection(self,edges):
        n=len(edges)
        parent=list(range(n+1))
        size=[1]*(n+1)
        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
            return parent[x]
        for u,v in edges:
            ru,rv=find(u),find(v)
            if ru==rv:
                return [u,v]
            if size[ru]<size[rv]:
                ru,rv=rv,ru
            parent[rv]=ru
            size[ru]+=size[rv]