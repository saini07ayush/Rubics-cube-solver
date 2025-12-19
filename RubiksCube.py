class RubiksCube:
    def __init__(self):
        self.faces = {
            'U': ['W'] * 9,  
            'D': ['Y'] * 9,  
            'F': ['R'] * 9,  
            'B': ['O'] * 9,  
            'L': ['B'] * 9,  
            'R': ['G'] * 9   
        }
        self.solution_moves = []
        
    def copy(self):
        new_cube = RubiksCube()
        new_cube.faces = copy.deepcopy(self.faces)
        new_cube.solution_moves = self.solution_moves.copy()
        return new_cube
        
    def input_cube(self):
        print("\nRUBIK'S CUBE INPUT")
        print("\nEnter each face as colors first letter (row by row, left to right)")
        print("(Use: W=White, Y=Yellow, R=Red, O=Orange, B=Blue, G=Green)")
        print("\nFace orientation:")
        print("  U (Up/Top) - White center")
        print("  D (Down/Bottom) - Yellow center")
        print("  F (Front) - Red center")
        print("  B (Back) - Orange center")
        print("  L (Left) - Blue center")
        print("  R (Right) - Green center\n")
        
        for face_name in ['U', 'D', 'F', 'B', 'L', 'R']:
            while True:
                inp = input(f"Enter {face_name} face (9 colors): ").upper()
                if len(inp) == 9 and all(c in 'WYROBG' for c in inp):
                    self.faces[face_name] = list(inp)
                    break
                print("Invalid input! Enter exactly 9 colors using W,Y,R,O,B,G")