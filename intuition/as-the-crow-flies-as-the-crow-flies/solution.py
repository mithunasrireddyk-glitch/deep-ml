import math
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    if len(a)==2:
        return math.sqrt((b[0]-a[0])**2+(b[1]-a[1])**2)
    elif len(a)==3:
        return math.sqrt((b[0]-a[0])**2+(b[1]-a[1])**2+(b[2]-a[2])**2)