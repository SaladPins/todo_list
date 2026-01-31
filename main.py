### Todo app


def load_list(list):
    try:
        with open('todo_list.txt', 'r') as file:
            for line in file:
                list.append(line.strip())
        return list
    except FileNotFoundError:
        with open('todo_list.txt', 'w') as file:
            pass

def save_list(list):
    with open('todo_list.txt', 'w') as file:
        for entry in list:
            file.write(entry+'\n')
    return list


todo_list = []
load_list(todo_list)

while True:
    print("""
        What would you like to do?\nv. View List\na. Add to List\nr. Remove Item\ne. Save and Exit""")
    choice = input("> ")

    if choice.lower() == 'v':
        counter = 1
        for entry in todo_list:
            print(f'{counter}. {entry}')
            counter += 1

    elif choice.lower() == 'a':
        print("""
        What would you like to add?""")
        addition = input("> ")
        todo_list.append(addition)

    elif choice.lower() == 'r':
        print("""
        What would you like to remove? (Please use number)""")
        rem = input("> ")
        todo_list.pop(int(rem))


    elif choice.lower() == 'e':
        save_list(todo_list)
        break