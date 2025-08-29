# 🐍 Snake Game

A classic Snake Game implemented in **Python** using the **Turtle** graphics library.
Control the snake, eat food, grow longer, and try to beat the high score!

---

## 🎯 Features

* Smooth snake movement with **arrow keys**
* 🍎 Randomly spawning food
* Snake grows longer after eating
* ↔️ Wrap-around screen edges (snake appears on the opposite side when reaching a border)
* Collision detection with itself resets the game
* Scoreboard displays **current score** and **persistent high score**

---

## 💻 Installation

1. Make sure you have **Python 3.x** installed on your computer.
2. Clone this repository:

   ```bash
   git clone <repository_url>
   ```
3. Navigate to the project folder:

   ```bash
   cd <project_folder>
   ```
4. Run the game:

   ```bash
   python main.py
   ```

> No extra libraries are required — only the built-in `turtle` module.

---

## 🎮 How to Play

* Use **arrow keys** to control the snake:

  * ⬆️ Up → Move up
  * ⬇️ Down → Move down
  * ⬅️ Left → Move left
  * ➡️ Right → Move right

* Eat the **brown food circles** 🍎 to grow the snake and increase your score.

* Avoid colliding with yourself — the snake will reset on collision.

* Wrap-around edges let you move seamlessly from one side of the screen to the other.

---

## 🗂 File Structure

```
SnakeGame/
│
├─ main.py           # Main game loop
├─ snake.py          # Snake class (movement and growth)
├─ food.py           # Food class (random spawning)
├─ scoreboard.py     # Scoreboard class (score tracking)
├─ data.txt          # Stores high score
├─ README.md         # Project documentation
└─ screenshots/      # Folder to keep game screenshots
    ├─ start.png     # Screenshot of the game at start
    ├─ eating.png    # Screenshot of snake eating food
    └─ gameover.png  # Screenshot after collision / reset
```

---

## 📈 High Score

* The highest score is saved in `data.txt`.
* If you beat the high score, it updates automatically.

---

## 🖼 Screenshots


**Game Start**
![Snake Game Start](screenshots/start.png)

**Snake Eating Food**
![Snake Eating Food](screenshots/eating.png)

**Game Over / Reset**
![Game Over](screenshots/gameover.png)

---

## ⚡ Tips

* Move carefully — your snake grows quickly!
* Use the wrap-around edges strategically to avoid collisions.
* Focus on collecting food efficiently to beat your high score!

---

## 📝 License

This project is open-source and available under the **MIT License**.
