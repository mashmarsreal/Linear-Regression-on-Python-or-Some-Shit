import matplotlib.pyplot as plt

# DATA
print("========== Data ==========")
X = [8,7,6,5,4,9,7,6,5,4]
Y = [15,20,25,30,35,10,22,27,33,38]
print("X                  = " , X)
print("Y                  = " , Y)
n = len(X)
print()

# TABEL
print ("========== TABEL ==========")
XKuadrat = [object**2 for object in X]
YKuadrat = [object**2 for object in Y]
XY = [X * Y for X, Y in zip(X,Y)]
print("X^2                = " , XKuadrat)
print("Y^2                = " , YKuadrat)
print("XY                 = " , XY)
print()

# SIGMA
print ("========== Total ==========")
Ytot = sum(Y)
Xtot = sum(X)
X2tot = sum(XKuadrat)
Y2tot = sum(YKuadrat)
XYtot = sum(XY)
print("X total            = " , Xtot)
print("Y total            = " , Ytot)
print("X^2 total          = " , X2tot)
print("Y^2 total          = " , Y2tot)
print("XY total           = " , XYtot)
print()

# REGRESI
print("========== REGRESI ==========")
b = ((n*XYtot) - (Xtot*Ytot))/((n*X2tot) - (Xtot*Xtot))
a = (Ytot - (b*Xtot))/n
print ("b                  = " , round(b, 2))
print ("a                  = " , round(a, 2))
print ("Persamaan Regresi  = ",round(b, 2),"X"," + ", round(a, 2))
print()

# GRAFIK
print("========== GRAFIK ==========")
plt.scatter(X, Y, color='blue', label='Data Asli')

# Garis regresi
Y_pred = [b * x + a for x in X]
plt.plot(X, Y_pred, color='red', label=f"Y = {round(b,2)}X + {round(a,2)}")

plt.xlabel("Jam Tidur per Malam (X)")
plt.ylabel("Pengeluaran Kopi per Minggu (Y, ribu rupiah)")
plt.title("Apakah Waktu Tidur Mempengaruhi Jumlah Uang yang Dihabiskan untuk Kopi?")
plt.legend()

plt.show()
