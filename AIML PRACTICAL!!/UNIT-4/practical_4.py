# Weather Prediction

humidity = float(input("Enter humidity: "))
temperature = float(input("Enter temperature: "))

if humidity > 70 and temperature < 25:
    print("Weather: Rainy")

elif humidity < 50 and temperature > 30:
    print("Weather: Sunny")

else:
    print("Weather: Cloudy")

#----------OUTPUT-----------
# Enter humidity: 80
# Enter temperature: 22
# Weather: Rainy