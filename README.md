PhoneShop
A projekt célja:
A projekt célja egy egyszerű telefonkészlet-kezelő rendszer fejlesztése volt, amelyen keresztül DevOps eszközök és
 folyamatok használatát tudtam bemutatni. Az alkalmazás egy REST API-t biztosít, amely lehetővé teszi telefonok
 tárolását, lekérdezését és törlését, valamint a készlet aktuális összértékének meghatározását.

A hangsúly nem egy összetett üzleti alkalmazás elkészítésén volt, hanem egy olyan rendszer kialakításán, amelyhez
 reprodukálható fejlesztési környezet, automatizált ellenőrzések és üzemeltetési megoldások kapcsolódnak.

Felhasznált technológiák:
Python
Flask
SQLAlchemy
SQLite
Docker
Docker Compose
GitHub Actions
Prometheus
Bandit
Pytest

A rendszer felépítése:
Az alkalmazás Flask alapokra épül. Az adatok SQLite adatbázisban tárolódnak, az adatbázis kezelését SQLAlchemy végzi.

A rendszer főbb elemei:
REST API
SQLite adatbázis
Docker konténer
GitHub Actions CI folyamat
Prometheus konfiguráció monitoringhoz
Funkciók

Az alkalmazás jelenleg az alábbi funkciókat támogatja:
Telefonok listázása
A rendszerben tárolt telefonok lekérdezése.
GET /phones
Telefon hozzáadása
Új telefon rögzítése.
POST /phones
Példa kérés:

{
  "brand": "Samsung",
  "model": "Galaxy S24",
  "price": 350000,
  "stock": 8
}
Telefon törlése
DELETE /phones/{id}
Készlet összértékének meghatározása
A rendszer kiszámolja a készleten lévő telefonok teljes értékét.
GET /analytics/inventory-value
Telepítés

A repository klónozása után a függőségek telepíthetők az alábbi módon:
pip install -r app/requirements.txt

Az alkalmazás indítása:
python app/app.py
Sikeres indítás után az API a 5000-es porton érhető el.

Docker használata
Image építése:
docker build -t phoneshop .

Konténer indítása:
docker run -p 5000:5000 phoneshop
Tesztelés
A projekt Pytest alapú automatizált teszteket tartalmaz.

A tesztek futtatása:
pytest tests/
A GitHub Actions workflow minden push és pull request esetén automatikusan lefuttatja a teszteket.

Folyamatos integráció
A projekt GitHub Actions használatával valósítja meg a folyamatos integrációt.

A workflow végrehajtja:
a függőségek telepítését,
az alkalmazás indítását,
az automatizált tesztek futtatását,
a Bandit biztonsági ellenőrzést.
Biztonság
A forráskód ellenőrzésére Bandit került használatra.
A függőségek dokumentálására SBOM készült, amely a projekt gyökérkönyvtárában található sbom.json fájlban érhető el.
A projekt nem tartalmaz valódi felhasználónevet, jelszót vagy egyéb érzékeny adatot.

Monitoring
A monitoringhoz Prometheus konfiguráció készült a monitoring/prometheus.yml fájlban.
A konfiguráció lehetővé teszi az alkalmazás monitorozását és a későbbi bővítést további metrikákkal.

Felhasználói folyamatok:
1. Telefonok lekérdezése
A felhasználó lekéri a rendszerben tárolt telefonokat. Az alkalmazás az adatbázisból kiolvassa az adatokat és JSON
 formátumban visszaadja azokat.

2. Új telefon hozzáadása
A felhasználó egy POST kérés segítségével új telefont rögzít. A rendszer eltárolja az adatokat az adatbázisban, majd
 visszaadja a létrehozott rekord adatait.

3. Helyreállítás adatbázismentésből
Adatvesztés esetén a korábban elkészített mentés visszamásolható az alkalmazás adatkönyvtárába, így az adatok
 helyreállíthatók.

Helyreállítási eljárás

Biztonsági mentés készítése:
cp instance/phones.db backup.db

Visszaállítás:
cp backup.db instance/phones.db
A visszaállítás után az alkalmazás újraindítható, majd a /phones végponttal ellenőrizhető az adatok megléte.

AI használata:
A projekt elkészítése során AI alapú eszközöket is használtam. Az AI elsősorban a dokumentáció elkészítésében, a
 Docker és GitHub Actions konfiguráció kialakításában, valamint egyes programozási feladatok megoldásában nyújtott
 segítséget.Az AI által javasolt megoldásokat minden esetben manuálisan ellenőriztem, futtattam és teszteltem,
 mielőtt bekerültek volna a projektbe.
