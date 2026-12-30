class Solution:
    def romanToInt(self,s):
        values={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
        total=previous=0
        for char in reversed(s):
            current=values[char]
            if current<previous:
                total-=current
            else:
                total+=current
            previous=current
        return total