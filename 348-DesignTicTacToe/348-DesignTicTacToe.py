# Last updated: 17/12/2026, 11:32:35
class TicTacToe:

    def __init__(self, n: int):
        self.row=[0]*n
        self.col=[0]*n
        self.diag=0
        self.anti_diag=0
        self.n=n

    def move(self, row: int, col: int, player: int) -> int:
        if player == 1:
            self.row[row]+=1
            self.col[col]+=1
            if row == col:
                self.diag+=1
            if row + col==self.n-1:
                self.anti_diag+=1   
        else:
            self.row[row]-=1
            self.col[col]-=1    
            if row == col:
                self.diag-=1
            if row + col==self.n-1:
                self.anti_diag-=1

        #check winner
        if self.diag == self.n or self.anti_diag == self.n or self.row[row] == self.n or self.col[col] == self.n:
            return 1
        elif self.diag == -self.n or self.anti_diag == -self.n or self.row[row] == -self.n or self.col[col] == -self.n:    
            return 2

        return 0


# Your TicTacToe object will be instantiated and called as such:
# obj = TicTacToe(n)
# param_1 = obj.move(row,col,player)