
# Oppsett av virtuelt arbeidsmiljø og feilsøking av oppsett

Windows PowerShell har en sikkerhetsinnstilling som blokkerer kjøring av PowerShell-skript som standard i ditt miljø.

Etter og ha satt opp det virtuellemiljøet som jeg skal arbeide i, så fikk jeg ikke aktivert med kommandoen: activate. Fordi, Windows PowerShell har en sikkerhetsinnstilling som blokkerer kjøring av PowerShell-skript som standard i ditt miljø.

Jeg kjørte kommandoen for å kunne aktivere miljøet:

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

Etter det kunne kjøre scriptet ./Activate.ps1 for å gå inn in det virtuelle miljøet som jeg hadde sattopp.

