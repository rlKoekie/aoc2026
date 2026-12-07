import sys

example="""A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

with open("input.txt", "r") as f:
	inputtext = f.read()

text = example
text = inputtext

# let's parse that input into a dict.
# make sure we can handle double "is between" and "X,Y from" entries per point
points = {}
for line in text.splitlines():
	point,rest = line.split(' is ')
	if not point in points: points[point] = {"altnames":[]}
	if "is at" in line:
		point,rest = line.split(' is at ')
		coords=rest.split(',')
		x = int(coords[0])
		y = int(coords[1])
		points[point]["coords"] =[x,y]
		# we assume coords to be absolute
	elif "from" in line:
		point,rest = line.split(' is ')
		coordstxt,rest = rest.split(' from ')
		coords=coordstxt.split(',')
		x = int(coords[0])
		y = int(coords[1])
		if not "relto" in points[point]:
			points[point]["relcoords"] = []
			points[point]["relto"] = []
		points[point]["relcoords"].append([x,y])
		points[point]["relto"].append(rest)
	elif "is between" in line:
		point,rest = line.split(' is between ')
		ref1,ref2 = rest.split(' and ')
		if not "inbetween" in points[point]:
			points[point]["inbetween"] = []
		points[point]["inbetween"].append([ref1,ref2])
	else:
		print("whoops, we do not understand %s" %(line))

for point in points: print(point, points[point])

# it is recursion time baby!
def locateme(pn, chain):
	pointname = pn
	print("locating :", pointname)
	if pointname in chain:
		for altname in points[pointname]["altnames"]:
			print("trying alternative name")
			coords = locateme(altname, chain + pointname)
			# chain.append(altname)
			return coords
	print("CHAIN: ", chain)
	if pointname in points and not pointname in chain:
		# we can try a direct search
		point = points[pointname]
		print("direct located point %s - %s" %(pointname, point))
		if "coords" in point:
			# chain.append(pointname)
			return point["coords"]
		else:
			# this is dangerous code, as we can end up in a loop.
			if "relcoords" in point:
				for i in range(len(point["relcoords"])):
					try:
						anchor = locateme(point["relto"][i], chain + [pointname])
						mycoords = [anchor[0] + point["relcoords"][i][0], anchor[1] + point["relcoords"][i][1]]
						# let's save it, we probably do not need to, but while in Rome...
						point["coords"] = mycoords
						point["needs"] = []
						# chain.append(pointname)
						return mycoords
					except:
						pass
			if "inbetween" in point:
				for i in range(len(point["inbetween"])):
					try:
						anchor1 = locateme(point["inbetween"][i][0], chain + [pointname])
						anchor2 = locateme(point["inbetween"][i][1], chain + [pointname])
						mycoords = [int((anchor1[0] + anchor2[0])/2), int((anchor1[1] + anchor2[1])/2)]
						# let's save it, we probably do not need to, but while in Rome...
						point["coords"] = mycoords
						point["needs"] = []
						# chain.append(pointname)
						return mycoords
					except:
						pass
	# This next part was a bad attempt at solving part two of the puzzle with DIY code. It partially works but is incomplete and will not spit out a solution
	# else:
	# 	# Try to find an indirectly defined point!
	# 	reltolist = []
	# 	inbetweenlist = []
	# 	print("indirect search for point %s" %(pointname))
	# 	for pn1 in points:
	# 		p1 = points[pn1]
	# 		if "relto" in p1 and pointname in p1["relto"] and not pn1 in reltolist:
	# 			print("found it relto: %s - %s" %(pn1, p1))
	# 			for i in range(len(p1["relto"])):
	# 				# we are only interested in the one relto that references our current pointname
	# 				if p1["relto"][i] != pointname:
	# 					continue
	# 				try:
	# 					# if we are lucky we can find the point we are relative to
	# 					coords1 = locateme(pn1, chain + [pointname])
	# 					x = coords1[0] - p1["relcoords"][i][0]
	# 					y = coords1[1] - p1["relcoords"][i][1]
	# 					mycoords = [x,y]
	# 					points[pointname] = {"coords":mycoords}
	# 					# chain.append(pointname)
	# 					return mycoords
	# 				except:
	# 					# this is a dead end, do not try again
	# 					# reltolist.append(pn1)
	# 					pass
	# 		if "inbetween" in p1 and not pn1 in inbetweenlist:
	# 		# if "inbetween" in p1 and pointname in p1["inbetween"] and not pn1 in inbetweenlist:
	# 			for i in range(len(p1["inbetween"])):
	# 				# we are only interested in the one inbetween that references our current pointname
	# 				if  pointname not in p1["inbetween"][i]:
	# 					continue
	# 				print("found it inbetween: %s - %s" %(pn1, p1))
	# 				try:
	# 					# We can extrapolate the location, coords 1 is in the middle and might be discoverable, coords2 we can try to look up
	# 					coords1 = locateme(pn1, chain + [pointname])
	# 					if p1["inbetween"][i][0] == pointname:
	# 						coords2 = locateme(p1["inbetween"][i][1], chain + [pointname])
	# 					elif p1["inbetween"][i][1] == pointname:
	# 						coords2 = locateme(p1["inbetween"][i][2], chain + [pointname])
	# 					else:
	# 						print("well this is awkward, we were not supposed to get here")
	# 					diffx = coords2[0] - coords1[0]
	# 					diffy = coords2[1] - coords1[1]
	# 					x = coords1[0] + diffx
	# 					y = coords1[1] + diffx
	# 					mycoords = [x,y]
	# 					points[pointname] = {"coords":mycoords}
	# 					# chain.append(pointname)
	# 					return mycoords
	# 				except:
	# 					# this is a dead end, do not try again
	# 					# inbetweenlist.append(pn1)
	# 					pass
	# print("failed to find something")
	# raise Exception


reltolist = []
inbetweenlist = []

print("shovel is at: %s"%(locateme("SHOVEL", [])))

sys.exit()

# part two below does not work

print("part two")
# sneaky! X is in the input, but not defined directly:
# FKN is between FSWWJM and X

# let's see if those points are defined:
# for point in ["FKN","FSWWJM"]:
# 	print("point %s is at: %s"%(point, locateme(point)))
# nope that fails. I suspect we have some double defined points in the input, aka Point A is in between and also Point A is at
# confirmed, we have many double defined points. Let's modify the parser code with this knowledge
# for point in points: print(point, points[point])

# Ah, there are more tricks here! some points are double defined, e.g.:
# VDQQCG is between PJ and CNNCJN
# VFQVSH is between PJ and CNNCJN
# So we need to fix our parsing to be able to handle 


print("setting some altnames")

for pn1 in points:
	for pn2 in points:
		if pn1 == pn2:
			continue
		p1 = points[pn1]
		p2 = points[pn2]
		if "inbetween" in p1 and "inbetween" in p2:
			for ib1 in p1["inbetween"]:
				for ib2 in p2["inbetween"]:
					if set(ib1) == set(ib2):
						if not pn2 in p1["altnames"]: p1["altnames"].append(pn2)
						if not pn1 in p2["altnames"]: p2["altnames"].append(pn1)
						if "coords" in p2:
							p1["coords"] = p2["coords"]
							print("same inbetween:", pn1, pn2, points[pn1], points[pn2])
		if "coords" in p1 and "coords" in p2:
			if p1["coords"] == p2["coords"]:
				if not pn2 in p1["altnames"]: p1["altnames"].append(pn2)
				if not pn1 in p2["altnames"]: p2["altnames"].append(pn1)
				print("same coords", pn1, pn2, points[pn1], points[pn2])



# print(sys.getrecursionlimit())
# sys.setrecursionlimit(125)
print()
print()
reltolist = []
inbetweenlist = []

try:
	print(locateme("X", []))
except:
	pass

print(points["VDQQCG"])
print(points["VFQVSH"])
# print("inbetweenlist", inbetweenlist)
# print("reltolist", reltolist)