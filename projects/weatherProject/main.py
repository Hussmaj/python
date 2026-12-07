##Weather extracting
import requests
import json

def main():
    print("Welcome to weather app")
    getTemp()
    getHumidity()
    getWindSpeed()
    getWindDirection()

def getTemp():
    #Vi spesifiserer Latitude: 59.91273 og Longitude:10.74609 for byen Oslo
    url = "https://api.open-meteo.com/v1/forecast?latitude=59.91273&longitude=10.74609&current=temperature_2m"
    temp = requests.get(url)

    if temp.status_code == 200:
        #API-et returnerer JSON response, og får å kunne lese dataen så må JSON-responsen konverteres til en Python dictionary.
        data = temp.json()
        #print(json.dumps(data,indent=4))
        temperature = data["current"]["temperature_2m"]
        print("The temperature in Oslo is:", temperature, "°C")
        getApparentTemp()
    else:
        print("Error: Recieved status code: ", temp.status_code)

def getHumidity():
    url = "https://api.open-meteo.com/v1/forecast?latitude=59.91273&longitude=10.74609&current=relative_humidity_2m"
    humid = requests.get(url)
    if humid.status_code == 200:
        data = humid.json()
        #print(json.dumps(data,indent=4))
        humidity = data["current"]["relative_humidity_2m"]
        print("The humidity level in Oslo is:", humidity, "%")
    else:
        print("Error: Could not fetch data, recieved status code: ", humid.status_code)

def getWindSpeed():
    url = "https://api.open-meteo.com/v1/forecast?latitude=59.91273&longitude=10.74609&current=wind_speed_10m"
    speed = requests.get(url)

    if speed.status_code == 200:
        data = speed.json()
        #print(json.dumps(data, indent=4))
        windSpeed = data["current"]["wind_speed_10m"]
        print("The wind speed in Oslo is:", windSpeed, "m/s")
    else:
        print("Error: Could not fetch data, recieved status code: ", speed.status_code)

def getWindDirection():
    url = "https://api.open-meteo.com/v1/forecast?latitude=59.91273&longitude=10.74609&current=wind_direction_10m&wind_speed_unit=ms"
    direction = requests.get(url)

    if direction.status_code == 200:
        data = direction.json()
        #print(json.dumps(data, indent=4))
        wind_degrees = data["current"]["wind_direction_10m"]
        windDirectionConverter(wind_degrees)
    else:
        print("Error: Could not fetch data, recieved status code: ", direction.status_code)

def windDirectionConverter(n):

    #Lists teller fra 0
    directions = ["N", "NØ", "Ø", "SØ", "S", "SV", "V", "NV"]

    #Linjen under henter gradene fra functiontion getWindDirection(), utifra gradene kan vi vite hvor vinden blåser fra
    #Siden listen ovenfor teller for 0, er listen fra 0-7. Vi har altså delt passet i 8 deler og hver retning dekker 45 grader.
    #Modulo(%) operatoren hjelper oss å sikre at index alltid blir et gyldig listeindeks fra 0 til 7. 
    #Eksempel regnestykket
    # 203 / 45 = 4.511...
    # round(4.511...) = 5
    #5 % 8 = 5
    index = round(n / 45) % 8

    print("The wind is blowing from:", directions[index])

def getApparentTemp():
    url = "https://api.open-meteo.com/v1/forecast?latitude=59.91273&longitude=10.74609&current=apparent_temperature&wind_speed_unit=ms"

    apparent = requests.get(url)

    if apparent.status_code == 200:
        data = apparent.json()
        #print(json.dumps(data, indent=4))
        feelslike = data["current"]["apparent_temperature"]
        print("The temperature feels like:", feelslike, "°C")
    else:
        print("Error: Could not fetch data, recieved status code: ", apparent.status_code)

if __name__ == "__main__":
    main()
    