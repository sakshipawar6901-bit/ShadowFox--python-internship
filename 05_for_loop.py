
import random

count_6 = 0
count_1 = 0
consecutive_6 = 0
previous = 0

for i in range(20):
    dice = random.randint(1, 6)

    print("Roll", i + 1, ":", dice)

    if dice == 6:
        count_6 += 1

    if dice == 1:
        count_1 += 1

    if dice == 6 and previous == 6:
        consecutive_6 += 1

    previous = dice

print("Total 6:", count_6)
print("Total 1:", count_1)
print("Consecutive 6:", consecutive_6)
