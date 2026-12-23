s1=float(input("Введите площадь верхнего основания:"))
s2=float(input("Введите площадь нижнего основания:"))
h=float(input("Введите высоту:"))
def pyramid(s1,s2,h):
    x=lambda a,b:(a*b)**0.5 #лямбда с подкоренным выражением
    return (h*(s1+s2+x(s1,s2)))/3 #расчет объема
result=pyramid(s1,s2,h) #вызов функции
print("Обьем усеченной пирамиды:",result)
if __name__ == "__main__":
    pyramid(s1,s2,h) #вызов функции
