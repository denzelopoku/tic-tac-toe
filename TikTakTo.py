import tkinter as tk
import os
import sys



PLAYER1_TURN = "Player 1 (X) make your move"
PLAYER2_TURN = "Player 2 (O) make your move"
WINNERCOLOR = "light green"

class TikTakToGame:


    def __init__ (self, root):
        self.root = root
        self.root.title("TIK TAK TO")
        self.root.geometry("500x400")
        self.currentPlayer = 1
        self.counter = 0
        self.gameField = [[0,0,0],[0,0,0],[0,0,0]]
        self.root.configure(bg="lightblue")
        #self.root.resizable(0,0)


        self.root.grid_rowconfigure(0, weight=1, minsize=100)
        self.root.grid_rowconfigure(1, weight=1, minsize=100)
        self.root.grid_rowconfigure(2, weight=1, minsize=100)
        self.root.grid_rowconfigure(3, weight=0, minsize=50)
        self.root.grid_columnconfigure(0, weight=1, minsize=300)
        

        #create self.canvas

        self.canvas = tk.Canvas(root, bg= "Black", height= 500, width= 500)
        self.canvas.grid(row= 0, column=0, rowspan=3, sticky="nsew")
        self.canvas.grid_rowconfigure(0, weight=1, minsize=100)
        self.canvas.grid_columnconfigure(0, weight=1, minsize=100)
        self.canvas.grid_rowconfigure(1, weight=1, minsize=100)
        self.canvas.grid_columnconfigure(1, weight=1, minsize=100)
        self.canvas.grid_rowconfigure(2, weight=1, minsize=100)
        self.canvas.grid_columnconfigure(2, weight=1, minsize=100)

        #create textbox

        self.textbox = tk.Text(root)
        self.textbox.grid(row=3, column=0, sticky="ew")
        self.textbox.config(height=3)
        self.textbox.insert("1.0", PLAYER1_TURN)
        self.textbox.config(state="disabled")

        


        #create buttons
        #Upper  
        self.buttonUL = tk.Button(self.canvas, font=("Arial", 30, "bold"))
        self.buttonUL.grid(row=0, column=0, sticky="nsew")
        self.buttonUL.config(command=lambda b = self.buttonUL : self.on_button_click(b,0,0))

        self.buttonUM = tk.Button(self.canvas, font=("Arial", 30, "bold"))
        self.buttonUM.grid(row=0, column=1, sticky="nsew")
        self.buttonUM.config(command=lambda b = self.buttonUM : self.on_button_click(b,0,1))

        self.buttonUR = tk.Button(self.canvas, font=("Arial", 30, "bold"))
        self.buttonUR.grid(row=0, column=2, sticky="nsew")
        self.buttonUR.config(command=lambda b = self.buttonUR : self.on_button_click(b,0,2))
        

        #Mid
        self.buttonML = tk.Button(self.canvas, font=("Arial", 30, "bold"))
        self.buttonML.grid(row=1, column=0, sticky="nsew")
        self.buttonML.config(command=lambda b = self.buttonML : self.on_button_click(b,1,0))
        

        self.buttonMM = tk.Button(self.canvas, font=("Arial", 30, "bold"))
        self.buttonMM.grid(row=1, column=1, sticky="nsew")
        self.buttonMM.config(command=lambda b = self.buttonMM : self.on_button_click(b,1,1))
        

        self.buttonMR = tk.Button(self.canvas, font=("Arial", 30, "bold"))
        self.buttonMR.grid(row=1, column=2, sticky="nsew")
        self.buttonMR.config(command=lambda b = self.buttonMR : self.on_button_click(b,1,2))
        

        #Lower
        self.buttonLL = tk.Button(self.canvas, font=("Arial", 30, "bold"))
        self.buttonLL.grid(row=2, column=0, sticky="nsew")
        self.buttonLL.config(command=lambda b = self.buttonLL : self.on_button_click(b,2,0))
        

        self.buttonLM = tk.Button(self.canvas, font=("Arial", 30, "bold"))
        self.buttonLM.grid(row=2, column=1, sticky="nsew")
        self.buttonLM.config(command=lambda b = self.buttonLM : self.on_button_click(b,2,1))
        

        self.buttonLR = tk.Button(self.canvas, font=("Arial", 30, "bold"))
        self.buttonLR.grid(row=2, column=2, sticky="nsew")
        self.buttonLR.config(command=lambda b = self.buttonLR : self.on_button_click(b,2,2))
        

    def drawMove(self, player, clickedButton, fieldRow, fieldCol):
        if player == 1:
            clickedButton['text'] = "X"
            self.gameField[fieldRow][fieldCol] = 1
        else:
            clickedButton.config(text="O")
            self.gameField[fieldRow][fieldCol] = 2
        clickedButton.config(state="disabled")    

    def updatePlayer(self, player, message):
        if self.currentPlayer== 1: self.currentPlayer = 2
        else: self.currentPlayer = 1
        self.counter += 1
        self.textbox.config(state="normal")
        self.textbox.delete("1.0", tk.END) 
        self.textbox.insert("1.0", message)
        self.textbox.config(state="disabled")

    def on_button_click(self,button, fieldRow, fieldCol):
        self.drawMove(self.currentPlayer, button, fieldRow, fieldCol)

        if self.check_winner(self.currentPlayer):
            self.announce_winner(self.currentPlayer)
            self.ending_options()
        elif (self.currentPlayer == 2):
            self.updatePlayer(self.currentPlayer,PLAYER1_TURN)
            if self.check_gameover(): 
                self.announce_draw()
                self.ending_options()
        elif (self.currentPlayer == 1):
            self.updatePlayer(self.currentPlayer,PLAYER2_TURN)
            if self.check_gameover(): 
                self.announce_draw()
                self.ending_options()


    def check_winner(self, player):
        f = self.gameField
        for i in range(3):
            if f[i][0] == player and f[i][1] == player and f[i][2] == player:
                if i == 0:
                    self.buttonUL.config(bg=WINNERCOLOR)
                    self.buttonUM.config(bg=WINNERCOLOR)
                    self.buttonUR.config(bg=WINNERCOLOR)
                elif i == 1:
                    self.buttonML.config(bg=WINNERCOLOR)
                    self.buttonMM.config(bg=WINNERCOLOR)
                    self.buttonMR.config(bg=WINNERCOLOR)
                elif i == 2:
                    self.buttonLL.config(bg=WINNERCOLOR)
                    self.buttonLM.config(bg=WINNERCOLOR)
                    self.buttonLR.config(bg=WINNERCOLOR)
                return True
            elif f[0][i] == player and f[1][i] == player and f[2][i] == player:
                if i == 0:
                    self.buttonUL.config(bg=WINNERCOLOR)
                    self.buttonML.config(bg=WINNERCOLOR)
                    self.buttonLL.config(bg=WINNERCOLOR)
                elif i == 1:
                    self.buttonUM.config(bg=WINNERCOLOR)
                    self.buttonMM.config(bg=WINNERCOLOR)
                    self.buttonLM.config(bg=WINNERCOLOR)
                elif i == 2:
                    self.buttonUR.config(bg=WINNERCOLOR)
                    self.buttonMR.config(bg=WINNERCOLOR)
                    self.buttonLR.config(bg=WINNERCOLOR)
                return True
            
        if f[0][0] == player and f[1][1] == player and f[2][2] == player:
            self.buttonUL.config(bg=WINNERCOLOR)
            self.buttonMM.config(bg=WINNERCOLOR)
            self.buttonLR.config(bg=WINNERCOLOR)
            return True
        elif f[0][2] == player and f[1][1] == player and f[2][0] == player:
            self.buttonUR.config(bg=WINNERCOLOR)
            self.buttonMM.config(bg=WINNERCOLOR)
            self.buttonLL.config(bg=WINNERCOLOR)
            return True
        else:
            return False

    def check_gameover(self):
        return self.counter == 9

    def announce_winner(self, player):
        self.textbox.config(state="normal")
        self.textbox.delete("1.0", tk.END) 
        self.textbox.insert("1.0", "Player " + str(player) + " has won! \n")
        self.textbox.insert("2.0", "Press Enter to restart game or Esc to quit game")
        self.textbox.config(state="disabled")
        self.disableAllButtons()

    def announce_draw(self):
        self.textbox.config(state="normal")
        self.textbox.delete("1.0", tk.END) 
        self.textbox.insert("1.0", "Draw...")
        self.textbox.insert("2.0", "Press Enter to restart game or Esc to quit game")
        self.textbox.config(state="disabled")    

    def ending_options(self):
        self.disableAllButtons()
        self.root.bind("<KeyPress>", self.on_key_press)

    def on_key_press(self, event):
        if event.keysym == "Return":
            self.restartGame()
        elif event.keysym == "Escape":
            self.root.destroy()
    
    def disableAllButtons(self):
        self.buttonUL.config(state="disabled")
        self.buttonUM.config(state="disabled")
        self.buttonUR.config(state="disabled")
        self.buttonML.config(state="disabled")
        self.buttonMM.config(state="disabled")
        self.buttonMR.config(state="disabled")
        self.buttonLL.config(state="disabled")
        self.buttonLM.config(state="disabled")
        self.buttonLR.config(state="disabled")

    def restartGame(self):
        try:
            python = sys.executable
            os.execl(python, python, *sys.argv)
        except Exception as e:
            print(e)
            


if __name__ == "__main__":
    root = tk.Tk()
    game = TikTakToGame(root)

    root.mainloop()