import tkinter as tk
from tkinter import messagebox
import random

class Board:

    def __init__(self):
        self.board = [[0]*9 for i in range(1,10)]
        self.backtrack()
        self.fill_board()
    def find_board(self):
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    return(i,j)
        return None

    def validno(self,num,pos):
        row,col = pos
        for i in range(len(self.board)):
            for j in range(len(self.board[0])):
                if self.board[row][j] == num and j != col:
                    return False
                if self.board[i][col] == num and i != row:
                    return False

        x = row//3
        y = col//3
        for i in range(x*3,x*3+3):
            for j in range(y*3,y*3+3):
                if self.board[i][j] == num and (i,j) != pos:
                    return False
        return True
    def backtrack(self):
        empty = self.find_board()
        if not empty:
            return True
        row,col = empty
        nums = list(range(1,10))
        random.shuffle(nums)
        for num in nums:
            if self.validno(num, (row,col)):
                self.board[row][col] = num
                if self.backtrack():
                    return True
            self.board[row][col] = 0
        return False


    def fill_board(self):
        amount = random.randint(42,64)#poveke difficulties samo da gi diferenciram oav ne e dodaeno uste
        row = len(self.board)
        col = len(self.board[0])
        positions = []
        for r in range(row):
            for c in range(col):
                positions.append((r, c))
        rand_pos = random.sample(positions, amount)

        for r,c in rand_pos:
            self.board[r][c] = 0


class GUI:
    def __init__(self,board):
        self.board = board
        self.entries = [[None for _ in range(9)] for _ in range(9)]
        self.root = tk.Tk()
        self.root.title("Sudoku")
        self.count = tk.IntVar(value=0)
        self.counter = tk.Label(self.root,anchor='center',bg='gray', width=2,height=2,padx=1,pady=1,font=('Arial',16),textvariable=self.count)
        self.see_board()
        self.create_button()
        self.counter.grid()
        self.root.mainloop()



    def fill_box(self,r, c):
        vals = self.entries[r][c].get()
        if vals == "":
            self.board.board[r][c] = 0
            self.entries[r][c].config(bg='white')
            return
        if not vals.isdigit() or not (0 <= int(vals) <= 9):
            self.entries[r][c].config(bg='red')
            return
        num = int(vals)
        self.board.board[r][c] = num
        if not self.board.validno(num, (r, c)):
            self.entries[r][c].config(bg='red')
            return
        self.entries[r][c].config(bg='white')
        self.check_win()



    def check_win(self):
        for i in range(9):
            for j in range(9):
                if not self.board.validno(self.board.board[i][j], (i, j)) or self.board.board[i][j] ==0:
                    return
        messagebox.showinfo("WuUhu")



    def see_board(self):
        box_frames = [[None for _ in range(3)] for _ in range(3)]
        for br in range(3):
            for bc in range(3):
                frame = tk.Frame(self.root,highlightbackground="black",highlightthickness=2)
                frame.grid(row=br, column=bc, padx=3, pady=3)
                box_frames[br][bc] = frame

        for i in range(9):
            for j in range(9):
                r,c = i//3,j//3
                grid_r,grid_c = i %3, j %3
                e = tk.Entry(box_frames[r][c],width=2,font=('Arial', 24), justify='center')
                e.grid(row=grid_r,column=grid_c,padx=5,pady=5)

                e.bind("<KeyRelease>", lambda event, r=i, c=j: self.fill_box(r, c)) # ovozmozuva user-input da ima
                if self.board.board[i][j] != 0:
                    e.insert(0,str(self.board.board[i][j]))
                    e.config(state='disabled')
                self.entries[i][j] =e
    def create_button(self):
        button = tk.Button(
            self.root,text='New game',cursor='hand2',activebackground='teal',activeforeground='gray',
            anchor='center',fg='black',font=('Arial',16), padx=5,pady=5,width=10,justify='center',command=self.new_game
        )
        button.grid()
    def new_game(self):
        self.board = Board()
        for i in range(9):
            for j in range(9):
                self.entries[i][j].config(state='normal')
                self.entries[i][j].delete(0,tk.END)
                if self.board.board[i][j] != 0:
                    self.entries[i][j].insert(0,str(self.board.board[i][j]))
                    (self.entries[i][j].config(state='disabled'))
                self.entries[i][j].config(bg='white')

""" def counter(self):
    if self.board.validno() == False:"""

board = Board()
GUI(board)