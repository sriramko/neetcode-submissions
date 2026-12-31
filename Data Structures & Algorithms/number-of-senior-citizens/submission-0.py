class Solution:
    def countSeniors(self, details: List[str]) -> int:
        res = 0
        for detail in details:
            res += int(detail[11:13]) > 60
        return res