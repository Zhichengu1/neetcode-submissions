class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for c in tokens:
            if c in ['+', '-', '*', '/']:
                num_1 = stack.pop()
                num_2 = stack.pop()
                if c == '+':
                    ans = num_1 + num_2
                elif c == '-':
                    ans = num_2 - num_1
                elif c == '*':
                    ans = num_2 * num_1
                else:
                    ans = num_2 / num_1 
                stack.append(int(ans))
            else:
                stack.append(int(c))
        return stack[-1]

        
        
        
        