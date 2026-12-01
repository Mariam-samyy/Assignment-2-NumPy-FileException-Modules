def read_lines(path):
    with open(path, "r") as file:
        text = file.read()

    lines = text.splitlines()

    return lines

def write_lines(path, lines):
    with open(path, "w") as file:
        for i in lines:
            file.write(i + "\n")



def count_words(path):
    with open(path, "r") as file:
        text = file.read()
    words = text.split()
    return len(words)


    
    
