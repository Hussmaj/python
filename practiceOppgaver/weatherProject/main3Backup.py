##Weather extracting
import requests
from urllib.parse import parse_qs, urlencode,  urlsplit, urlparse
import json

def main():
    print("Welcome to weather app")
    dataDict = getDataCoordinates()

    if dataDict is not None:
        lat, lon, name = getLatandLong(dataDict)
        dataWeather = getDataWeatherLonLat(lat, lon)
        getTemp(dataWeather, name)

def getDataCoordinates():
    name = input("What city do you live in?: ").lower()
    newparsedURL = getNewUrlCity(name)
    if newparsedURL is not None:
        data = requests.get(newparsedURL)
        dataDict = data.json()

        if data.status_code == 200:
            return dataDict
        else:
            print("Error: Recieved status code: ", data.status_code)
            return None

def getNewUrlCity(n):
    url = "https://geocoding-api.open-meteo.com/v1/search?name=oslo&count=10&language=en&format=json"
    urlquery = urlparse(url)
    params = parse_qs(urlquery.query)
    
    params['name'] = n

    newParsed = urlquery._replace(query=urlencode(params, doseq=True))
    newUrl = newParsed.geturl()
    return newUrl

def getLatandLong(dataDict):
        
    resultat = dataDict["results"]
    latitude = resultat[0]["latitude"]
    longitude = resultat[0]["longitude"]
    name = resultat[0]["name"]
    print("The latitude is", latitude)
    print("The longitude is", longitude)
    print("Name:", name)

    return latitude, longitude, name

#Funksjoner for henting av værdata
def getTemp(dataWeather, cityName):
    temperature = dataWeather["current"]["temperature_2m"]
    print(f"The temperature in {cityName} is: {temperature} °C")

#
def getDataWeatherLonLat(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast?latitude=59.91273&longitude=10.74609&current=apparent_temperature,temperature_2m,wind_speed_10m,wind_direction_10m,relative_humidity_2m&wind_speed_unit=ms"
    
    urlquery = urlparse(url)
    params = parse_qs(urlquery.query)
        
    params['latitude']= latitude
    params['longitude'] = longitude

    newParsed = urlquery._replace(query=urlencode(params, doseq=True))
    newUrl = newParsed.geturl()

    data = requests.get(newUrl)
    dataDict = data.json()

    print(json.dumps(dataDict, indent=4))

    return dataDict
    
if __name__ == "__main__":
    main()