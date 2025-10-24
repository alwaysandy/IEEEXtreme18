LMN = input()
L = int(LMN.split()[0])
M = int(LMN.split()[1])
N = int(LMN.split()[2])

aLines = []
bLines = []

aSlopes = []
bSlopes = []

def slope(y, x):
    slope = y[1]-y[0] / x[1]-x[0]
    return slope

for i in range(M):
    direction, intersect = input().split()
    intersect = int(intersect)
    if direction == 'U':
        # If going up, save x intersect, and set y to square length
        # aLines.append([intersect, L])
        aSlopes.append(slope([L, 0], [intersect, 0]))
    else:
        # Else going side, save y intersect, and set x to square length
        # aLines.append([L, intersect])
        aSlopes.append(slope([intersect, 0], [L, 0]))

for i in range(N):
    direction, intersect = input().split()
    intersect = int(intersect)
    if direction == 'U':
        # If going up, save x intersect, and set y to square length
        bSlopes.append(slope([0, 0],[L - intersect, 30]))
    else:
        # Else going side, save y intersect, and set x to square length
        bSlopes.append(slope([L - intersect, 0], [0, 30]))
