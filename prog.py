import tkinter as tk
import random
class DaMathFinal:
    def __init__(self, root):
        self.root = root
        self.root.title("DaMath Pro: AI & Calculation Log")
        self.root.geometry("850x700")
        self.operators = ["+", "-", "×", "÷"]
        self.difficulty = tk.IntVar(value=2) 
        self.reset_game()
    def reset_game(self):
        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.scores = {"P1": 0, "P2": 0}
        self.turn = "P2" 
        self.selected_sq = None
        self.math_history = []
        
        p1_vals = [10, 3, 6, 1, 4, 11, 0, 9, 7, 2, 5, 8]
        p2_vals = [8, 5, 2, 7, 9, 0, 11, 4, 1, 6, 3, 10]
        
        for r, vals, owner in [(0, p1_vals[:4], "P1"), (1, p1_vals[4:8], "P1"), (2, p1_vals[8:], "P1"),
                               (5, p2_vals[:4], "P2"), (6, p2_vals[4:8], "P2"), (7, p2_vals[8:], "P2")]:
            v_idx = 0
            for c in range(8):
                if (r + c) % 2 != 0:
                    self.board[r][c] = {'val': vals[v_idx], 'owner': owner, 'is_dama': False}
                    v_idx += 1
        
        if hasattr(self, 'container'): self.update_display()
        else: self.create_widgets()
    def create_widgets(self):
        self.container = tk.Frame(self.root)
        self.container.pack(pady=10)
        # LEFT SIDE: Difficulty and Board
        left_panel = tk.Frame(self.container)
        left_panel.grid(row=0, column=0, padx=20)
        diff_frame = tk.Frame(left_panel, pady=10)
        diff_frame.pack()
        tk.Label(diff_frame, text="AI Level:", font=("Arial", 10, "bold")).grid(row=0, column=0)
        for i, text in enumerate(["Easy", "Medium", "Hard"], 1):
            tk.Radiobutton(diff_frame, text=text, variable=self.difficulty, value=i).grid(row=0, column=i)
        self.board_frame = tk.Frame(left_panel, bg="#333", pX=2, pY=2)
        self.board_frame.pack()
        self.buttons = [[None for _ in range(8)] for _ in range(8)]
        for r in range(8):
            for c in range(8):
                bg = "#769656" if (r + c) % 2 != 0 else "#eeeed2"
                btn = tk.Button(self.board_frame, width=6, height=3, bg=bg, relief="flat",
                               command=lambda row=r, col=c: self.handle_click(row, col))
                btn.grid(row=r, column=c, padx=1, pady=1)
                self.buttons[r][c] = btn
        # RIGHT SIDE: Math Log
        right_panel = tk.Frame(self.container)
        right_panel.grid(row=0, column=1, sticky="n")
        
        tk.Label(right_panel, text="CALCULATION LOG", font=("Arial", 11, "bold")).pack()
        self.log_list = tk.Listbox(right_panel, width=25, height=20, font=("Courier", 10))
        self.log_list.pack()
        
        # Bottom Score & Controls
        self.score_lbl = tk.Label(self.root, text="", font=("Arial", 18, "bold"), pady=10)
        self.score_lbl.pack()
        tk.Button(self.root, text="Restart Game", command=self.reset_game, bg="#f0ad4e", width=15).pack()
        self.update_display()
    def update_display(self):
        for r in range(8):
            for c in range(8):
                p = self.board[r][c]
                def_bg = "#769656" if (r + c) % 2 != 0 else "#eeeed2"
                self.buttons[r][c].config(bg=def_bg, text="")
                if p:
                    label = f"{p['val']}\n{('DAMA' if p['is_dama'] else p['owner'])}"
                    self.buttons[r][c].config(text=label, fg="white" if p['owner']=="P1" else "black", font=("Arial", 9, "bold"))
                elif (r + c) % 2 != 0:
                    self.buttons[r][c].config(text=self.operators[(r+c)%4], fg="#444")
        
        self.score_lbl.config(text=f"AI: {self.scores['P1']} | YOU: {self.scores['P2']}")
        self.log_list.delete(0, tk.END)
        for entry in self.math_history:
            self.log_list.insert(tk.END, entry)
        self.log_list.yview(tk.END)
    def handle_click(self, r, c):
        if self.turn == "P1": return 
        if self.selected_sq is None:
            if self.board[r][c] and self.board[r][c]['owner'] == "P2":
                self.selected_sq = (r, c)
                self.buttons[r][c].config(bg="#f0ad4e")
        else:
            sr, sc = self.selected_sq
            if self.execute_move(sr, sc, r, c):
                self.selected_sq = None
                self.update_display()
                self.root.after(800, self.ai_logic)
            else:
                self.selected_sq = None
                self.update_display()
    def execute_move(self, sr, sc, er, ec):
        p = self.board[sr][sc]
        dr, dc = er - sr, abs(ec - sc)
        if dc != abs(dr): return False
        
        if abs(dr) == 2:
            mr, mc = (sr + er) // 2, (sc + ec) // 2
            target = self.board[mr][mc]
            if target and target['owner'] != p['owner']:
                op = self.operators[(er+ec)%4]
                res = self.calc(p['val'], target['val'], op)
                
                # Math Log entry
                dama_mult = " (x2)" if p['is_dama'] else ""
                log_entry = f"{p['owner']}: {p['val']} {op} {target['val']} = {res}{dama_mult}"
                
                if p['is_dama']: res *= 2
                self.scores[p['owner']] += res
                self.math_history.append(log_entry)
                self.board[mr][mc] = None
            else: return False
        elif abs(dr) != 1: return False
        self.board[er][ec], self.board[sr][sc] = p, None
        if (p['owner'] == "P1" and er == 7) or (p['owner'] == "P2" and er == 0):
            p['is_dama'] = True
        self.turn = "P1" if p['owner'] == "P2" else "P2"
        return True
    def ai_logic(self):
        possible_moves, possible_captures = [], []
        for r in range(8):
            for c in range(8):
                p = self.board[r][c]
                if p and p['owner'] == "P1":
                    for dr, dc in [(1,1), (1,-1), (2,2), (2,-2), (-1,1), (-1,-1), (-2,2), (-2,-2)]:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < 8 and 0 <= nc < 8 and self.board[nr][nc] is None:
                            if abs(dr) == 1 and (p['is_dama'] or dr > 0):
                                possible_moves.append(((r,c), (nr,nc), 0))
                            elif abs(dr) == 2:
                                mr, mc = (r+nr)//2, (c+nc)//2
                                target = self.board[mr][mc]
                                if target and target['owner'] == "P2":
                                    possible_captures.append(((r,c), (nr,nc), self.calc(p['val'], target['val'], self.operators[(nr+nc)%4])))
        
        move = None
        if possible_captures:
            if self.difficulty.get() == 3: move = max(possible_captures, key=lambda x: x[2])
            elif self.difficulty.get() == 2: move = random.choice(possible_captures)
            else: move = random.choice(possible_captures) if random.random() > 0.4 else random.choice(possible_moves)
        
        if not move and possible_moves: move = random.choice(possible_moves)
        if move: self.execute_move(move[0][0], move[0][1], move[1][0], move[1][1])
        self.update_display()
    def calc(self, v1, v2, op):
        if op == "+": return v1 + v2
        if op == "-": return abs(v1 - v2)
        if op == "×": return v1 * v2
        return v1 // v2 if v2 != 0 else 0
if _name_ == "_main_":
    root = tk.Tk()
    app = DaMathFinal(root)
    root.mainloop()