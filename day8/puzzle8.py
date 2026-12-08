# Seed: fgncvprw
# Password start: 1529
# Password length: 16

# puzzle input
seed = "fgncvprw"
passstart = 1529
passlength = 16

# example input
# seed = "abcde"
# passstart = 60
# passlength =  8
# example long string, and the one we generated. code works (for part 1): 
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacca


def extendseed(seed, step, length):
	extension = seed[step:step+step+1]
	# flip it around
	extension = extension[::-1]
	# print(extension)
	seed = seed + extension
	# print(seed)
	# print(len(seed))
	if len(seed) < length:
		seed = extendseed(seed, step + 1, length)
	return seed


longseed = extendseed(seed, 0, passstart + passlength)
# print(longseed)
passwd = longseed[passstart-1:passstart+passlength-1]
print(passwd)

# part two input:
# passstart = passstart + 100000000000000
# This is way too long for recursion, or generating the actual string.
# So we need to figure out what character N in the string is, without generating it.
# The length of the seed string is X
# the length after N steps then is: X + fibonacci(Nth)
# and then we need to do some backtracing magic. 


def findmeback(nth):
	slorig = len(seed)
	# if we are searching for something bigger than the seed, start looping
	while nth >= slorig:
		sl = slorig
		# index = 0
		nstep = 1
		while nth >= sl:
			# we need to go hunting. Take a step, this grows sl by nstep
			sl = sl + nstep
			# and the stepsize & index increases by 1
			# we can also replace index with nstep -1
			nstep = nstep + 1
			# index = index + 1
		# so now we know how many steps are needed
		# this started out as thinking about how it worked, but
		# then ended up with trial&error in comparison to the part1 string
		# nth = index - 1 + sl - nth - 1
		# print(nth)
		nth = nstep + sl - nth - 3
	return nth

# for i in range(30):
# 	print(i, findmeback(i))
# 	print()

# don't forget the indexing correction :-)
#for i in range(passstart-1,passstart+passlength-1):
#	print(seed[findmeback(i)])
# we can print that as a single string:
part2orig="".join([seed[findmeback(i)] for i in range(passstart-1,passstart+passlength-1)])
print(part2orig)
# make sure this matches what we found for part 1
assert part2orig == passwd

passstart = passstart + 100000000000000
part2proper="".join([seed[findmeback(i)] for i in range(passstart-1,passstart+passlength-1)])
print("part 2 passwd: ", part2proper)

