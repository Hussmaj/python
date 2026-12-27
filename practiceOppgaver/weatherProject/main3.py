import requests
from urllib.parse import parse_qs, urlencode, urlparse
import json

TIMEOUT_SECONDS = 5

def main():
    print("Welcome to weather app")
    dataDict = getCoordinates()

    if dataDict is not None:
        cityData = getLatandLong(dataDict)

        if cityData is not None:
            lat, lon, name = cityData
            weatherData = getWeatherData(lat, lon)
            if weatherData is not None:
                getTemp(weatherData, name)
                getApparentTemp(weatherData)
                getHumidity(weatherData)
                getWindSpeed(weatherData)
                getWindDirection(weatherData)

#Henter ut alle treff for byen som ble etterspurt av brukeren.
def getCoordinates():
    name = input("What city do you live in?: ").lower().strip()  
    newUrl = getNewUrlCity(name) #Lagrer den nye lagde URL'en i variablen newUrl
    try:
        data = requests.get(newUrl, timeout=TIMEOUT_SECONDS)   
        data.raise_for_status()
        dataDict = data.json()
        return dataDict
    except requests.exceptions.HTTPError as e:
        print("HTTP error occurred:", e)
    except requests.exceptions.Timeout as e:
        print("Timeout error occurred:", e)
    except requests.exceptions.ConnectionError as e:
        print("Connection error occurred:", e)
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
                    
    return None

#Lager ny URL, med navnet til byen brukeren spør etter
def getNewUrlCity(n):
    url = "https://geocoding-api.open-meteo.com/v1/search?name=oslo&count=10&language=en&format=json"
    parsed = urlparse(url)
    params = parse_qs(parsed.query)
    
    params['name'] = n

    newParsed = parsed._replace(query=urlencode(params, doseq=True))
    newUrl = newParsed.geturl()
    return newUrl

#Denne skal hente ut informasjon for den spesifikke byen brukeren har etterspurt, og returnerer verdiene lat, lon og name 
def getLatandLong(dataDict):

    resultat = dataDict.get("results")
    if not resultat:
        print("Fant ikke byen")
        return None
    
    latitude = resultat[0]["latitude"]
    longitude = resultat[0]["longitude"]
    name = resultat[0]["name"]

    return latitude, longitude, name

def getTemp(dataWeather, cityName):
    temperature = dataWeather["current"]["temperature_2m"]
    print(f"The temperature in {cityName} is: {temperature} °C")

def getApparentTemp(dataWeather):
    feelslike = dataWeather["current"]["apparent_temperature"]
    print(f"The temperature feels like: {feelslike} °C")

def getHumidity(dataWeather):
    humidity = dataWeather["current"]["relative_humidity_2m"]
    print(f"The humidity level is: {humidity} %")

def getWindSpeed(dataWeather):
    windSpeed = dataWeather["current"]["wind_speed_10m"]
    print(f"The wind speed is: {windSpeed} m/s")

def getWindDirection(dataWeather):
    windDirection = dataWeather["current"]["wind_direction_10m"]
    windDirectionConverter(windDirection)

def windDirectionConverter(n):
    #Lists teller fra 0
    directions = ["N", "NØ", "Ø", "SØ", "S", "SV", "V", "NV"]
    index = round(n / 45) % 8
    #print("The wind is blowing from:", directions[index])
    print(f"The wind is blowing from: {directions[index]}")


#Denne funksjonen tar imot lat og longitude som ble hentet ut med funksjonen getLatandLong() for å sette inn verdiene i Url'en som henter ut værdataen.
def getWeatherData(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast?latitude=59.91273&longitude=10.74609&current=apparent_temperature,temperature_2m,wind_speed_10m,wind_direction_10m,relative_humidity_2m&wind_speed_unit=ms"
    
    parsed = urlparse(url)
    params = parse_qs(parsed.query)
        
    params['latitude']= latitude
    params['longitude'] = longitude

    newParsed = parsed._replace(query=urlencode(params, doseq=True))
    newUrl = newParsed.geturl()

    try:
        weatherData = requests.get(newUrl, timeout=TIMEOUT_SECONDS)
        weatherData.raise_for_status()
        weatherDict = weatherData.json()
        return weatherDict
    except requests.exceptions.HTTPError as e:
        print("HTTP error occurred:", e)
    except requests.exceptions.Timeout as e:
        print("Timeout error occurred:", e)
    except requests.exceptions.ConnectionError as e:
        print("Connection error occurred:", e)
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
        
    return None
    
if __name__ == "__main__":
    main()