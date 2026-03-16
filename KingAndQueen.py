def King():
    kr = int(input("Enter King Row : "))
    kc = int(input("Enter King Col : "))
    qr = int(input("Enter Queen Row : "))
    qc = int(input("Enter Queen Col : "))
    
    if not (0<=kr<=2 and 0<=kc<=2 and 0<=qr<=2 and 0<=qc<=2 ):
        return "Coordinates must be in 0 - 2"
    
    if kr==qr and kc == qc : return "Position not be same"
    
    same_row = kr==qr
    same_col = kc==qc
    same_diagonal = abs(kr-qr) == abs(kc-qc)
    
    if same_row or same_col or same_diagonal: 
        return "King is Killed By Queen"
    return "King is Safe"
    
print(King())