SVET_SUN=(10**33)*3.86
AU_METERS=149597870700 
svetimost_star=float(input("Введите светимость звезды: "))
def radius_obitaemoi_zone(svetimost_star):
    x=lambda a,b: (a/b)**0.5 #лямбда с подкоренным выражением 
    distance_meters=x(svetimost_star,SVET_SUN)*AU_METERS #расчет по формуле через лямбду
    return distance_meters
au=radius_obitaemoi_zone(svetimost_star) #в астрономических единицах
meters=radius_obitaemoi_zone(svetimost_star) #в метрах
print("Средний радиус обитаемой зоны:", round(au, 5), "а.е.")
print("Средний радиус обитаемой зоны в метрах:", meters, "м")
if __name__ == "__main__":
    radius_obitaemoi_zone(svetimost_star) #вызов функции
