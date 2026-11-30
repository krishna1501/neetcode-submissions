from collections import deque
class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        if len(students) == 0 or len(sandwiches) == 0:
            return 0
        q = deque(students)
        refused = 0
        count = len(q)
        while q and refused < len(q):
            print(f'{sandwiches} and {q}')
            if sandwiches[0] == q[0]:
                print(f'{sandwiches[0]}  and{q[-1]}')
                sandwiches.pop(0)
                q.popleft()
                refused = 0
                print(f'{sandwiches} and {q}')
            else:
                print(f'left {q}')
                q.append(q.popleft())
                refused += 1
                print(f'left {q}')
        return len(q)