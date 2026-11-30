justice_league = [
    "Superman",
    "Batman",
    "Wonder Woman",
    "Flash",
    "Aquaman",
    "Green Lantern"
    ]
print("Justice League:", justice_league)
print("Total Members:", len(justice_league))# Question 2
justice_league.append("Batgirl")
justice_league.append("Nightwing")
print("Updated Justice League:", justice_league)# Question 3

justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")

print("Updated List:", justice_league)# Question 4

justice_league.sort()

print("Sorted Justice League:", justice_league)
