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
