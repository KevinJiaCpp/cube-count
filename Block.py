import Math_Func

directions = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]]

def main():
    pass

class Block:

    def __init__(self, posi):
        self.posi = posi[:]
        self.loca = posi[:]
        self.type = get_type(posi)
        self.dire = [0, 1, 2, 3, 4, 5]

    #Mark that n need to be specially processed beforehand
    def move(self, n):
        new_loca = Math_Func.spin(Math_Func.gene_coor([self.loca[n[0]], self.loca[n[1]]]))
        new_loca = Math_Func.gene_index(new_loca)
        self.loca[n[0]] = new_loca[0]
        self.loca[n[1]] = new_loca[1]

    def change_dire(self, n):
        new_dire = [0, 0, 0, 0, 0, 0]
        for i in range(0, 6):
            coor = directions[i][:]
            if coor[Math_Func.l_index(n)] == 0:
                new_coor = Math_Func.spin([coor[n[0]], coor[n[1]]])
                coor[n[0]] = new_coor[0]
                coor[n[1]] = new_coor[1]
            j = directions.index(coor)
            new_dire[j] = self.dire[i]
        self.dire = new_dire[:]     

def get_type(posi):
    i = 3
    while True:
        if not 1 in posi:
            return i
        else:
            posi.remove(1)
        i -= 1

main()