class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numStore = []

        for t in tokens:
                match t:
                    case '+':
                        numStore.append(numStore.pop(-2) + numStore.pop())
                    case '-':
                        numStore.append(numStore.pop(-2) - numStore.pop())
                    case '*':
                        numStore.append(numStore.pop(-2) * numStore.pop())
                    case '/':
                        numStore.append(int(numStore.pop(-2) / numStore.pop()))
                    case _ :
                        numStore.append(int(t))


        return numStore.pop()
        



            