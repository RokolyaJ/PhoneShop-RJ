PhoneShop – PostgreSQL mentési és helyreállítási teszt
A teszt célja
A teszt során azt ellenőriztem, hogy a PhoneShop PostgreSQL-adatbázisáról készített biztonsági mentés visszaállítható-e, és a visszaállított adatok megegyeznek-e az eredeti adatokkal.

A helyreállítást elkülönített tesztkörnyezetben végeztem, hogy a működő alkalmazás adatait ne veszélyeztessem.

Tesztkörnyezet
Alkalmazás: PhoneShop
Adatbázis: PostgreSQL 16
Környezet: Docker Compose
Teszt időpontja: 2026. december 13.
Mentési formátum: PostgreSQL custom dump
Mentési eszköz: pg_dump
Visszaállítási eszköz: pg_restore
Kiindulási állapot
Az adatbázis a következő tesztrekordot tartalmazta:

ID	Gyártó	Modell	Ár	Készlet
1	Apple	iPhone 15	300000	3
A teljes készletérték 900000 Ft volt.

Biztonsági mentés
A mentést a PostgreSQL pg_dump eszközével készítettem.

A mentés fájlja:

backups/phoneshop-backup.dump

A mentés mérete körülbelül 2,8 KB volt.

A pg_restore --list paranccsal ellenőriztem, hogy a mentés tartalmazza a phone táblát és annak adatait.

Visszaállítás
A visszaállításhoz külön adatbázist hoztam létre:

phoneshop_restore_test

A mentést pg_restore segítségével ebbe az adatbázisba töltöttem vissza.

A visszaállítás során a meglévő phoneshop adatbázist nem töröltem és nem módosítottam.

Ellenőrzés
A visszaállított adatbázisban SQL-lekérdezéssel ellenőriztem a telefon adatait.

Eredmény:

ID: 1
Gyártó: Apple
Modell: iPhone 15
Ár: 300000
Készlet: 3
A készletértéket külön SQL-lekérdezéssel ellenőriztem.

Eredmény:

900000

Ez megegyezett a mentés előtti értékkel.

Eredmény
A mentési és visszaállítási teszt sikeres volt.

A PostgreSQL-adatbázis tartalma egy külön tesztadatbázisba visszaállíthatónak bizonyult.

A vizsgált rekord és a készletérték sértetlenül megmaradt.

Korlátok
A teszt külön adatbázisba történő visszaállítást igazolt.

Nem történt teljes rendszerleállással járó katasztrófahelyzet-szimuláció.

A tényleges RTO és RPO értékeket ez a teszt nem mérte.
