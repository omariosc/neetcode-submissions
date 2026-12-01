class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        for o in operations:
            if o.isdigit():
                score.append(int(o))
            if o == "+":
                score.append(score[-1] + score[-2])
            if o == "D":
                score.append(score[-1] * 2)
            if o == "C":
                score.pop()
        return sum(score)
