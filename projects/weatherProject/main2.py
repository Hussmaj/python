##Weather extracting
import requests
import json

def main():
    print("Welcome to weather app")
    getTemp()
    getHumidity()
    getApparentTemp()
    getWindSpeed()
    getWindDirection()

def getData():
    url = "https://api.open-meteo.com/v1/forecast?latitude=59.91273&longitude=10.74609&current=apparent_temperature,temperature_2m,wind_speed_10m,wind_direction_10m,relative_humidity_2m&wind_speed_unit=ms"
    data = requests.get(url)
    dataDict = data.json()

    if data.status_code == 200:
        return dataDict
    else:
        print("Error: Recieved status code: ", data.status_code)
        return None

def getTemp():
        dataDict = getData()
        if dataDict is not None:
            temperature = dataDict["current"]["temperature_2m"]
            print("The temperature in Oslo is:", temperature, "°C")

def getHumidity():
        dataDict = getData()
        if dataDict is not None:
            humidity = dataDict["current"]["relative_humidity_2m"]
            print("The humidity level in Oslo is:", humidity, "%")
          
def getWindSpeed():
        dataDict = getData()
        if dataDict is not None:
            windSpeed = dataDict["current"]["wind_speed_10m"]
            print("The wind speed in Oslo is:", windSpeed, "m/s")


def getWindDirection():
        dataDict = getData()
        if dataDict is not None:
            windDirection = dataDict["current"]["wind_direction_10m"]
            windDirectionConverter(windDirection)
            
def windDirectionConverter(n):
    #Lists teller fra 0
    directions = ["N", "NØ", "Ø", "SØ", "S", "SV", "V", "NV"]
    index = round(n / 45) % 8
    print("The wind is blowing from:", directions[index])

def getApparentTemp():
        dataDict = getData()
        if dataDict is not None:
            feelslike = dataDict["current"]["apparent_temperature"]
            print("The temperature feels like:", feelslike, "°C")

if __name__ == "__main__":
    main()