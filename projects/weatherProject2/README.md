# Værapp

En liten værapp skrevet i Python. Du skriver inn navnet på en by, og appen viser været der akkurat nå:

- temperatur
- følt temperatur
- luftfuktighet
- vindstyrke (m/s)
- vindretning

Værdataene hentes fra [Open-Meteo](https://open-meteo.com/).

## Kjør med Docker

Du trenger Docker og internettforbindelse.

Bygg imaget:

```
docker build -t weather-app .
```

Start appen:

```
docker run -it --rm weather-app
```

## Kjør fra Docker Hub

Du kan også kjøre den ferdige versjonen uten å bygge selv:

```
docker run -it --rm <brukernavn>/weather-app:1.0
```

## Hva jeg har brukt

- Python og `requests`
- Docker
- Open-Meteo sitt API****
