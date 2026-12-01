class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        L, R = 0, len(arr) - 1
        while L <= R:
            M = (L + R) // 2
            if x < arr[M]:
                R = M - 1
            elif x > arr[M]:
                L = M + 1
            else:
                L = R = M
        
        res = []
        while L >= 0 and R < len(arr) and len(res) < k:
            if abs(arr[L]-x) < abs(arr[R]-x):
                res.append(arr[L])
                L += 1
            elif abs(arr[L]-x) >= abs(arr[R]-x):
                res.append(arr[R])
                R -= 1
        return sorted(res)