# Værapp

Et Python-prosjekt jeg laget for å lære å hente data fra et API og kjøre et program i Docker.

Skriv inn en by, så får du se temperatur, følt temperatur, luftfuktighet og vind.   
Værdataene kommer fra [Open-Meteo](https://open-meteo.com/).

## Filene

- `mainNew.py` – starter programmet og henter dataene fra API-ene  
- `functions.py` – henter ut værverdiene og skriver dem ut

## Slik kjører du den

Har du Docker installert, holder det med denne kommandoen:

```
docker run -it --rm husseinma/weather-app:1.0
```

Vil du bygge den selv fra koden:

```
docker build -t weather-app .
docker run -it --rm weather-app
```
