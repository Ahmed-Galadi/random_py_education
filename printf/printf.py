import os

def sPrint(format_str, *args):
    output = ""
    index = 0
    arg_index = 0
    while index < len(format_str):
        if format_str[index] == '%':
            if index + 1 < len(format_str) and format_str[index + 1] == 'p':
                output += str(args[arg_index])
                arg_index += 1
                index += 2
                continue
            else :
                output += '%'
                index += 1
                continue
        else :
            output += format_str[index]
            index += 1
    os.write(1, output.encode())
    return len(output)


length = sPrint("name: %p | age: %p", "ahmed", 28)
print(f"length {length}")
