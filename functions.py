FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH):
    """Read the todos.txt file and return a list of the todos"""
    with open(filepath, "r") as file_local:
        todos_local = file_local.readlines()
    return todos_local

def write_todos(todos_arg,filepath=FILEPATH):
    """Write todos item list to the todos.txt file"""
    with open(filepath, "w") as file_local:
        file_local.writelines(todos_arg)


# print("Hello World")
# print(__name__)
# if __name__ == "__main__":
#     print("Movie Name")