class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numStore = []
        operators = {"+", "-", "*", "/"}
        for t in tokens:
            if t not in operators:
                numStore.append(int(t))
            else:
                match t:
                    case '+':
                        numStore.append(numStore.pop(-2) + numStore.pop())
                    case '-':
                        numStore.append(numStore.pop(-2) - numStore.pop())
                    case '*':
                        numStore.append(numStore.pop(-2) * numStore.pop())
                    case '/':
                        numStore.append(int(numStore.pop(-2) / numStore.pop()))


        return numStore.pop()
        



            