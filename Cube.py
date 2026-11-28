import os
import Block
import Math_Func

def main():
    pass

class Cube:

    def __init__(self):
        self.cube = []
        for i in range(0, 3):
            for j in range(0, 3):
                for k in range(0, 3):
                    #Manually converting indexes into coordinate form
                    if Math_Func.is_valid(i - 1, j - 1, k - 1):
                        self.cube.append(Block.Block([i, j, k]))

    #Find the block at a particular location
    def find_block(self, loca):
        for block in self.cube:
            if block.loca == loca: return block

    def move(self, n, layer, atr):
        for block in self.cube:
            #If the layer fits
            if block.loca[Math_Func.l_index(n)] == layer:
                for _ in range(0, atr):
                    block.move(n)
                    block.change_dire(n)

    def count_alg(self):
        un_block = self.cube[:]
        paces = []
        i = 0
        for block in un_block:
            pace = 0
            dire = block.dire[0]
            temp = block
            if block.loca != block.posi:
                while True:
                    pace += 1
                    un_block.remove(block)
                    block = self.find_block(block.posi)
                    dire = block.dire[dire]
                    if block == temp:
                        break
            else:
                pace += 1
            if dire != block.dire[0]:
                pace *= block.type
            paces.append(pace)               
        return int(Math_Func.sc_multiple(paces))

#The return value follows the pattern:
#[n, layer, atr]
def interpret(symbol):

    Move_list_01 = [
        #layer = 
        # 0     1     2
        ['B\'', 'S', 'F'],  #atr = 1
        ['B2', 'S2', 'F2'], #atr = 2
        ['B', 'S\'', 'F\''] #atr = 3
    ]
    Move_list_02 = [
        ['D', 'E', 'U\''],
        ['D2', 'E2', 'U2'],
        ['D\'', 'E\'', 'U']
    ]
    Move_list_21 = [
        ['L', 'M', 'R\''],
        ['L2', 'M2', 'R2'],
        ['L\'', 'M\'', 'R']
    ]
    atr = 1
    layer = 0
    #atr depends on the first index
    #layer depends on the second
    while atr <= 3:
        layer = 0
        while layer < 3:
            if symbol == Move_list_01[atr-1][layer]:
                return [[0, 1], layer, atr]
            elif symbol == Move_list_02[atr-1][layer]:
                return [[0, 2], layer, atr]
            elif symbol == Move_list_21[atr-1][layer]:
                return [[2, 1], layer, atr]
            else:
                layer += 1
        atr += 1 

    os._exit(0)

main()