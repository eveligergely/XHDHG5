Hallgató:
Eveli Gergely - XHDHG5

Feladat leírása:
A program egy 4×4-es memóriajáték.
A játékban 16 kártya jelenik meg fekete háttérrel.
A játékos egy kártyára kattintva felfedi a mögötte található színt.
A cél a 8 színpár megtalálása a lehető legrövidebb időn belül.
A játék 100 másodperces visszaszámlálóval működik.
Ha a két felfordított kártya megegyezik, a kártyák eltűnnek a játékból: fehérre váltanak, nem kattinthatók, és a helyük változatlan marad.
Ha a kártyák nem egyeznek, visszafordulnak fekete háttérre.
Ha lejár az idő, a program hibaablakot jelenít meg „Lejárt az idő!” felirattal, majd bezárja az alkalmazást.
Ha a felhasználó megtalálja az összes párt, felugró ablak jelenik meg „Nyertél!” felirattal, és a bezárása után a program kilép.
A felület fehér háttérrel rendelkezik, és kizárólag a visszaszámlálót és a kártyákat tartalmazza.
A grafikus felület megvalósítása tkinterrel történik.

Modulok és a modulokban használt függvények:

EGmodul.py (saját modul, bemutatandó modul)
Az EGPakli osztály tartalmazza a színlista inicializálását.
Az EGPakli osztály parok függvénye elkészíti és összekeveri a 16 elemű paklit.
Az EGido függvény kezeli az időérték matematikai formázását (math.floor).

main.py
Az APP osztály vezérli az egész grafikus alkalmazást.
A fordit metódus kezeli a kártyák megfordítását és színeik megjelenítését.
Az ellenoriz metódus vizsgálja a két felfordított kártyát, és elvégzi a megfelelő műveletet (eltüntetés vagy visszafordítás).
A visszaszam metódus kezeli a visszaszámláló működését, az idő lejártának kezelését és a program bezárását.

Osztályok:
APP
A grafikus felület, a játék működtetése, a kártyák logikája és az időzítő kezelése tartozik hozzá.

EGPakli
A memóriajáték színpárjainak generálásáért felelős osztály a saját modulban.