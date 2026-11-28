import Cube
import sys

cube = Cube.Cube()

def main():
    for move in sys.argv[1:]:
        parameter = Cube.interpret(move)
        n = parameter[0]
        layer = parameter[1]
        atr = parameter[2]
        cube.move(n, layer, atr)

    print(f"{cube.count_alg()} times of repeating is required before restoring the cube.")

main()