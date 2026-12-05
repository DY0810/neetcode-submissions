class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = []
        operations = {'+','-','*','/'}
        for op in tokens:
            if op in operations:
                if op == '+':
                    add = res[-2] + res[-1]
                    res.pop()
                    res.pop()
                    res.append(add)
                elif op == '-':
                    add = res[-2] - res[-1]
                    res.pop()
                    res.pop()
                    res.append(add)
                elif op == '*':
                    add = res[-2] * res[-1]
                    res.pop()
                    res.pop()
                    res.append(add)
                elif op == '/':
                    add = int(res[-2] / res[-1])
                    res.pop()
                    res.pop()
                    res.append(add)
            else:
                res.append(int(op))

        return int(res[0])