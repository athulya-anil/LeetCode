# Last updated: 10/12/2026, 14:40:10
1class Solution:
2    def fizzBuzz(self, n: int) -> list[str]:
3        list1=[]
4        for i in range(1,n+1):
5            if i%15 == 0:
6                list1.append("FizzBuzz")
7            elif i % 3 == 0:
8                list1.append("Fizz")
9            elif i % 5 ==0:
10                list1.append("Buzz")
11            else:
12                list1.append(str(i))            
13        
14        return list1