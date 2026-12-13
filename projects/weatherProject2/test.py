import requests
from urllib.parse import parse_qs, urlencode, urlparse
import json
from functions import getTemp, getApparentTemp, getHumidity, getWindSpeed, getWindDirection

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
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {}

    params['name'] = name
    params['count'] = "10"
    params['language'] = "en"
    params['format'] = "json"

    try:
        data = requests.get(url, params=params, timeout=TIMEOUT_SECONDS)   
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

#Denne funksjonen tar imot lat og longitude som ble hentet ut med funksjonen getLatandLong() for å sette inn verdiene i Url'en som henter ut værdataen.
def getWeatherData(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {}
        
    params['latitude']= latitude
    params['longitude'] = longitude
    params['current'] = "apparent_temperature,temperature_2m,wind_speed_10m,wind_direction_10m,relative_humidity_2m"
    params['wind_speed_unit'] = "ms"

    try:
        weatherData = requests.get(url, params=params, timeout=TIMEOUT_SECONDS)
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