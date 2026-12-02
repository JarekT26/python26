#02.12.26 Jarek Treier

# Kasuta Python Turtles’i, et visualiseerida maantee tõusu, mis 140 meetri jooksul tõuseb 15 meetrit. Sinu ülesandeks on arvutada maantee tõusunurk ja näidata, kui suurt tõusu protsentides liiklusmärk enne tõusu kuvaks.
# Tõusunurga arvutamine: Kasuta tangensfunktsiooni inversi (atan), et leida tõusunurk radiaanides, ja teisenda see kraadideks. Nurk (kraadides) = atan(tõus/maa) × (180/π).
# Tõusu protsent: Tõusu protsent on (vertikaalne tõus / horisontaalne vahemaa) × 100.
# Ümarda täisarvuti ja kuva vastus konsoolis
import math
import turtle

tous = 15
maa = 140
nurk = math.atan(tous/maa) * (180/math.pi)
prots = int((nurk / maa)*100)
print(prots)
turtle.lt(nurk)
turtle.forward(maa*2)



turtle.done()