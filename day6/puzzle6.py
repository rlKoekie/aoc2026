with open("input.txt", "r") as f:
	inputtext = f.read()

# let's go at this again like a simple person!
# we first create a full list of all connections, as the input only shows the connections one-way.

example = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

text = example
text = inputtext

lights = [ [] for x in range(0,3000) ]
# Hey, i remembered the smart way of generating a list!

for line in text.split():
	id1,contxt = line.split('-')
	connections = contxt.split(',')
	id1 = int(id1)
	for id2 in connections:
		# we assume no doubles, but we could be wrong
		id2 = int(id2)
		lights[id1].append(id2)
		lights[id2].append(id1)

# clean things up a bit, we probably do not have 2000 lights. 
# there are most likely 10 build-in and smarter ways of doing this, but hey no google!
lights2 = [[]] # we keep the zero in there to not destroy our indexing
for light in lights:
	if light:
		lights2.append(light)
# for light in lights: print(light)
# haha funny boy! the lights are numbered sequentially, except for the last one which is 2026!
# somewhere I thought this was easier using a dict, but I am a sucker for lists...

from math import sqrt
numlights = len(lights2) - 1
gridsize = sqrt(numlights)
gridsize = int(gridsize)
# prediction: part two will have holes in the lattice, making this all obsolete
# second prediction: this all is probably a piece of cake with numpy...


# the corners should be lights with the fewest connections
# lights2 = sorted(lights2, key=len)
# we cannot sort the list, you dummy, that way we lose our indexing!

# corners should only be connected to two other lights, edges to three:
corners = []
edges = []
for x in range(1,len(lights)):
	if len(lights[x]) == 2:
		corners.append(x)
	elif len(lights[x]) == 3:
		edges.append(x)


print(numlights, gridsize)
print("our corners are:", corners)
print("our edges are:", edges)
# for light in range(1,len(lights)):
# 	print("light %i: %s"%(light, lights[light]))

# we can now fill the whole grid:
grid = [ [] for x in range(gridsize)]
grid[0].append(corners[0])
placed = []
placed.append(corners[0])

# build the first edge
for x in range(1, gridsize):
	# find an edge or corner piece that connects to the previous piece
	connectswith = grid[0][x-1]
	for light in edges+corners:
		if not light in placed:
			if connectswith in lights[light]:
				# we found our piece
				grid[0].append(light)
				placed.append(light)
				break

# build the second edge
for y in range(1, gridsize):
	# find an edge or corner piece that connects to the previous piece
	connectswith = grid[y-1][0]
	for light in edges+corners:
		if not light in placed:
			if connectswith in lights[light]:
				# we found our piece
				grid[y].append(light)
				placed.append(light)
				break


# now we build the rest of the grid. this is different, because now we always look for 2 known connections
for y in range(1, gridsize):
	for x in range(1, gridsize):
		# find an edge or corner piece that connects to the previous piece
		connectswith1 = grid[y-1][x]
		connectswith2 = grid[y][x-1]
		for light in range(1,len(lights)):
			if not light in placed:
				if connectswith1 in lights[light] and connectswith2 in lights[light]:
					# we found our piece
					grid[y].append(light)
					placed.append(light)
					break
		else:
			print("whoops! we did not find a connection for: %i" %(light))


for i in grid: print(i)

# we can find the middle, as we already have gridsize
middle = int(gridsize / 2 )
print("the middle light is: ", grid[middle][middle])

