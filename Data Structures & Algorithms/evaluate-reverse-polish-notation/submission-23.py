class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numStore: list[int] = []
        operators = {'+', '-', '*', '/'}
        pop = numStore.pop
        append = numStore.append

        for t in tokens:
            if t not in operators:
                append(int(t))
            elif t == "+":
                append(pop() + pop())
            elif t == "*":
                append(pop() * pop())
            elif t == "-":
                append(-pop() + pop())
            elif t == "/":
                b = pop()
                a = pop()
                append(int(a / b))
                
        return pop()
        



            