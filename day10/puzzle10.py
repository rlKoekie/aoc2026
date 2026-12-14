# Micro mouse time baby!
# Floodfill anybody?

with open("example.txt", "r") as f:
	exampletext = f.read()

with open("input.txt", "r") as f:
	inputtext = f.read()

# so a few weird things: 
# - the input shows all robots (@) are isolated from one another by crystals (#)
# - but the text explicitly mentions that robots can not share a path (.) or shelter (S)
#
# hacky things we are going to use:
# the robots per region seem to have equal sized areas
# the areas seem to be square.


def parseinput(inputtext):
	regions = []
	# we make a list of regions
	# each region is a list of areas
	# each area is a 2D array (list of lists) with each position indicated by area[y][x]
	#   this feels dumb, but makes parsing easier (and inner arrays are rows)
	# we line each area with crystals (#), so we do not have to worry about edges.
	# The robots thus seem to all start on 1,1
	# and the shelters seem to be located on N,N (N being the area dimension)
	regionsizes = []
	numrobots = []
	lines = inputtext.splitlines()
	count = 0
	for i in range(len(lines)):
		line = lines[i]
		if "@" in line:
			nrobots = line.count('@')
			numrobots.append(nrobots)
		if len(line) == 0:
			# we have found a region split
			regionheight = count - 2
			regionsizes.append(regionheight)
			# verify things are square
			assert int((len(lines[i-1]) - 1 - nrobots) / nrobots) == regionheight
			count = -1
		count += 1
	print(regionsizes)
	print(numrobots)
	for rid in range(len(regionsizes)):
		rsize = regionsizes[rid]
		nrobots = numrobots[rid]
		region = []
		for j in range(nrobots):
			area = []
			# rsize+2 so we also take the #### line above and below
			for i in range(rsize+2):
				line = lines[rid * 3 + sum(regionsizes[:rid])+ i][(j*(rsize+1)):((j+1)*(rsize+1) +1)]
				# print(line)
				row = []
				for char in line:
					row.append(char)
				area.append(row)
			region.append(area)
			# print()
		regions.append(region)
	return regions

theinput = exampletext
theinput = inputtext
import copy

def Floodfill(area):
	# more elegant versions of this probably exist, but this is my ad-hoc one
	nsteps = 0
	# the robot starts at 1,1 (y,x)
	area[1][1] = '~'
	floodedShelter = False
	while floodedShelter == False:
		newarea = copy.deepcopy(area)
		for y in range(1, len(area) - 1):
			for x in range(1, len(area[1]) - 1):
				if area[y][x] == '.' or area[y][x] == 'S':
					# we have a non-flooded tile, check if we have a flooded neighbour
					if '~' in [area[y-1][x], area[y+1][x], area[y][x-1], area[y][x+1]]:
						# flooded neighbour found, flood this tile
						if area[y][x] == 'S':
							# shelter flooding
							floodedShelter = True
						newarea[y][x] = '~'
				else:
					continue
		nsteps +=1
		area = newarea
	return nsteps


regions = parseinput(theinput)
regioncost = 1
for areas in regions:
	areasteps = 0
	for area in areas:
		nstep = Floodfill(area)
		areasteps += nstep
		print(nstep)
		print(areasteps)
	regioncost = regioncost * areasteps
	print(regioncost)

