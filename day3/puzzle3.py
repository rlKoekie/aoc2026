with open("input.txt", "r") as f:
	inputtext = f.read()
# convert the input to a list of lists, aka a grid
grid=[]
for line in inputtext.split():
	row = []
	for char in line:
		if char == "#":
			row.append(True)
		elif char == ".":
			row.append(False)
		else:
			print("ERROR")
	grid.append(row)
nrows=len(grid)
ncols=len(grid[0])

if nrows!=ncols:
	print("whoops, the number of rows and columns are not the same, your input is not square! Stuff will probably break down!")

nsquares=0
# we loop over all possible square sizes
for size in range(1,nrows+1):
	print("square size:", size)
	# we loop over all possible grid positions for the topleft corner of the square
	for posx in range(0,ncols-size):
		for posy in range(0,nrows-size):
			# print("checking %i,%i" %(posx,posy))
			# check if we find trees on all 4 corners
			if grid[posx][posy]:
				if grid[posx+size][posy]:
					if grid[posx][posy+size]:
						if grid[posx+size][posy+size]:
							print("square of size %i found at %i,%i" %(size, posx,posy))
							nsquares+=1
							# print("nsquares = %i" %(nsquares))

print("total squares found = %i" %(nsquares))

print()
print("starting the second part of the puzzle!")
# same logic as before, but with an extra loop
nsquares=0
for size in range(1,nrows+1):
	print("square size:", size)
	# we loop over all possible rotations. A rotation is nothing more than sliding the topleft tree offset places right, the topright tree offset places down, the bottomleft tree offset places up, the bottomright tree offset places left
	for offset in range(0,size):
		for posx in range(0,ncols-size):
			for posy in range(0,nrows-size):
				# print("checking %i,%i" %(posx,posy))
				if grid[posx+offset][posy]:
					if grid[posx+size][posy+offset]:
						if grid[posx][posy+size-offset]:
							if grid[posx+size-offset][posy+size]:
								print("square of size %i found at %i,%i" %(size, posx,posy))
								print("rotation offset:", offset)
								nsquares+=1
								# print("nsquares = %i" %(nsquares))

print("total squares found = %i" %(nsquares))