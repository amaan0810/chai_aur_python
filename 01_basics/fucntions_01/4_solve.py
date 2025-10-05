import math

def area_circumfreence_of_circle(r):
    area=round(2*math.pi*r**2,2)
    circumfrence=round(2*math.pi*r,2)
    return area,circumfrence

area,circum=area_circumfreence_of_circle(5)
print(area,circum)