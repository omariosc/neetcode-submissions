class Solution:
    def countComponents(self,n,edges):
        parent=list(range(n))
        size=[1]*n
        components=n
        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
            return parent[x]
        for u,v in edges:
            ru,rv=find(u),find(v)
            if ru==rv:
                continue
            if size[ru]<size[rv]:
                ru,rv=rv,ru
            parent[rv]=ru
            size[ru]+=size[rv]
            components-=1
        return components