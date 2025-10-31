count = 0
matrix = [["-"]*3 for i in range(3)]
for row in matrix:
  print(' '.join(map(str, row)))
def tern_x () :
    print("Ход для X")
    n= int(input("выберите строку для X:"))
    k = int(input("Выберите столбец для X:"))
    if matrix[n-1][k-1] == "-" :
        matrix[n-1][k-1]= "x"
        for row in matrix:
            print(' '.join(map(str, row)))
    else:
        print("Так ходить нельзя!")
        tern_x()
def tern_o():
    print("Ход для 0")
    n= int(input("выберите строку для 0 :"))
    k = int(input("Выберите столбец для 0 :"))
    if matrix[n-1][k-1] == "-" :
        matrix[n-1][k-1]= "0"
        for row in matrix:
            print(' '.join(map(str, row)))
    else:
        print("Так ходить нельзя!")
        tern_o()
while count < 10:
    tern_x()
    count += 1
    if (matrix[0][0] == "x" and matrix[0][1] == "x" and matrix[0][2] == "x") or (matrix[1][0] == "x" and matrix[1][1] == "x" and matrix[1][2] == "x")or (matrix[2][0] == "x" and matrix[2][1] == "x" and matrix[2][2] == "x")or (matrix[0][0] == "x" and matrix[1][0] == "x" and matrix[2][0] == "x") or (matrix[0][1] == "x" and matrix[1][1] == "x" and matrix[2][1] == "x")or (matrix[0][2] == "x" and matrix[1][2] == "x" and matrix[2][2] == "x") or (matrix[0][0]=="x" and matrix[1][1] == "x" and matrix[2][2] == "x") or (matrix[0][2]=="x"  and matrix[1][1]=="x" and matrix[2][0]=="x"):
        print("Победил крестик!")
        break
    if count == 9 :
        print("Ничья!")
        break
    tern_o()
    count += 1
    if  (matrix[0][0] == "0" and matrix[0][1] == "0" and matrix[0][2] == "0") or (matrix[1][0] == "0" and matrix[1][1] == "0" and matrix[1][2] == "0")or (matrix[2][0] == "0" and matrix[2][1] == "0" and matrix[2][2] == "0")or (matrix[0][0] == "0" and matrix[1][0] == "0" and matrix[2][0] == "0") or (matrix[0][1] == "0" and matrix[1][1] == "0" and matrix[2][1] == "0")or (matrix[0][2] == "0" and matrix[1][2] == "0" and matrix[2][2] == "0") or (matrix[0][0]=="0" and matrix[1][1] == "0" and matrix[2][2] == "0") or (matrix[0][2]=="0"  and matrix[1][1]=="0" and matrix[2][0]=="0"):
        print("Победа у нолика!")
        break