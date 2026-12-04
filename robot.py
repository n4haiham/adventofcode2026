

trail = 'roygbv'

with open("robot.txt", "r") as file:
	contents = file.readlines()

total_traveled = 0
for line in contents:
	for character in line:
		print(character)
		if character in trail:
            total_traveled += 1
            print(f"Found {character} in trail, total traveled: {total_traveled}")
		

# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
# sample program: gogvb

