article = str(input("nom de votre article : "))
prix= float(input("entre prix  : "))
quantité =int( input("entre la quantité : "))
remise =int(input("entre la remise : "))

total =  prix * quantité
remise_dh = total * 10/100
payer = total - remise_dh

print("Total : ",total)
print("Remise : ",remise_dh)
print("à payer : ",payer)