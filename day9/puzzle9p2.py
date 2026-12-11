with open("input.txt", "r") as f:
	inputtext = f.read()

example1="""...#..
......
F...F.
L..7..
......
...#.."""

example1check="""F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ"""

example2 ="""..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

printtime={
	"|" : 2,
	"-" : 3,
	"F" : 5,
	"7" : 7,
	"L" : 11,
	"J" : 13,
	"." : 0,
	"#" : 0,
}

class Point(object):
	"""docstring for Point"""
	def __init__(self, c):
		super(Point, self).__init__()
		self.c = c
		self.setcons(c)
	def setc(self,c):
		self.c = c
		self.setcons(c)
	def setcons(self,c):
		# There must be more elegant ways of doing this, but this should just work
		# I am now starting to realize that connecting means blocking on the inverse
		if c == "|":
			self.cl = False # connects left
			self.cr = False # connects right
			self.ct = True # connects top
			self.cb = True # connects bottom
			self.bl = True # blocks left
			self.br = True # blocks right
			self.bt = False # blocks top
			self.bb = False # blocks bottom									
		elif c == "-":
			self.cl = True # connects left
			self.cr = True # connects right
			self.ct = False # connects top
			self.cb = False # connects bottom
			self.bl = False # blocks left
			self.br = False # blocks right
			self.bt = True # blocks top
			self.bb = True # blocks bottom									
		elif c == "F":
			self.cl = False # connects left
			self.cr = True # connects right
			self.ct = False # connects top
			self.cb = True # connects bottom
			self.bl = True # blocks left
			self.br = False # blocks right
			self.bt = True # blocks top
			self.bb = False # blocks bottom									
		elif c == "7":
			self.cl = True # connects left
			self.cr = False # connects right
			self.ct = False # connects top
			self.cb = True # connects bottom
			self.bl = False # blocks left
			self.br = True # blocks right
			self.bt = True # blocks top
			self.bb = False # blocks bottom									
		elif c == "L":
			self.cl = False # connects left
			self.cr = True # connects right
			self.ct = True # connects top
			self.cb = False # connects bottom
			self.bl = True # blocks left
			self.br = False # blocks right
			self.bt = False # blocks top
			self.bb = True # blocks bottom									
		elif c == "J":
			self.cl = True # connects left
			self.cr = False # connects right
			self.ct = True # connects top
			self.cb = False # connects bottom
			self.bl = False # blocks left
			self.br = True # blocks right
			self.bt = False # blocks top
			self.bb = True # blocks bottom									
		elif c == "#": 
			self.cl = False # connects left
			self.cr = False # connects right
			self.ct = False # connects top
			self.cb = False # connects bottom
			self.bl = True # blocks left
			self.br = True # blocks right
			self.bt = True # blocks top
			self.bb = True # blocks bottom									
		else: # we have a dot
			self.cl = False # connects left
			self.cr = False # connects right
			self.ct = False # connects top
			self.cb = False # connects bottom
			self.bl = False # blocks left
			self.br = False # blocks right
			self.bt = False # blocks top
			self.bb = False # blocks bottom
	def __repr__(self):
		return "%s" %(self.c)

# time is money
def printcost(mygrid):
	total = 0
	for y in range(len(mygrid)):
		row = mygrid[y]
		for x in range(len(row)):
			point = row[x]
			multiplier = (y) + 1000*(x-1)
			cost = printtime[str(point)] * multiplier
			# print(x,y,cost)
			total += cost
	return total


def itergrid(mygrid):
	# our mygrid is lined with a nice # edge!
	for y in range(1,len(mygrid)-1):
		row = mygrid[y]
		for x in range(1,len(row)-1):
			point = row[x]
			if str(point) != '.':
				continue
			# no need to worry about edges now :-)
			pl = mygrid[y][x-1]
			pr = mygrid[y][x+1]
			pt = mygrid[y-1][x]
			pb = mygrid[y+1][x]
			# we have 2x6 cases that would define a point (2x block around it, or 2x con around it. only 1x block and 1x con is not defining)
			# if we would need to speed this up, we would count the dots around us. If we have 3 or more dots, we are unknown
			if   pl.br and pr.bl:
				mygrid[y][x].setc('|')
			elif pt.cb and pb.ct:
				mygrid[y][x].setc('|')
			elif pt.bb and pb.bt:
				mygrid[y][x].setc('-')
			elif pr.cl and pl.cr:
				mygrid[y][x].setc('-')
			elif pt.bb and pl.br:
				mygrid[y][x].setc('F')
			elif pr.cl and pb.ct:
				mygrid[y][x].setc('F')
			elif pr.bl and pt.bb:
				mygrid[y][x].setc('7')
			elif pb.ct and pl.cr:
				mygrid[y][x].setc('7')
			elif pb.bt and pl.br:
				mygrid[y][x].setc('L')
			elif pr.cl and pt.cb:
				mygrid[y][x].setc('L')
			elif pr.bl and pb.bt:
				mygrid[y][x].setc('J')
			elif pl.cr and pt.cb:
				mygrid[y][x].setc('J')
	return mygrid

def itergridnoloops(mygrid, maxlooplength=50):
	# try to fill the grid by avoiding local loops
	# our grid is lined with a nice # edge!
	for y in range(1,len(mygrid)-1):
		row = mygrid[y]
		for x in range(1,len(row)-1):
			point = row[x]
			if str(point) != '.':
				continue
			mygrid = tryfindnoloop(mygrid, [x,y], maxlooplength)
	return mygrid



def prgr(mygrid):
	print(gridtostr(mygrid))

def gridtostr(mygrid):
	lines = []
	for row in mygrid[1:-1]:
		lines.append("".join([str(point) for point in row[1:-1]]))
	return "\n".join(lines)

def parseinput(theinput):
	# parse the input into a grid
	mygrid = []
	inputlines = theinput.splitlines()
	# start with a dummy line of #, that way we can stop caring about edge logic
	mygrid.append([Point("#") for i in range(len(inputlines[0])+2)])
	for line in inputlines:
		gridline = []
		gridline.append(Point("#"))
		for char in line:
			gridline.append(Point(char))
		mygrid.append(gridline)
		gridline.append(Point("#"))
	mygrid.append([Point("#") for i in range(len(inputlines[0])+2)])
	return mygrid

def fillingrid(mygrid):
	oldcost = 0
	while True:
		newcost = printcost(mygrid)
		if newcost == oldcost:
			break
		# print()
		# prgr(mygrid)
		# print(newcost)
		oldcost = newcost
		mygrid = itergrid(mygrid)
	return mygrid

def fillingridnoloops(mygrid, maxlooplength=50):
	oldcost = 0
	while True:
		newcost = printcost(mygrid)
		if newcost == oldcost:
			break
		print()
		prgr(mygrid)
		print(newcost)
		oldcost = newcost
		mygrid = itergridnoloops(mygrid, maxlooplength)
	return mygrid

def smarterfillingrid(mygrid):
	oldcost = 0
	while True:
		newcost = printcost(mygrid)
		if newcost == oldcost:
			break
		# print()
		# prgr(mygrid)
		# print(newcost)
		oldcost = newcost
		mygrid = smarterfill(mygrid)
		mygrid = itergrid(mygrid)
	return mygrid

def validategrid(mygrid):
	# check if we have illegal traces
	wegood = True
	for y in range(1,len(mygrid)-1):
		row = mygrid[y]
		for x in range(1,len(row)-1):
			wegood = validatepoint(mygrid,[x,y])
			if not wegood:
				return wegood
	return wegood

def validatepoint(mygrid, coords):
	# this should check if there is a direct conflict for coords x,y
	x = coords[0]
	y = coords[1]
	point = mygrid[y][x]
	pointstr = str(point)
	wegood = True
	if pointstr == '.' or pointstr == '#':
		# no trace, no check
		return wegood
	pl = mygrid[y][x-1]
	pr = mygrid[y][x+1]
	pt = mygrid[y-1][x]
	pb = mygrid[y+1][x]
	# for each trace type, check if we do something illegal
	# print("checking %s on %i,%i" %(pointstr,x,y))
	if pointstr == "|":
		if pl.cr or pr.cl or pt.bb or pb.bt:
			wegood = False
	elif pointstr == "-":
		if pl.br or pr.bl or pt.cb or pb.ct:
			wegood = False
	elif pointstr == "F":
		if pl.cr or pr.bl or pt.cb or pb.bt:
			wegood = False
	elif pointstr == "7":
		if pl.br or pr.cl or pt.cb or pb.bt:
			wegood = False
	elif pointstr == "L":
		if pl.cr or pr.bl or pt.bb or pb.ct:
			wegood = False
	elif pointstr == "J":
		if pl.br or pr.cl or pt.bb or pb.ct:
			wegood = False
	# print("validatepoint: ", wegood)
	return wegood



def validatetrace(mygrid):
	# check if we have a single closed loop
	mycoords=[2,1] # x,y
	laststep=[1,0] # we came from 0,0
	tracelength = 1
	while mycoords != [1,1]:
		tracelength += 1
		mycoords, laststep = takestep(mygrid, mycoords, laststep)
	print(tracelength)
	gridstr = gridtostr(mygrid)
	ntraces=len(gridstr) - gridstr.count('#') - gridstr.count('\n')
	if tracelength<ntraces:
		return False
	return True

def takestep(mygrid, mycoords, laststep):
	point = mygrid[mycoords[1]][mycoords[0]]
	pointstr = str(point)
	# print("laststep: %s, now walking over %s on %s" %(laststep, pointstr,mycoords))
	# it is getting late, we could do this with a bit of math or just a dumb set of if/elifs. Guess what:
	illegalmove = False
	if pointstr == "|":
		if laststep[1] == 1:
			# we came from up, going down
			step = [0,1]
		elif laststep[1] == -1:
			# we came from down, going up
			step = [0,-1]
		else:
			illegalmove = True
	elif pointstr == "-":
		if laststep[0] == 1:
			# we came from left, going right
			step = [1,0]
		elif laststep[0] == -1:
			# we came from right, going left
			step = [-1,0]
		else:
			illegalmove = True
	elif pointstr == "F":
		if laststep[0] == -1:
			# we came from right, going down
			step = [0,1]
		elif laststep[1] == -1:
			# we came from down, going right
			step = [1,0]
		else:
			illegalmove = True
	elif pointstr == "7":
		if laststep[0] == 1:
			# we came from left, going down
			step = [0,1]
		elif laststep[1] == -1:
			# we came from down, going left
			step = [-1,0]
		else:
			illegalmove = True
	elif pointstr == "L":
		if laststep[0] == -1:
			# we came from right, going up
			step = [0,-1]
		elif laststep[1] == 1:
			# we came from up, going right
			step = [1,0]
		else:
			illegalmove = True
	elif pointstr == "J":
		if laststep[0] == 1:
			# we came from left, going up
			step = [0,-1]
		elif laststep[1] == 1:
			# we came from up, going left
			step = [-1,0]
		else:
			illegalmove = True
	else:
		print("whoops, not a trace: %s at %s"%(pointstr, mycoords))
		assert False
	if illegalmove:
			prgr(mygrid)
			print("illegal move %s into this point %s at %s" %(laststep, pointstr, mycoords))
			assert False
	# take a step
	mycoords[0] +=step[0]
	mycoords[1] +=step[1]
	return mycoords, step

def gridcomplete(mygrid):
	for y in range(1,len(mygrid)-1):
		row = mygrid[y]
		for x in range(1,len(row)-1):
			point = row[x]
			pointstr = str(point)
			if pointstr == '.':
				return False
	return True

def smarterfill(grid):
	# See if we can do some smarter fills
	for y in range(1,len(grid)-1):
		row = grid[y]
		for x in range(1,len(row)-1):
			p = row[x]
			pointstr = str(p)
			if pointstr != '.':
				continue
			pl = grid[y][x-1]
			pr = grid[y][x+1]
			pt = grid[y-1][x]
			pb = grid[y+1][x]
			ptl = grid[y-1][x-1]
			ptr = grid[y-1][x+1]
			pbl = grid[y+1][x-1]
			pbr = grid[y+1][x+1]
			changed = False
			if   pl.cr and pl.cb and pbl.ct and pbl.cr and pt.bb:
				p.setc('-')
				changed = True
			elif pl.cr and pl.ct and ptl.cb and ptl.cr and pb.bt:
				p.setc('-')
				changed = True
			elif pr.cl and pr.cb and pbr.ct and pbr.cl and pt.bb:
				p.setc('-')
				changed = True
			elif pr.cl and pr.ct and ptr.cb and ptr.cl and pb.bt:
				p.setc('-')
				changed = True
				# blub
			elif pt.cb and pt.cr and ptr.cl and ptr.cb and pl.br:
				p.setc('|')
				changed = True
			elif pt.cb and pt.cl and ptl.cr and ptl.cb and pr.bl:
				p.setc('|')
				changed = True
			elif pb.ct and pb.cr and pbr.cl and pbr.ct and pl.br:
				p.setc('|')
				changed = True
			elif pb.ct and pb.cl and pbl.cr and pbl.ct and pr.bl:
				p.setc('|')
				changed = True
			if changed:
				print("smarterfill %i,%i"%(x,y))
				return grid
	return grid

def walktonextdot(mygrid, startcoords, startstep):
	# follow a trace until we encounter the next dot
	pointstr = str(mygrid[startcoords[1]][startcoords[0]])
	coords = startcoords.copy()
	step = startstep
	stepstaken = 0
	while pointstr != '.':
		coords, startstep = takestep(mygrid, coords, step)
		stepstaken += 1
		if coords == startcoords:
			print("walking in circles!")
			assert False
	return coords, step, stepstaken

def checkifloop(mygrid, startcoords, maxlength):
	# check if we have a small-ish loop at startcoords
	startpointstr = str(mygrid[startcoords[1]][startcoords[0]])
	coords = startcoords.copy()
	if startpointstr in "-7J":
		# step in from left
		startstep = [1,0]
	elif startpointstr in "|L":
		# step in from top
		startstep = [0,1]
	elif startpointstr in "F":
		# step in from right
		startstep = [-1,0]
	else:
		print("ERROR: checking loop on %s at %s" %(startpointstr, startcoords))
		assert False
	step = startstep.copy()
	stepstaken = 0
	while stepstaken < maxlength:
		coords, step = takestep(mygrid, coords, step)
		stepstaken += 1
		if coords == startcoords:
			# print("loop detected for %s at %s" %(startpointstr, startcoords))
			return True
		if str(mygrid[coords[1]][coords[0]]) == '.':
			# print("no loop detected for %s at %s" %(startpointstr, startcoords))
			# open end, no loop
			return False
	# too many steps to find a loop
	# print("no loop detected for %s at %s, too many steps" %(startpointstr, startcoords))
	return False


def tryfindnoloop(mygrid, coords, maxlength):
	# check if we can find a non-looping solution
	gridbackup = gridtostr(mygrid)
	testgrid = parseinput(gridbackup)
	tracetypes="|-F7LJ"
	x = coords[0]
	y = coords[1]
	noloop = []
	for i in range(6):
		point = testgrid[y][x]
		myguess = tracetypes[i]
		# print("loopfinder: guesing %s on %i,%i" %(myguess,x,y))
		testgrid[y][x].setc(myguess)
		if not validatepoint(testgrid, [x, y]):
			# at this point we can re=try without restoring from backup
			# print("invalid guess")
			continue
		# print("valid guess")			
		# so we have a local valid, fill it up
		testgrid = fillingrid(testgrid)
		if not validategrid(testgrid):
			# print("invalid guess after fillin")
			testgrid = parseinput(gridbackup)
			continue
		if not checkifloop(testgrid, [x, y], maxlength):
			# try to find a loop. if no loop: store the guess
			noloop.append(myguess)
		if i < 5:
			# reset, do not bother after the last
			testgrid = parseinput(gridbackup)
	# print("noloop options: %s" %(noloop))
	if len(noloop) == 1:
		# we have only one valid option, return it
		print("found a single noloop option at %s" %(coords))
		testgrid = parseinput(gridbackup)
		testgrid[y][x].setc(noloop[0])
		testgrid = fillingrid(testgrid)
		mygrid = testgrid
	return mygrid

# def tracefillgrid(mygrid, startcoords, startstep, tracelength, totaltracelength=None):
# 	#invalid grid: poop out
# 	# complete grid: return grid
# 	# walk trace from startcoords & startstep.
# 	# if we return at startcoords:
# 	# 	we did a loop, check tracelength. if too short: crash out. else: return grid
# 	if totaltracelength == None:
# 		gridstr = gridtostr(mygrid)
# 		totaltracelength=len(gridstr) - gridstr.count('#') - gridstr.count('\n')

# 	# if the grid we get is no good, poop out
# 	assert validategrid(mygrid)
# 	if gridcomplete(mygrid):
# 		# I do not think we should need to do this, but lets make sure
# 		assert validatetrace(mygrid)
# 		return mygrid

# 	coords = [0,0]
# 	while tracelength < totaltracelength:
# 		# walk the trace to the first dot.
# 		print(totaltracelength, tracelength)
# 		coords, step, stepstaken = walktonextdot(mygrid, startcoords, startstep)
# 		# this is where we need to create a string backup, guess the point (validate, fill, etc), and then recursive call myself again
# 		gridbackup = gridtostr(mygrid)
# 		tracetypes="|-F7LJ"
# 		x = coords[0]
# 		y = coords[1]
# 		for i in range(6):
# 			point = mygrid[y][x]
# 			myguess = tracetypes[i]
# 			print("guesing %s on %i,%i" %(myguess,x,y))
# 			mygrid[y][x].setc(myguess)
# 			if not validatepoint(mygrid, coords):
# 				continue
# 			try:
# 				# now we can attempt a fill and proceed
# 				# prgr(guessedgrid)
# 			# 	assert validatepoint(guessedgrid, [x,y])
# 			# 	# point guess is local valid. fill as much as possible and validate full grid
# 			# 	guessedgrid = smarterfillingrid(guessedgrid)
# 			# 	# check if we are still ok on the grid so far
# 			# 	assert validategrid(guessedgrid)
# 			# 	# try to complete the rest of the grid
# 			# 	guessedgrid = guessgrid(guessedgrid)
# 			# except:
# 			# 	# bad guess, restore grid and next guess
# 			# 	continue
# 			# else:
# 			# 	#  we should end up here as soon as the grid is full
# 			# 	return guessedgrid
# 	return mygrid


import sys

print("example1:")
grid = parseinput(example1)
grid = fillingrid(grid)
prgr(grid)
print(printcost(grid))
if validategrid(grid): print("valid grid!")
if gridcomplete(grid):
	print("grid complete!")
else:
	print("grid incomplete...")
# grid = smarterfillingrid(grid)
gridstr=gridtostr(grid)
ntraces=len(gridstr) - gridstr.count('#') - gridstr.count('\n')

grid = fillingridnoloops(grid, ntraces-2)

print()
prgr(grid)
pc = printcost(grid)
print(pc)
assert pc == 662985


print()
print("example2:")
grid = parseinput(example2)
grid = fillingrid(grid)
prgr(grid)
print(printcost(grid))
if validategrid(grid): print("valid grid!")
if gridcomplete(grid):
	print("grid complete!")
else:
	print("grid incomplete...")
gridstr=gridtostr(grid)
ntraces=len(gridstr) - gridstr.count('#') - gridstr.count('\n')

grid = fillingridnoloops(grid, ntraces-2)
prgr(grid)
pc = printcost(grid)
print(pc)
assert pc == 2663193


# sys.exit()

print()
print("puzzle input:")
grid = parseinput(inputtext)
grid = fillingrid(grid)
prgr(grid)
print(printcost(grid))
if validategrid(grid): print("valid grid!")
if gridcomplete(grid):
	print("grid complete!")
else:
	print("grid incomplete...")
gridstr=gridtostr(grid)
ntraces=len(gridstr) - gridstr.count('#') - gridstr.count('\n')

grid = fillingridnoloops(grid, 500)

print("one more search")
grid = fillingridnoloops(grid, ntraces-2)

prgr(grid)
pc = printcost(grid)
print(pc)

if gridcomplete(grid):
	print("grid complete!")
else:
	print("grid incomplete...")
	assert validategrid(grid)

sys.exit()
