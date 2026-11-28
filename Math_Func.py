"""
All the parameters should be in COORDINATE FORM 
before using any functions
"""

import math

def main():
    pass

def gene_coor(index):
    coordinate = []
    for _ in index:
        coordinate.append(_ - 1)
    return coordinate

def gene_index(coordinate):
    index = []
    for _ in coordinate:
        index.append(_ + 1)
    return index

#Always follow [x, y]
#Clockwise turn
def spin(coordinate):
    new_ang = math.atan2(coordinate[1], coordinate[0])
    radius = math.sqrt(coordinate[1] ** 2 + coordinate[0] ** 2)
    new_y = round(math.sin(new_ang - math.pi / 2) * radius)
    new_x = round(math.cos(new_ang - math.pi / 2) * radius)
    return [new_x, new_y]

def is_valid(i, j, k):
    return i > 0 or i < 0 or j > 0 or j < 0 or k > 0 or k < 0

#Get the index of layer
def l_index(n):
    temp = [0, 1, 2]
    for _ in n:
        temp.remove(_)
    return temp[0]

def gc_factor(a, b):
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a

def sc_multiple(nums):
    length = len(nums)
    if length == 1:
        return nums[0]
    elif length == 2:
        return nums[0] * nums[1] / gc_factor(nums[0], nums[1])
    else:
        a = sc_multiple(nums[:math.ceil((length-1)/2)])
        b = sc_multiple(nums[math.ceil((length-1)/2):])
        return a * b / gc_factor(a, b)

main()