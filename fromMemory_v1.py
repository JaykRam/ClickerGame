import tkinter as tk 
# from Pillow import Image, ImageTK

# WINDOW 
window = tk.Tk()
window.title("My Clicker")
window.geometry("400x600")
window.config(padx=20, pady=20, bg="grey")

# SCORE
score = 0

def on_click(event=None):
    global score
    score += 1
    score_label.config(text=f"Points: {score: .3f}")

score_label = tk.Label(window, text="Points: 0", font=("Arial", 24, "bold"))
score_label.pack(pady=20)

# BUTTON
click_button = tk.Button(window,
                         text="CLICK MEH!",
                         font="Arial 14 bold",
                         command=on_click,
                         bg="grey",
                         activebackground="yellow")

def on_enter(e):
    click_button.config(bg="light green")
def on_leave(evemt):
    click_button.config(bg="grey")
click_button.bind("<Enter>", on_enter)
click_button.bind("<Leave>", on_leave)
click_button.pack(pady=10)

# UPGRADES
class Autoclickers:
    def __init__(self, name, power, cost):
        self.name = name
        self.power = power
        self.cost = cost
        self.level = 0
    
    def buy(self):
        global score

        if score >= self.cost:
            score -= self.cost
            self.level += 1
            self.cost = int(self.cost * 1.2)
            return True
        return False

def buy_upgrade(clicker_instance: Autoclickers, button_widget: tk.Button):
    if clicker_instance.buy():
        button_widget.config(text=f"Lvl. {clicker_instance.level} {clicker_instance.name}: {clicker_instance.cost}")
    else:
        print("Not Enough Points!")

LIST_OF_UPGRADES = [
    Autoclickers("Miguel", 1, 10),
    Autoclickers("CJ", 3, 100),
    Autoclickers("Brian", 5, 1000),
    Autoclickers("Martin", 10, 10000)
]
miguel = LIST_OF_UPGRADES[0]
cj = LIST_OF_UPGRADES[1]
brian = LIST_OF_UPGRADES[2]
martin = LIST_OF_UPGRADES[3]

upgrade_1 = tk.Button(window, 
                      text=f"Purchase {miguel.name}: {miguel.cost}", 
                      font="Arial 14 bold", 
                      command=lambda: buy_upgrade(miguel, upgrade_1), 
                      bg="grey")
upgrade_2 = tk.Button(window, 
                      text=f"Purchase {cj.name}: {cj.cost}", 
                      font="Arial 14 bold", 
                      command=lambda: buy_upgrade(cj, upgrade_2), 
                      bg="grey")
upgrade_3 = tk.Button(window, 
                      text=f"Purchase {brian.name}: {brian.cost}", 
                      font="Arial 14 bold", 
                      command=lambda: buy_upgrade(brian, upgrade_3), 
                      bg="grey")
upgrade_4 = tk.Button(window, 
                      text=f"Purchase {martin.name}: {martin.cost}", 
                      font="Arial 14 bold", 
                      command=lambda: buy_upgrade(martin, upgrade_4), 
                      bg="grey")

# GAME LOOP
TICK_RATE = 50
TICKS_PER_SECOND = 1000/TICK_RATE

def game_loop():
    global score

    passive_clicks()

    # REVEAL UPGRADE
    if score >= 10:
        upgrade_1.pack(pady=10)
    if score >= 100:
        upgrade_2.pack(pady=10)
        upgrade_3.pack(pady=10)
        upgrade_4.pack(pady=10)


    score_label.config(text=f"Points: {score: .3f}")
    window.after(TICK_RATE, game_loop)

def passive_clicks():
    global score, TICKS_PER_SECOND, miguel

    total_income = 0
    total_income += (miguel.power * miguel.level)/TICKS_PER_SECOND
    total_income += (cj.power * cj.level)/TICKS_PER_SECOND
    total_income += (brian.power * brian.level)/TICKS_PER_SECOND
    total_income += (martin.power * martin.level)/TICKS_PER_SECOND
    score += total_income

game_loop()
window.mainloop()
