# Whispering Woods: A Choose-Your-Own-Adventure Game

Welcome to **Whispering Woods**, a simple command-line choose-your-own-adventure game written in Python. Explore a mysterious forest, make decisions at every turn, and discover one of several different endings depending on the paths you choose.

## How to Play

Make sure you have Python 3 installed, then run:

```bash
python3 adventure.py
```

Read each scene carefully and type `1` or `2` to choose what to do next. If you enter something else, the game will simply ask you to try again.

## Demo Mode

Want to see the game in action without playing interactively? Run the built-in demo, which automatically plays through a fixed path and prints an ending:

```bash
python3 adventure.py --demo
```

This is handy for a quick preview or for automated testing.

## Built with GitHub Copilot

This project was built with the help of **GitHub Copilot**. Copilot generated the initial `adventure.py` game code and this README from a prompt in Copilot Chat. The generated code was then reviewed and tested in a GitHub Codespace, including running the demo mode (`--demo`) and playing through the game with interactive input to verify that choices, branching paths, and endings work as expected. One small formatting bug in the demo output was spotted and fixed during testing.
