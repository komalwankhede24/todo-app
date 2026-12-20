# To-Do App (Command Line)

A Python program that keeps your daily tasks and their status, so you don't have to remember them. Tasks are saved in a JSON file, so they are still there the next time you run it.

## Features

- **Add** a task (new tasks start as "not done")
- **Show** all tasks with a number and status
- **Mark** a task as done, by typing its title
- **Delete** a task, by typing its title
- **Quit** the program

## How to run

Needs Python 3. No extra packages.

```
python todo.py
```

## What I learned

- Saving and loading data with `json`
- Splitting a program into functions, and using `return` to stop early
- Handling errors: a missing or damaged file, and wrong menu input