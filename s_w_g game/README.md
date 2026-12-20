# 🐍💧🔫 Snake, Water, Gun

This is my **first Python project**. I made it in August when I was just starting to learn Python.

It is a simple game that you play in the terminal (the command line). You play against the computer.

## How the game works

You and the computer each choose one of three things: **Snake**, **Water** or **Gun**.

| You choose | Computer chooses | Who wins? | Why? |
|------------|------------------|-----------|------|
| Snake | Water | **Snake** | The snake drinks the water |
| Water | Gun | **Water** | The gun sinks in the water |
| Gun | Snake | **Gun** | The gun shoots the snake |

If you both choose the same thing, it is a **draw**.

## How to play

1. Run the program.
2. Type one letter and press Enter:
   - `s` for Snake
   - `w` for Water
   - `g` for Gun
3. See who wins!
4. Type `y` to play again, or `n` to stop.

If you type something else, the game tells you it is an invalid choice and asks again.

## How to run it

You need [Python 3](https://www.python.org/downloads/) on your computer.

Open a terminal in this folder and run:

```bash
python snake_water_gun.py
```

> Change `snake_water_gun.py` to the real name of your file.

## Example

```
Choose Snake(s), Water(w), Gun(g): s

You chose: Snake
Computer chose: Water
🎉 You Win!

Play Again? (y/n): n
Thanks for playing!
```

## What I learned from this project

- Taking input from the user with `input()`
- Making the computer choose randomly with the `random` module
- Using a `while True` loop to keep the game running
- Using `if`, `elif` and `else` to decide who wins
- Using dictionaries to connect letters (`s`, `w`, `g`) to numbers and names
- Checking wrong input and using `continue` to ask again
- Printing nice messages with f-strings

## Ideas to make it better (for the future)

- [ ] Keep a score for me and the computer
- [ ] Play "best of 5" rounds
- [ ] Add a simple menu
- [ ] Make a version with buttons (a small graphical window)

## About me

Made by **[Your Name]**, as part of my coding journey. This is where I started, and I am still learning every day. 🚀
