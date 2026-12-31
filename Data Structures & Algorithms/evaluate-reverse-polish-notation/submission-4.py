class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numStore = []

        for t in tokens:
            try:
                numStore.append(int(t))
            except:
                second = numStore.pop()
                first = numStore.pop()
                match t:
                    case '+':
                        numStore.append(first + second)
                    case '-':
                        numStore.append(first - second)
                    case '*':
                        numStore.append(first * second)
                    case '/':
                        numStore.append(int(first / second))
        return numStore[0]
        



            