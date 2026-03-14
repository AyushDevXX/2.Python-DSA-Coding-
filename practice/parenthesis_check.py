
def valid_parenthesis(st: str):

    stack: list = []

    for i in range(len(st)):
        ch = st[i]

        if ch == "(" or ch == "{" or ch == "[":
            stack.append(ch)
        else:
            if len(stack) == 0:
                return False

            if ( stack[-1]== "(" and ch == ")") or (stack[-1] == "[" and ch=="]") or (stack[-1] == "{" and ch == "}"):
                    stack.pop()
            else:
                return False
                
    if len(stack) == 0:
        return True
    else:
        return False


st = "{[()]}"
print(valid_parenthesis(st))