import sys

def getSudoku():
    print("-- Sudoku Solver v1.1 --")
    print("Input 9x9 Sudoku (0 for blank):")
    
    arr = []
    for _ in range(9):
        arr.append(list(map(int, input().split())))
    return arr

sdk = getSudoku()

def printSudoku():
    for row in sdk:
        for i in row:
            print(i, end = ' ')
        print()

def getRow(y):
    return sdk[y]
def getColumn(x):
    arr = []
    for i in range(9):
        arr.append(sdk[i][x])
    return arr
def getBox(y, x):
    arr = []
    for i in range(y // 3 * 3, y // 3 * 3 + 3):
        for j in range(x // 3 * 3, x // 3 * 3 + 3):
            arr.append(sdk[i][j])
    return arr

def isInRow(n, y):
    return (n in getRow(y))
def isInColumn(n, x):
    return (n in getColumn(x))
def isInBox(n, x, y):
    return (n in getBox(x, y))
    
def getEmptyPos():
    arr = []
    for i in range(9):
        for j in range(9):
            if sdk[i][j] == 0:
                arr.append([i, j])
    return arr

emptyPos = getEmptyPos()
emptyPosCount = len(emptyPos)

def backTrack(k):
    if k == emptyPosCount:
        print("\nAnswer:")
        printSudoku()
        sys.exit(0)
        
    kPos = emptyPos[k]
    for i in range(1, 10):
        if not (isInRow(i, kPos[0]) or isInColumn(i, kPos[1]) or isInBox(i, kPos[0], kPos[1])):
            sdk[kPos[0]][kPos[1]] = i
            backTrack(k + 1)
            sdk[kPos[0]][kPos[1]] = 0

backTrack(0)
