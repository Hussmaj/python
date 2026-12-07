##Weather extracting
import requests
import json

def main():
    print("Welcome to weather app")

    dataDict = getData()

    if dataDict is not None:
        getTemp(dataDict)
        getHumidity(dataDict)
        getApparentTemp(dataDict)
        getWindSpeed(dataDict)
        getWindDirection(dataDict)

def getData():
    url = "https://api.open-meteo.com/v1/forecast?latitude=59.91273&longitude=10.74609&current=apparent_temperature,temperature_2m,wind_speed_10m,wind_direction_10m,relative_humidity_2m&wind_speed_unit=ms"
    data = requests.get(url)
    dataDict = data.json()

    if data.status_code == 200:
        return dataDict
    else:
        print("Error: Recieved status code: ", data.status_code)
        return None

def getTemp(dataDict):
        temperature = dataDict["current"]["temperature_2m"]
        print("The temperature in Oslo is:", temperature, "°C")

def getApparentTemp(dataDict):
        feelslike = dataDict["current"]["apparent_temperature"]
        print("The temperature feels like:", feelslike, "°C")

def getHumidity(dataDict):
        humidity = dataDict["current"]["relative_humidity_2m"]
        print("The humidity level in Oslo is:", humidity, "%")
          
def getWindSpeed(dataDict):
        windSpeed = dataDict["current"]["wind_speed_10m"]
        print("The wind speed in Oslo is:", windSpeed, "m/s")

def getWindDirection(dataDict):
        windDirection = dataDict["current"]["wind_direction_10m"]
        windDirectionConverter(windDirection)
            
def windDirectionConverter(n):
    #Lists teller fra 0
    directions = ["N", "NØ", "Ø", "SØ", "S", "SV", "V", "NV"]
    index = round(n / 45) % 8
    print("The wind is blowing from:", directions[index])


if __name__ == "__main__":
    main()