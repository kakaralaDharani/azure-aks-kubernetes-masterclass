temp=int(input("Enter the temperature in Celsius: "))
def get_weather(temp):
    if temp>30:
        return "It's hot outside!"
    elif temp<10:
        return "It's cold outside!"
    else:        return "The weather is mild."
print(get_weather(temp))

