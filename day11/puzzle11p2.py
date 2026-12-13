example="""acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""
#In the above example, running the logistics software on item number 2026 produces a location ID of 3545.

with open("input.txt", "r") as f:
	inputtext = f.read()

def parseinput(theinput, startacc):
	# lets do this the blunt way, directly on the data.
	# we will probably start over for part 2
	# in that case we should parse the input into specific funtions and put those in a list
	inputlines = theinput.splitlines()
	acc = startacc
	for line in inputlines:
		p2 = line.split(' = ')[1]
		if 'if acc' in p2:
			# we have a conditional
			o,c = p2.split(' if acc ')
			cop, value = c.split(' ')
			value = int(value)
			if cop == '<':
				# we should proceed if acc < value, so pass this op otherwise
				if acc >= value:
					continue
			elif cop == '>':
				# yes, we can make this harder to understand by combining these lines
				if acc <= value:
					continue
		else:
			o = p2
		# operation value 1, operator, operation value 2
		ov1,oo,ov2 = o.split(' ')
		if ov1 == 'acc':
			if oo == '+':
				acc = acc + int(ov2)
			elif oo == '-':
				acc = acc - int(ov2)
		elif ov2 == 'acc':
			if oo == '+':
				# order does not matter for plus, but lets not confuse ourselves
				acc = int(ov1) + acc
			elif oo == '-':
				acc = int(ov1) - acc
	return acc

theinput = example
output = parseinput(theinput, 2026)
print(output)
assert output == 3545


theinput = inputtext
output = parseinput(theinput, 2026)
print(output)


# In the above example, there are exactly 40 location IDs which produce item number 2026:

# 412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
# 448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
# 478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507

# So for part 2 we have to run the software backwards.
# every conditional now becomes a fork.
# we can probably do something smart with pop() , so we keep track of where we are in the operations list, and get reverse for free.
# 

def parseinputp2(theinput, startacc):
	# now we do things in reverse
	# and we also need to do the calculations backwards!
	inputlines = theinput.splitlines()
	accs = [startacc]
	while inputlines:
		line = inputlines.pop()
		accs = set(accs)
		print(accs)
		print("possible accs: %s"%(len(accs)))
		print("lines to go: %s" %(len(inputlines)))
		newaccresults = []
		for accresult in accs:
			p2 = line.split(' = ')[1]
			if 'if acc' in p2:
				# we have a conditional
				o,c = p2.split(' if acc ')
				cop, value = c.split(' ')
				value = int(value)
				# if accresult is NOT a match for the conditional, it goes into newaccresults. 
				if cop == '<':
					if accresult >= value:
						newaccresults.append(accresult)
				elif cop == '>':
					if accresult <= value:
						newaccresults.append(accresult)
			else:
				o = p2
			# Now we calculate the path of getting to accresult by executing the operation
			# operation value 1, operator, operation value 2
			# keep in mind that things go in reverse here
			# we know accresult, and are looking for accinput, => rewrites into
			ov1,oo,ov2 = o.split(' ')
			if ov1 == 'acc':
				if oo == '+':
					# acc = acc + ov2
					# means: accresult = accinput + ov2
					# => accinput = accresult - ov2
					accinput = accresult - int(ov2)
				elif oo == '-':
					# acc = acc - ov2
					# means: accresult = accinput - ov2
					# => accinput = accresult + ov2
					accinput = accresult + int(ov2)
			elif ov2 == 'acc':
				if oo == '+':
					# acc = ov1 + acc
					# means: accresult = accinput + ov1
					# => accinput = accresult - ov1
					accinput = accresult - int(ov1)
				elif oo == '-':
					# acc = ov1 - acc
					# means: accresult = ov1 - accinput
					# => accinput = ov1 - accresult
					accinput = int(ov1) - accresult
			# If there was a conditional:
			# 	we need to check if accinput would match the conditional
			# 	if it does not, it is not a valid path to 2026
			if 'if acc' in p2:
				if cop == '<':
					if accinput < value:
						newaccresults.append(accinput)
				elif cop == '>':
					if accinput > value:
						newaccresults.append(accinput)
			else:
				# no conditional, so we just add it
				newaccresults.append(accinput)

		# prep for the next line up, now with possibly more input options
		accs = newaccresults
	return accs

exampleoutput={412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507}
print()
print("part2")
theinput = example
output = parseinputp2(theinput, 2026)
print(output)
print(len(output))
assert set(output) == exampleoutput
assert len(output) == 40

# theinput = inputtext
# output = parseinputp2(theinput, 2026)
# print(output)
# print(len(output))

# So the above works fine for the example, but blows up hopelessly for the full input (go figure)
# we can speed up the code a lot by only parsing once per line
# I doubt this will help, we probably have to be smart and only care about the total number of options instead of calculating each possiblility

def parseinputp2v2(theinput, startacc):
	# now we do things in reverse
	# and we also need to do the calculations backwards!
	inputlines = theinput.splitlines()
	accs = [startacc]
	while inputlines:
		line = inputlines.pop()
		accs = set(accs)
		print(sorted(accs))
		print("possible accs: %s"%(len(accs)))
		print("lines to go: %s" %(len(inputlines)))
		newaccresults = []
		# for accresult in accs:
		p2 = line.split(' = ')[1]
		if 'if acc' in p2:
			# we have a conditional
			o,c = p2.split(' if acc ')
			cop, value = c.split(' ')
			value = int(value)
			# if accresult is NOT a match for the conditional, it goes into newaccresults. 
			if cop == '<':
				for accresult in accs:
					if accresult >= value:
						newaccresults.append(accresult)
			elif cop == '>':
				for accresult in accs:
					if accresult <= value:
						newaccresults.append(accresult)
		else:
			o = p2
			# Now we calculate the path of getting to accresult by executing the operation
			# operation value 1, operator, operation value 2
			# keep in mind that things go in reverse here
			# we know accresult, and are looking for accinput, => rewrites into
		ov1,oo,ov2 = o.split(' ')
		accinputs = []
		if ov1 == 'acc':
			ov2 = int(ov2)
			if oo == '+':
				# acc = acc + ov2
				# means: accresult = accinput + ov2
				# => accinput = accresult - ov2
				for accresult in accs:
					accinput = accresult - ov2
					accinputs.append(accinput)
			elif oo == '-':
				# acc = acc - ov2
				# means: accresult = accinput - ov2
				# => accinput = ov2 - accresult
				for accresult in accs:
					accinput = accresult + ov2
					accinputs.append(accinput)
		elif ov2 == 'acc':
			ov1 = int(ov1)
			if oo == '+':
				# acc = ov1 + acc
				# means: accresult = accinput + ov1
				# => accinput = accresult - ov1
				for accresult in accs:
					accinput = accresult - ov1
					accinputs.append(accinput)
			elif oo == '-':
				# acc = ov1 - acc
				# means: accresult = ov1 - accinput
				# => accinput = ov1 - accresult
				for accresult in accs:
					accinput = ov1 - accresult
					accinputs.append(accinput)
		# If there was a conditional:
		# 	we need to check if accinput would match the conditional
		# 	if it does not, it is not a valid path to 2026
		if 'if acc' in p2:
			if cop == '<':
				for accinput in accinputs:
					if accinput < value:
						newaccresults.append(accinput)
			elif cop == '>':
				for accinput in accinputs:
					if accinput > value:
						newaccresults.append(accinput)
		else:
			# no conditional, so we just add it
			for accinput in accinputs:
				newaccresults.append(accinput)

		# prep for the next line up, now with possibly more input options
		accs = newaccresults
	return accs


print()
print("part2v2")
theinput = example
output = parseinputp2v2(theinput, 2026)
print(output)
print(len(output))
assert set(output) == exampleoutput
assert len(output) == 40

theinput = inputtext
output = parseinputp2v2(theinput, 2026)
# print(output)
print(len(output))

# as expected, speeding it up helps a little bit, but it blows up a lot. Halfway through we are eating 80G RAM.
# other options:
# - try to analyse which ranges of input values get through the conditionals
#   then run each value in these ranges through to see if they reach 2026?
# - or try to build a list of functions for each line in the input, and at every fork run the number through all the functions to see if it reaches anything, or can be dropped directly? I doubt this will help, it still feels too brute-force for this problem

# the ranges thing seems to make sense; we get a LOT of sequential numbers in the first steps.
