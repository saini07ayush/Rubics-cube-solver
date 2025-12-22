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
def display_cube(self):
        f = self.faces
        
        # Top 
        print("      " + " ".join(f['U'][0:3]))
        print("      " + " ".join(f['U'][3:6]))
        print("      " + " ".join(f['U'][6:9]))
        print()
        
        # Middle
        for i in range(3):
            print(" ".join(f['L'][i*3:(i+1)*3]) + " " + 
                  " ".join(f['F'][i*3:(i+1)*3]) + " " + 
                  " ".join(f['R'][i*3:(i+1)*3]) + " " + 
                  " ".join(f['B'][i*3:(i+1)*3]))
        print()
        
        # Bottom
        print("      " + " ".join(f['D'][0:3]))
        print("      " + " ".join(f['D'][3:6]))
        print("      " + " ".join(f['D'][6:9]))
    
def rotate_face_cw(self, face):
        f = self.faces[face]
        self.faces[face] = [f[6], f[3], f[0], f[7], f[4], f[1], f[8], f[5], f[2]]
    
def rotate_face_ccw(self, face):
        self.rotate_face_cw(face)
        self.rotate_face_cw(face)
        self.rotate_face_cw(face)
    
def move(self, notation):
        self.solution_moves.append(notation)
        
        if notation == "R":
            self.rotate_face_cw('R')
            temp = [self.faces['F'][2], self.faces['F'][5], self.faces['F'][8]]
            self.faces['F'][2], self.faces['F'][5], self.faces['F'][8] = self.faces['D'][2], self.faces['D'][5], self.faces['D'][8]
            self.faces['D'][2], self.faces['D'][5], self.faces['D'][8] = self.faces['B'][6], self.faces['B'][3], self.faces['B'][0]
            self.faces['B'][6], self.faces['B'][3], self.faces['B'][0] = self.faces['U'][2], self.faces['U'][5], self.faces['U'][8]
            self.faces['U'][2], self.faces['U'][5], self.faces['U'][8] = temp
        elif notation == "R'":
            for _ in range(3): self.move("R")
            self.solution_moves.pop()
            self.solution_moves.pop()
            self.solution_moves.pop()
            self.solution_moves.append("R'")
        elif notation == "L":
            self.rotate_face_cw('L')
            temp = [self.faces['F'][0], self.faces['F'][3], self.faces['F'][6]]
            self.faces['F'][0], self.faces['F'][3], self.faces['F'][6] = self.faces['U'][0], self.faces['U'][3], self.faces['U'][6]
            self.faces['U'][0], self.faces['U'][3], self.faces['U'][6] = self.faces['B'][8], self.faces['B'][5], self.faces['B'][2]
            self.faces['B'][8], self.faces['B'][5], self.faces['B'][2] = self.faces['D'][0], self.faces['D'][3], self.faces['D'][6]
            self.faces['D'][0], self.faces['D'][3], self.faces['D'][6] = temp
        elif notation == "L'":
            for _ in range(3): self.move("L")
            self.solution_moves.pop()
            self.solution_moves.pop()
            self.solution_moves.pop()
            self.solution_moves.append("L'")
        elif notation == "U":
            self.rotate_face_cw('U')
            temp = [self.faces['F'][0], self.faces['F'][1], self.faces['F'][2]]
            self.faces['F'][0], self.faces['F'][1], self.faces['F'][2] = self.faces['R'][0], self.faces['R'][1], self.faces['R'][2]
            self.faces['R'][0], self.faces['R'][1], self.faces['R'][2] = self.faces['B'][0], self.faces['B'][1], self.faces['B'][2]
            self.faces['B'][0], self.faces['B'][1], self.faces['B'][2] = self.faces['L'][0], self.faces['L'][1], self.faces['L'][2]
            self.faces['L'][0], self.faces['L'][1], self.faces['L'][2] = temp
        elif notation == "U'":
            for _ in range(3): self.move("U")
            self.solution_moves.pop()
            self.solution_moves.pop()
            self.solution_moves.pop()
            self.solution_moves.append("U'")
        elif notation == "D":
            self.rotate_face_cw('D')
            temp = [self.faces['F'][6], self.faces['F'][7], self.faces['F'][8]]
            self.faces['F'][6], self.faces['F'][7], self.faces['F'][8] = self.faces['L'][6], self.faces['L'][7], self.faces['L'][8]
            self.faces['L'][6], self.faces['L'][7], self.faces['L'][8] = self.faces['B'][6], self.faces['B'][7], self.faces['B'][8]
            self.faces['B'][6], self.faces['B'][7], self.faces['B'][8] = self.faces['R'][6], self.faces['R'][7], self.faces['R'][8]
            self.faces['R'][6], self.faces['R'][7], self.faces['R'][8] = temp
        elif notation == "D'":
            for _ in range(3): self.move("D")
            self.solution_moves.pop()
            self.solution_moves.pop()
            self.solution_moves.pop()
            self.solution_moves.append("D'")
        elif notation == "F":
            self.rotate_face_cw('F')
            temp = [self.faces['U'][6], self.faces['U'][7], self.faces['U'][8]]
            self.faces['U'][6], self.faces['U'][7], self.faces['U'][8] = self.faces['L'][8], self.faces['L'][5], self.faces['L'][2]
            self.faces['L'][2], self.faces['L'][5], self.faces['L'][8] = self.faces['D'][0], self.faces['D'][1], self.faces['D'][2]
            self.faces['D'][0], self.faces['D'][1], self.faces['D'][2] = self.faces['R'][6], self.faces['R'][3], self.faces['R'][0]
            self.faces['R'][0], self.faces['R'][3], self.faces['R'][6] = temp
        elif notation == "F'":
            for _ in range(3): self.move("F")
            self.solution_moves.pop()
            self.solution_moves.pop()
            self.solution_moves.pop()
            self.solution_moves.append("F'")
        elif notation == "B":
            self.rotate_face_cw('B')
            temp = [self.faces['U'][0], self.faces['U'][1], self.faces['U'][2]]
            self.faces['U'][0], self.faces['U'][1], self.faces['U'][2] = self.faces['R'][2], self.faces['R'][5], self.faces['R'][8]
            self.faces['R'][2], self.faces['R'][5], self.faces['R'][8] = self.faces['D'][8], self.faces['D'][7], self.faces['D'][6]
            self.faces['D'][6], self.faces['D'][7], self.faces['D'][8] = self.faces['L'][0], self.faces['L'][3], self.faces['L'][6]
            self.faces['L'][0], self.faces['L'][3], self.faces['L'][6] = temp
        elif notation == "B'":
            for _ in range(3): self.move("B")
            self.solution_moves.pop()
            self.solution_moves.pop()
            self.solution_moves.pop()
            self.solution_moves.append("B'")
            
