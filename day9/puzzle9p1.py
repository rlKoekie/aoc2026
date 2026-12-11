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


import sys

print("example1:")
grid = parseinput(example1)
grid = fillingrid(grid)
prgr(grid)
pc = printcost(grid)
print(pc)
assert pc == 290521

print()
print("example2:")
grid = parseinput(example2)
grid = fillingrid(grid)
prgr(grid)
pc = printcost(grid)
print(pc)
assert pc == 1853455

print()
print("puzzle input:")
grid = parseinput(inputtext)
grid = fillingrid(grid)
prgr(grid)
pc = printcost(grid)
print(pc)
assert pc == 8032178477
