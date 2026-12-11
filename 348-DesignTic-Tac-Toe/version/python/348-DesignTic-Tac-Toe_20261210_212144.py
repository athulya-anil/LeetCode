# Last updated: 10/12/2026, 21:21:44
1class TicTacToe:
2
3    def __init__(self, n: int):
4        self.row=[0]*n
5        self.col=[0]*n
6        self.diag=0
7        self.anti_diag=0
8        self.n=n
9
10    def move(self, row: int, col: int, player: int) -> int:
11        if player == 1:
12            self.row[row]+=1
13            self.col[col]+=1
14            if row == col:
15                self.diag+=1
16            if row + col==self.n-1:
17                self.anti_diag+=1   
18        else:
19            self.row[row]-=1
20            self.col[col]-=1    
21            if row == col:
22                self.diag-=1
23            if row + col==self.n-1:
24                self.anti_diag-=1
25
26        #check winner
27        if self.diag == self.n or self.anti_diag == self.n or self.row[row] == self.n or self.col[col] == self.n:
28            return 1
29        elif self.diag == -self.n or self.anti_diag == -self.n or self.row[row] == -self.n or self.col[col] == -self.n:    
30            return 2
31
32        return 0
33
34
35# Your TicTacToe object will be instantiated and called as such:
36# obj = TicTacToe(n)
37# param_1 = obj.move(row,col,player)