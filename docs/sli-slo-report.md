PhoneShop – SLI/SLO mérési jelentés
A mérés célja
A mérés célja a PhoneShop REST API működésének és teljesítményének ellenőrzése volt Prometheus segítségével.

A vizsgálatot egy különálló, Docker Compose segítségével indított tesztkörnyezetben végeztem.

A rendszer Flask alkalmazásból és PostgreSQL adatbázisból áll. A metrikák gyűjtését Prometheus végzi, az adatok megjelenítésére Grafana dashboard készült.

Tesztkörnyezet
Alkalmazás: PhoneShop
API port: 5001
Prometheus port: 9091
Grafana port: 3001
Adatbázis: PostgreSQL 16
Teszt időpontja: 2026. december 13.
Vizsgált SLI-mutatók
1. Rendelkezésre állás
PromQL:

up{job="phoneshop"}

Mért érték: 1 (UP)

A mérés időpontjában a Prometheus sikeresen elérte az alkalmazás metrikavégpontját.

Ez pillanatnyi elérhetőségi bizonyíték, nem hosszú távú rendelkezésreállás-mérés.

2. HTTP-kérések száma
PromQL:

sum(increase(flask_http_request_total[5m]))

Mért érték: körülbelül 33,69 kérés az ötperces időablakban.

A teszt során 30 HTTP GET kérést generáltam a /phones végpontra.

A Prometheus mintavételezés és extrapoláció miatt a számított érték eltérhet a tényleges kérésszámtól.

3. API-válaszidő (P95)
PromQL:

histogram_quantile(0.95, sum by (le) (rate(flask_http_request_duration_seconds_bucket[5m])))

Mért érték: 0,00475 másodperc, azaz 4,75 ms.

SLO cél: a P95 válaszidő legfeljebb 500 ms legyen.

Eredmény: a célérték a vizsgált időablakban teljesült.

4. HTTP 5xx hibaarány
PromQL:

100 * (sum(rate(flask_http_request_total{status=~"5.."}[5m])) or vector(0)) / clamp_min(sum(rate(flask_http_request_total[5m])) or vector(0), 0.000001)

Mért érték: 0%.

SLO cél: a HTTP 5xx szerverhibák aránya legfeljebb 1% legyen.

Eredmény: a célérték a vizsgált időablakban teljesült.

A mérés nem tartalmazza a HTTP 4xx klienshibákat.

Összegzés
A PhoneShop alkalmazás a teszt során elérhető volt, a HTTP-kérések száma és válaszideje mérhetőnek bizonyult.

A vizsgált ötperces időablakban a P95 válaszidő és a HTTP 5xx hibaarány megfelelt a meghatározott célértékeknek.

A hosszabb távú rendelkezésre állás és a terhelés alatti viselkedés további méréseket igényel.

Ellenőrzési környezet
A méréseket a GitHubról frissen klónozott PhoneShop projekt elkülönített Docker Compose környezetében végeztem.

A Grafana dashboard konfigurációja:

monitoring/grafana/phoneshop-dashboard.json