def is_solved(self):
    for face in self.faces.values():
        if len(set(face)) != 1:
            return False
    return True

def do_algorithm(self, alg):
    for m in alg.split():
        self.move(m)

def solve_white_cross(self):
    print("\n=== STEP 1: WHITE CROSS ===")
    
    edge_positions = [
        (('U', 1), ('B', 1)), 
        (('U', 3), ('L', 1)),  
        (('U', 5), ('R', 1)),  
        (('U', 7), ('F', 1)),  
    ]
    
    target_colors = [
        ('W', 'O'),  
        ('W', 'B'),  
        ('W', 'G'),  
        ('W', 'R'),  
    ]
    
    for target_idx, (pos1, pos2) in enumerate(edge_positions):
        target_c1, target_c2 = target_colors[target_idx]
        
        if self.faces[pos1[0]][pos1[1]] == target_c1 and self.faces[pos2[0]][pos2[1]] == target_c2:
            continue
        
        found = False
        for _ in range(4):
            if self.faces[pos1[0]][pos1[1]] == target_c1 and self.faces[pos2[0]][pos2[1]] == target_c2:
                found = True
                break
            self.move('U')
        
        if not found:
            for _ in range(4):
                if self.faces['D'][1] == 'W' or self.faces['F'][7] == 'W':
                    self.do_algorithm("F F")
                self.move('D')
    
    print("White cross complete")
