def celsius_to_fahrenheit(celsius):
    return (celsius * 1.8) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) / 1.8

c = 37
f = 100

print(f"{c}°C = {celsius_to_fahrenheit(c)}°F")
print(f"{f}°F = {fahrenheit_to_celsius(f)}°C")