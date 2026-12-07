with open("robot.txt", "r", encoding="utf-8") as file:
	instructions = file.read().strip()
# instructions = "roygbv"
trail = "roygbv" #always the same

trail_pos = 0
total_traveled = 0

for instruction in instructions:
	while instruction != trail[trail_pos]:
		trail_pos = (trail_pos + 1) % len(trail)
		total_traveled += 1
	
	trail_pos = (trail_pos + 1) % len(trail)
	total_traveled += 1
   


print(f"Total traveled: {total_traveled - 1}")

