class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        greatestRight = -1
        for i in range(n-1,-1,-1):
            temp = arr[i]
            arr[i] = greatestRight
            greatestRight = max(greatestRight, temp)
        return arr