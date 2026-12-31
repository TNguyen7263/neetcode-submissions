class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numStore = []

        for t in tokens:
            if t not in "+-*/":
                numStore.append(int(t))
            else:
                if t == '+':
                    numStore.append(numStore.pop(-2) + numStore.pop())
                elif t == '-':
                    numStore.append(numStore.pop(-2) - numStore.pop())
                elif t == '*':
                    numStore.append(numStore.pop(-2) * numStore.pop())
                elif t == '/':
                    numStore.append(int(numStore.pop(-2) / numStore.pop()))

        return numStore.pop()
        



            