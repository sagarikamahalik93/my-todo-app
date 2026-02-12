def get_todos(filepath):
    with open(filepath, "r") as filepath:
        todolist = filepath.readlines()
    return todolist


def write_todos(new_todo, filepath):
    with open(filepath, "w") as filepath:
        filepath.writelines(new_todo)

