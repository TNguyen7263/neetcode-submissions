class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numStore = []
        operators = {"+": lambda a,b: a+b,
            "-":lambda a,b: a-b, 
            "*":lambda a,b: a*b, 
            "/":lambda a,b: int(a/b)}
        pop = numStore.pop
        append = numStore.append

        for t in tokens:
            if t not in operators:
                append(int(t))
            else:
                b = pop()
                a = pop()
                append(operators[t](a,b))
                
        return pop()
        



            