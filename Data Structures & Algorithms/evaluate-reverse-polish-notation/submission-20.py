class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numStore = []
        operators = {"+": lambda a,b: a+b,
            "-":lambda a,b: a-b, 
            "*":lambda a,b: a*b, 
            "/":lambda a,b: int(a/b)}

        for t in tokens:
            if t not in operators:
                numStore.append(int(t))
            else:
                b = numStore.pop()
                a = numStore.pop()
                numStore.append(operators[t](a,b))
                
        return numStore.pop()
        



            