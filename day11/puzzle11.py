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

# so this one was really easy, or I am getting better at this. No typos and all in one shot!