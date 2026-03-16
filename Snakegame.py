import tkinter as tk
import random

WIDTH = 600
HEIGHT = 400
SEG_SIZE = 20
SPEED = 100

class SnakeGame(tk.Canvas):

    def __init__(self, root):
        super().__init__(root, width=WIDTH, height=HEIGHT, bg="black")
        self.pack()

        self.snake = [(100,100),(80,100),(60,100)]
        self.direction = "Right"
        self.score = 0
        self.food = self.new_food()

        self.bind_all("<Key>", self.change_direction)

        self.draw()
        self.after(SPEED, self.update_game)

    def new_food(self):
        while True:
            x = random.randint(0,(WIDTH//SEG_SIZE)-1) * SEG_SIZE
            y = random.randint(0,(HEIGHT//SEG_SIZE)-1) * SEG_SIZE
            if (x,y) not in self.snake:
                return (x,y)

    def change_direction(self,event):
        new = event.keysym

        opposites = {
            "Up":"Down",
            "Down":"Up",
            "Left":"Right",
            "Right":"Left"
        }

        if new in opposites and opposites[new] != self.direction:
            self.direction = new

    def move_snake(self):
        x,y = self.snake[0]

        if self.direction == "Left":
            x -= SEG_SIZE
        elif self.direction == "Right":
            x += SEG_SIZE
        elif self.direction == "Up":
            y -= SEG_SIZE
        elif self.direction == "Down":
            y += SEG_SIZE

        head = (x,y)

        if (
            x < 0 or x >= WIDTH or
            y < 0 or y >= HEIGHT or
            head in self.snake
        ):
            self.game_over()
            return

        self.snake.insert(0,head)

        if head == self.food:
            self.score += 1
            self.food = self.new_food()
        else:
            self.snake.pop()

    def draw(self):
        self.delete("all")

        self.create_text(
            60,10,
            text=f"Score: {self.score}",
            fill="white",
            font=("Arial",14)
        )

        for x,y in self.snake:
            self.create_rectangle(
                x,y,x+SEG_SIZE,y+SEG_SIZE,
                fill="green"
            )

        fx,fy = self.food
        self.create_oval(
            fx,fy,fx+SEG_SIZE,fy+SEG_SIZE,
            fill="red"
        )

    def update_game(self):
        self.move_snake()
        self.draw()
        self.after(SPEED,self.update_game)

    def game_over(self):
        self.delete("all")

        self.create_text(
            WIDTH/2,HEIGHT/2,
            text="GAME OVER",
            fill="white",
            font=("Arial",24)
        )

        self.create_text(
            WIDTH/2,HEIGHT/2+30,
            text=f"Score: {self.score}",
            fill="white",
            font=("Arial",16)
        )

def main():
    root = tk.Tk()
    root.title("Snake Game")

    SnakeGame(root)

    root.mainloop()

if __name__ == "__main__":
    main()