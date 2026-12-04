counts = {}

with open("puzzle1.txt", "r") as puzzle_file:
	for line in puzzle_file:
		value = line.strip()
		if value not in counts:
			counts[value] = 0
		counts[value] += 1

for value, count in sorted(counts.items(), key=lambda item: item[1], reverse=False):
	print(value, count)

highest_values = sorted(counts, key=counts.get, reverse=True)[:3]
print(highest_values)
print(int(highest_values[0]) * int(highest_values[1]) * int(highest_values[2]))

lowest_values = sorted(counts, key=counts.get, reverse=False)[:3]
print(lowest_values)
print(int(lowest_values[0]) * int(lowest_values[1]) * int(lowest_values[2]))