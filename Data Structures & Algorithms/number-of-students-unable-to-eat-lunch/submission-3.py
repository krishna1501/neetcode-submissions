from collections import deque
class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        q = deque(students)
        refused = 0
        while q and refused < len(q):
            print(f'{sandwiches} and {q}')
            if sandwiches[0] == q[0]:
                sandwiches.pop(0)
                q.popleft()
                refused = 0
            else:
                q.append(q.popleft())
                refused += 1
        return len(q)