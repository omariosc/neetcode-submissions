class Solution:
    def validTree(self,n,edges):
        if len(edges)!=n-1:
            return False
        parent=list(range(n))
        size=[1]*n
        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
            return parent[x]
        for u,v in edges:
            ru,rv=find(u),find(v)
            if ru==rv:
                return False
            if size[ru]<size[rv]:
                ru,rv=rv,ru
            parent[rv]=ru
            size[ru]+=size[rv]
        return True