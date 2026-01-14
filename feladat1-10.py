irszam = input("Irányítószám: ")
varos = input("Város: ")
kozterulet = input("Közterület neve: ")
jelleg = input("Közterület jellege (utca, tér stb.): ")
hazszam = input("Házszám: ")

print(irszam, varos, kozterulet, jelleg, hazszam)





vezetek1 = input("Első vezetéknév: ")
vezetek2 = input("Második vezetéknév: ")
kereszt1 = input("Első keresztnév: ")
kereszt2 = input("Második keresztnév: ")

print(vezetek1, kereszt1)
print(vezetek1, kereszt2)
print(vezetek2, kereszt1)
print(vezetek2, kereszt2)





havi_fizetes = float(input("Havi fizetés (Ft): "))
eves_fizetes = havi_fizetes * 12

print("Éves fizetés:", eves_fizetes, "Ft")





arfolyam = float(input("1 euró hány Ft: "))
euro = float(input("Átváltandó euró összege: "))

forint = euro * arfolyam
print("Forintban:", forint, "Ft")





a = float(input("a oldal: "))
b = float(input("b oldal: "))

kerulet = 2 * (a + b)
terulet = a * b

print("Kerület:", kerulet)
print("Terület:", terulet)




import math

r = float(input("Sugár: "))

kerulet = 2 * math.pi * r
terulet = math.pi * r * r

print("Kerület:", kerulet)
print("Terület:", terulet)





import math

a = float(input("Első befogó: "))
b = float(input("Második befogó: "))

c = math.sqrt(a * a + b * b)
print("Átfogó:", c)





ut = float(input("Megtett út (km): "))
ido = float(input("Eltelt idő (óra): "))

atlag = ut / ido
print("Átlagsebesség:", atlag, "km/h")





fogyasztas = float(input("Fogyasztás (l/100km): "))
ar = float(input("Benzin ára (Ft/l): "))
tav = float(input("Távolság (km): "))

uzemanyag = (tav / 100) * fogyasztas
koltseg = uzemanyag * ar

print("Útiköltség:", koltseg, "Ft")





tomeg = float(input("Tömeg (kg): "))
magassag_cm = float(input("Magasság (cm): "))

magassag_m = magassag_cm / 100
tti = tomeg / (magassag_m ** 2)

print("Testtömegindex:", tti)
