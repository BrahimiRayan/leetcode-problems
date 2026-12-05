class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        i = 0
        while (len(tokens) > 1) :
            temp1 = 0
            temp2 = 0
            st = ''
            v = 0
            match tokens[i] :   
                case "+" : 
                    tokens.pop(i)
                    temp1 = tokens.pop(i-1)
                    temp2 = tokens.pop(i-2)
                    st = '(' + temp2 + '+' + temp1 + ')'
                    print(st)
                    v = eval(st)
                    tokens.insert(i-2 , str(v))
                    i = i - 2
                    pass
                case "-" : 
                    tokens.pop(i)
                    temp1 = tokens.pop(i-1)
                    temp2 = tokens.pop(i-2)
                    st = '(' + temp2 + '-' + temp1 + ')'
                    v = eval(st)
                    print(st)
                    tokens.insert(i-2 , str(v))
                    i = i - 2
                    pass
                case "*" :
                    tokens.pop(i)
                    temp1 = tokens.pop(i-1)
                    temp2 = tokens.pop(i-2)
                    st = '(' + temp2 + '*' + temp1 + ')'
                    v = eval(st)
                    print(st)
                    tokens.insert(i-2 , str(v))
                    i = i - 2
                    pass
                case "/" :
                    tokens.pop(i)
                    temp1 = tokens.pop(i-1)
                    temp2 = tokens.pop(i-2)
                    st = '(' + temp2 + '/' + temp1 + ')'
                    v = eval(st)
                    v = int(v)
                    print(st ," = " , v)
                    tokens.insert(i-2 , str(v))
                    i = i - 2
                    pass
                case _ :
                    i+=1
        print("solution is " , int(tokens[0]))                    
        return int(tokens[0])

tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
s = Solution()
s.evalRPN(tokens)



## seconde solution 
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        
        for token in tokens:
            if token not in ["+", "-", "*", "/"]:
                # It's a number, push it to the stack
                stack.append(int(token))
            else:
                # It's an operator, pop the last two numbers
                # Note: The first pop is the RIGHT side of the equation
                right = stack.pop()
                left = stack.pop()
                
                if token == "+":
                    stack.append(left + right)
                elif token == "-":
                    stack.append(left - right)
                elif token == "*":
                    stack.append(left * right)
                elif token == "/":
                    # This handles the truncation toward zero rule perfectly in Python
                    stack.append(int(left / right))
                    
        return stack[0]