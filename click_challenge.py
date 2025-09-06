import tkinter as tk
import threading
import time

class ClickChallenge:
    def __init__(self, master):
        self.master = master
        master.title("100 Clicks Challenge!")
        self.score = 0
        self.time_left = 10
        self.game_active = False

        self.label = tk.Label(master, text="Score: 0", font=("Arial", 24))
        self.label.pack(pady=20)

        self.timer_label = tk.Label(master, text="Time left: 10", font=("Arial", 18))
        self.timer_label.pack(pady=10)

        self.button = tk.Button(master, text="Click me!", font=("Arial", 18), command=self.increase_score, state="disabled")
        self.button.pack(pady=10)

        self.start_button = tk.Button(master, text="Start Game", font=("Arial", 14), command=self.start_game)
        self.start_button.pack(pady=5)

        self.result_label = tk.Label(master, text="", font=("Arial", 18))
        self.result_label.pack(pady=10)

    def increase_score(self):
        if self.game_active:
            self.score += 1
            self.label.config(text=f"Score: {self.score}")

    def start_game(self):
        self.score = 0
        self.time_left = 10
        self.game_active = True
        self.label.config(text="Score: 0")
        self.timer_label.config(text="Time left: 10")
        self.result_label.config(text="")
        self.button.config(state="normal")
        self.start_button.config(state="disabled")
        threading.Thread(target=self.countdown).start()

    def countdown(self):
        while self.time_left > 0 and self.game_active:
            time.sleep(1)
            self.time_left -= 1
            self.timer_label.config(text=f"Time left: {self.time_left}")
        self.end_game()

    def end_game(self):
        self.game_active = False
        self.button.config(state="disabled")
        self.start_button.config(state="normal")
        if self.score > 100:
            self.result_label.config(text="You win! 🎉")
        else:
            self.result_label.config(text=f"You lose! You got {self.score} clicks.")

if __name__ == "__main__":
    root = tk.Tk()
    game = ClickChallenge(root)
    root.mainloop()