SVET_SUN=(10**33)*3.86
AU_METERS=149597870700 
svetimost_star=float(input("Введите светимость звезды: "))
def radius_obitaemoi_zone(svetimost_star):
    x=lambda a,b: (a/b)**0.5
    distance_meters=x(svetimost_star,SVET_SUN)*AU_METERS
    return distance_meters
au=radius_obitaemoi_zone(svetimost_star)
meters=radius_obitaemoi_zone(svetimost_star)*AU_METERS
print("Средний радиус обитаемой зоны:", round(au, 5), "а.е.")
print("Средний радиус обитаемой зоны в метрах:", meters, "м")
if __name__ == "__main__":
    radius_obitaemoi_zone(svetimost_star)