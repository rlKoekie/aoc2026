import sys
import z3

with open("input.txt", "r") as f:
    inputtext = f.read()

# DEFEAT! 
# I had to look up how to use the z3 solver
# turns out it is not so hard.

solver = z3.Solver()

points = {}
# pn = pointname
def mkpoint(pn):
	if pn not in points:
		points[pn] = (z3.Real(f"{pn}_x"), z3.Real(f"{pn}_y"))

print("parsing input")
for line in inputtext.splitlines():
	pn,rest = line.split(' is ')
	if "is at" in line:
		pn,rest = line.split(' is at ')
		coords=rest.split(',')
		x = int(coords[0])
		y = int(coords[1])
		mkpoint(pn)
		solver.add(points[pn][0] == x)
		solver.add(points[pn][1] == y)
	elif "from" in line:
		coordstxt,rest = rest.split(' from ')
		coords=coordstxt.split(',')
		dx = int(coords[0])
		dy = int(coords[1])
		pn2 = rest
		mkpoint(pn)
		mkpoint(pn2)
		solver.add(points[pn2][0] + dx == points[pn][0])
		solver.add(points[pn2][1] + dy == points[pn][1])
	elif "is between" in line:
		pn,rest = line.split(' is between ')
		pn2,pn3 = rest.split(' and ')
		mkpoint(pn)
		mkpoint(pn2)
		mkpoint(pn3)
		solver.add(points[pn2][0] + points[pn3][0] == 2* points[pn][0])
		solver.add(points[pn2][1] + points[pn3][1] == 2* points[pn][1])
	else:
		print("whoops, we do not understand %s" %(line))
		assert False

print("running the solver")
solver.check() == z3.sat
model = solver.model()


print("Shovel sits at %s,%s" %(model[points["SHOVEL"][0]], model[points["SHOVEL"][1]]))

print("X sits at %s,%s" %(model[points["X"][0]], model[points["X"][1]]))