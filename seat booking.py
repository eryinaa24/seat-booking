R, C=map(int, input().split())
K=int(input())

#Buat dewan kosong
hall=[]
for i in range (R):
    row=[]
    for j in range(C):
        row.append('.')
    hall.append(row)

rejected=0

#Semak setiap tempahan satu persatu
for i in range(K):
    r, s=map(int, input().split())

    #Kalau nombor baris/kerusi prlik (kurang dari 1 atau lebih dari saiz dewan)
    if r<1 or r>R or s<1 or s>C:
        rejected=rejected+1

    #Kalau kerusi tu dah ada 'X'
    elif hall[r-1][s-1]=='X':
        rejected=rejected+1

    #Kalau semua okay dan kerusi masih kosong, tanda 'X'
    else:
        hall[r-1][s-1]='X'

for i in range (R):
    print("".join(hall[i]))

print ("Rejected: ", rejected)
