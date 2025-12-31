def km_to_m(km):
    return km * 1000

def m_to_cm(m):
    return m * 100

def cm_to_mm(cm):
    return cm * 10

def ft_to_in(ft):
    return ft * 12

def in_to_cm(inch):
    return inch * 2.54

def distance_converter(distance, conversion_type, conversion_func):
    result = conversion_func(distance)
    print(f"{distance} {conversion_type.split()[0]} = {result} {conversion_type.split()[2]}")

if __name__ == "__main__":
    distance = float(input("Enter distance: "))
    
    distance_converter(distance, "km to m", km_to_m)
    distance_converter(distance, "m to cm", m_to_cm)
    distance_converter(distance, "cm to mm", cm_to_mm)
    distance_converter(distance, "ft to in", ft_to_in)
    distance_converter(distance, "in to cm", in_to_cm)