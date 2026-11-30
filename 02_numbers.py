def format_number(number, character):
    result = format(number, character)
    return result
answer = format_number(145, 'o')
print("Formatted Number:", answer)
# Question 2
pi = 3.14
radius = 84
area = pi * radius * radius
print("Area of Pond:", area)
# Bonus Question
water_per_square_meter = 1.4
total_water = area * water_per_square_meter
print("Total Water:", int(total_water))
# Question 3
distance = 490
time_minutes = 7
time_seconds = time_minutes * 60
speed = distance / time_seconds
print("Distance:", distance, "meters")
print("Time:", time_seconds, "seconds")
print("Speed:", int(speed), "m/s")
