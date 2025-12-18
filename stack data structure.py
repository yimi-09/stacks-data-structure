def initialise_stack(max_size = 10):
    stack = [2, 5, 7, 9]
    top = -1
    return stack, top, max_size

def empty(top):
    for i in range(0, 3):
        if top == -1:
            return True
        else:
            return False
        
def full(top, max_size):
    for i in range(0, 3):
        if top == max_size - 1:
            return True
        
        else:
            return False

def get_size(top):
    top = 0
    return top + 1

def push(stack, top, max_size, item):
    top = top + 1
    
    
