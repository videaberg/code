def celsius_till_fahrenheit(celsius):
    Fahrenheit = celsius * 1.8 + 32
    return Fahrenheit

# anrop
Fahrenheit = celsius_till_fahrenheit(float(input("vad är tempraturen i Celsius just nu? ")))
print(Fahrenheit)