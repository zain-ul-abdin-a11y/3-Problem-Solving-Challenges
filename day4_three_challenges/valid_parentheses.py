def is_valid(s):
    pairs={')':'(',']':'[','}':'{'}
    stack=[]
    for ch in s:
        if ch in pairs.values(): stack.append(ch)
        elif ch in pairs:
            if not stack or stack[-1]!=pairs[ch]: return False
            stack.pop()
    return not stack
print(is_valid("()[]{}"), is_valid("(]"))
