seconde = int(input("entre la duré en seconde : "))

heure = seconde // 3600
reste = seconde % 3600
en_minute = reste // 60 
restant_en_seconde = reste % 60


print(f"{heure} h {en_minute:02d} min {restant_en_seconde:02d} s")