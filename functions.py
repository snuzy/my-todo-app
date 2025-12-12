FILEPATH = "todos.txt"


def get_todos(filepath=FILEPATH):
    """_
    Read a text file and return the list of todo items.

    summary_

    Args:
        filepath (str, optional): _description_. Defaults to 'todos.txt'.

    Returns:
        _type_: _description_
    """
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local


def write_todos(todos_arg, filepath=FILEPATH):
    """
    Write the todos item List in a text file.

    _summary_

    Args:
        todos_arg (_type_): _description_
        filepath (str, optional): _description_. Defaults to 'todos.txt'.
    """
    with open(filepath, 'w') as file_local:
        file_local.writelines(todos_arg)


if __name__ == "__main__":
    print("Hello from functions")
    print(get_todos())
