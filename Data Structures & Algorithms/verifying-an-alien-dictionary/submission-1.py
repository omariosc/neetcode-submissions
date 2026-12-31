class Solution:
    def isAlienSorted(self,words,order):
        rank={char:i for i,char in enumerate(order)}
        def correctly_ordered(a,b):
            for x,y in zip(a,b):
                if x!=y:
                    return rank[x]<rank[y]
            return len(a)<=len(b)
        for i in range(len(words)-1):
            if not correctly_ordered(words[i],words[i+1]):
                return False
        return True