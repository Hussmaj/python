# Dokumentasjon
## Vær program
### Beskrivelse: 
Utviklet ett lite program som henter ut værdata fra et eksternt API. Funksjonene i programmet henter blant annet temperatur,følessom temperatur, luftfuktighet, vindhastighet og vindretning

### Teknologier:
- Python
- requests – bibliotek for API-forespørsler.
- JSON – format for mottak og behandling av data.
- Open-Meteo – eksternt API for værdata.
  
### Feilsøking:
Under utviklingen jobbet jeg med å forstå hvordan API-et sender tilbake data, og hvordan jeg kunne hente ut riktig informasjon fra JSON-responsen. Jeg måtte også teste funksjonene for å kontrollere at de hentet ut riktig værdata.

### Resulater:
Gjennom dette har jeg fått praktisk erfaring med API-integrasjon, behandling av JSON-data og bruk av funksjoner i Python.
Jeg har også fått bedre forståelse for hvordan eksterne API-er kan brukes til å hente informasjon og bygge egne programmer.

<<<<<<< HEAD
### Oppdatert Kode:
I denne versjonen har jeg forbedret strukturen i programmet ved å samle API-forespørselen i en funksjon (getData()). I stedet for at hver funksjon sender en egen forespørsel til API-et, hentes all værdata en gang og sendes videre til de andre funksjonene.  

Jeg har også brukt parametere til å dele data mellom funksjonene. Dette gjør koden mer effektiv, ryddig og enklere å vedlikeholde.  
=======
### Oppdatert Kode v02:
I denne versjonen har jeg forbedret strukturen i programmet ved å samle API-forespørselen i en funksjon (getData()). I stedet for at hver funksjon sender en egen forespørsel til API-et, hentes all værdata en gang og sendes videre til de andre funksjonene.

Jeg har også brukt parametere til å dele data mellom funksjonene. Dette gjør koden mer effektiv, ryddig og enklere å vedlikeholde.

### Oppdatert versjon v03:

Parsing av Url. 
I denne versjonen lar jeg brukeren av programmet velge selv hvilken by de ønsker og få værdata.
>>>>>>> 0675fc474c8c70f2a7d1142b2a4475239765e53a
