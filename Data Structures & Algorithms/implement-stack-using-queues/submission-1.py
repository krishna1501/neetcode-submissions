from collections import deque
class MyStack:
    def __init__(self):
        self.q = deque()

    def push(self, x: int) -> None:
        self.q.append(x)

        # Move previous elements behind the new element
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())

    def pop(self) -> int:
        return self.q.popleft()

    def top(self) -> int:
        return self.q[0]

    def empty(self) -> bool:
        return len(self.q) == 0
    # def __init__(self):
    #     self.q1,self.q2 = deque(),deque() 

    # def push(self, x: int) -> None:
    #     self.q1.append(x)

    # def pop(self) -> int:
    #     while self.q1:
    #         self.q2.append(self.q1.popleft())
    #     return self.q2.pop()

    # def top(self) -> int:
    #     if len(self.q1) == 0:
    #         return self.q2[-1]
    #     else:
    #         return self.q1[-1]

    # def empty(self) -> bool:
    #     if(len(self.q1) == 0 and len(self.q2) == 0):
    #         return True
    #     else: 
    #         return False


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()