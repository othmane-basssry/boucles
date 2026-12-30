'''
n = int(input("entre la nombre des jours : "))
somme = 0

for i in range (0,n+1):
    somme += i

print(f"LA somme : {somme}")
'''


N = int(input("entre un nombre des jours : " ))
somme = 0
i = 1
while i <= N:
    somme += i
    i += 1
    
print (f"LA SOMME : {somme}")