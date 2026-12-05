class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = []
        operations = {'+','-','*','/'}
        for op in tokens:
            if op in operations:
                if op == '+':
                    temp = res[-2] + res[-1]
                    del res[-1]
                    del res[-1]
                    res.append(temp)
                elif op == '-':
                    temp = res[-2] - res[-1]
                    del res[-1]
                    del res[-1]
                    res.append(temp)
                elif op == '*':
                    temp = res[-2] * res[-1]
                    del res[-1]
                    del res[-1]
                    res.append(temp)
                elif op == '/':
                    temp = int(res[-2] / res[-1])
                    del res[-1]
                    del res[-1]
                    res.append(temp)
            else:
                res.append(int(op))

        return int(res[0])