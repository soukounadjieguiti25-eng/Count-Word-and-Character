for i in range(4):          # 4 rows
    for j in range(5):      # 5 columns
        if j == 2:
            print("0", end=" ")
        elif (i == 1 or i == 2) and (j == 1 or j == 3):
            print("0", end=" ")
        else:
            print("X", end=" ")
    print()