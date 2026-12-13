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
# for part two of day 11, we need to run the software with possible input ranges.
# attempting to run things in reverse just produces very large sets of sequential numbers, and the total number of potential inputs blows up as 2^n (with n being the number of conditionals)
# with 86 conditionals in the input, this gives 2^86 => pow(2,87)
# 154742504910672534362390528
# possible inputs, which is obviously way too many. (evaluating 1M per second, would still take about ~5*10^12 YEARS)

# a bunch of comments on how we got here can be found in puzzle11.py and puzzle11p2.py


# We work with ranges. They are defined as:
#(low, high, count), where:
# low = start of the range
# high = end of the range, so the last number in the range is high-1
# count = how many times the values in this range contribute to the end result
# e.g. [1,2,3,4] with value 1 is represented as: (1,5,1)

from math import inf
import sys

with open("input.txt", "r") as f:
	inputtext = f.read()

def splitranges(ranges, cop, cval):
	# put the ranges through the conditional. This should return two lists of ranges:
	#  1 list that matches the conditional
	#  1 list that does not match
	match = []
	nomatch = []
	if cop == None:
		match = ranges
	# split shit
	elif cop == '<':
		for r in ranges:
			if r[1] <= cval:
				# rhigh below conditional value; entire range matches
				match.append(r)
				# print('a',r)
			elif r[0] >= cval:
				# rlow above (or eq) cond. val.; entire range nomatch
				nomatch.append(r)
				# print('b',r)
			else:
				# partial match, split the range
				match.append((r[0], cval, r[2]))
				# print('c',(r[0], cval, r[2]))
				nomatch.append((cval, r[1], r[2]))
				# print('c',(cval, r[1], r[2]))
	elif cop == '>':
		for r in ranges:
			if r[0] > cval:
				# rlow above conditional value; entire range matches
				match.append(r)
				# print('d',r)
			elif r[1] <= cval:
				# rhi below (or eq) cond. val.; entire range nomatch
				nomatch.append(r)
				# print('e',r)
			else:
				# partial match, split the range
				# the +1 comes from matching range start is larger than cval
				match.append((cval + 1, r[1], r[2]))
				# print('f',(cval + 1, r[1], r[2]))
				nomatch.append((r[0], cval + 1, r[2]))
				# print('f',(r[0], cval +1, r[2]))
	return (match, nomatch)

def mergeranges(r1, r2):
	# this is the difficult part, we want to keep things ordered.
	rout = []
	# loop over r1 and r2, manual stepping.
	i = 0 # counter for r1
	j = 0 # counter for r2
	while i < len(r1) and j < len(r2):
		# here we have to do the logics
		r1low, r1hi, r1k = r1[i]
		r2low, r2hi, r2k = r2[j]
		# print('merging r1:', r1low, r1hi, r1k)
		# print('merging r2:', r2low, r2hi, r2k)
		# I am sure a bunch of these options can be combined, but let's not try to be too smart and just write it out
		if r1low == r1hi:
			# this is an empty range, skip it
			i+= 1
		elif r2low == r2hi:
			# empty, skip it
			j+=1
		elif r1hi < r2low:
			# r1 sits entirely below r2, add it to output and go to next r1
			# we could add a special case here to check if these ranges have the same count and are ajoining
			rout.append(r1[i])
			i += 1
		elif r2hi < r1low:
			# r2 sits entirely below r1, add it to output and go to next r2
			# we could add a special case here to check if these ranges have the same count and are ajoining
			rout.append(r2[j])
			j += 1
		elif r1low == r2low and r1hi == r2hi:
			# matching segments, add up the k's
			rout.append((r1low,r1hi,r1k+r2k))
			i += 1
			j += 1
		elif r1low == r2low:
			# partial overlap
			if r1hi < r2hi:
				# r--1--r
				# r---2---r
				rout.append((r1low, r1hi, r1k+r2k))
				i += 1
				# WE NEED TO COMPARE TO THE NEXT PART OF r1 FIRST!
				# so we should replace r2[j] with the remainder, and then continue
				r2[j] = (r1hi, r2hi, r2k)
			elif r2hi < r1hi:
				# r---1---r
				# r--2--r
				rout.append((r2low, r2hi, r1k+r2k))
				j += 1
				# WE NEED TO COMPARE THIS TO THE NEXT PART OF r2 FIRST!
				# so we should replace r1[i] with the remainder, and then continue
				r1[i] = (r2hi, r1hi, r1k)
			else:
				print("whoops1!", r1[i], r2[j])
				assert False
		elif r1low < r2low: # this implies overlap, as no overlap is already handled
			if r1hi < r2hi:
				# r---1---r
				#   r---2---r
				rout.append((r1low, r2low, r1k))
				rout.append((r2low, r1hi, r1k + r2k))
				i += 1
				# WE NEED TO COMPARE THIS TO THE NEXT PART OF r1 FIRST!
				# so we should replace r2[j] with the remainder, and then continue
				r2[j] = (r1hi, r2hi, r2k)
			elif r1hi == r2hi:
				# r---1---r
				#   r--2--r
				rout.append((r1low, r2low, r1k))
				rout.append((r2low, r1hi, r1k + r2k))
				i += 1
				j += 1
			elif r1hi > r2hi:
				# r---1---r
				#   r-2-r
				rout.append((r1low, r2low, r1k))
				rout.append((r2low, r2hi, r1k + r2k))
				j += 1
				# WE NEED TO COMPARE THIS TO THE NEXT PART OF r2 FIRST!
				# so we should replace r1[i] with the remainder, and then continue
				r1[i] = (r2hi, r1hi, r1k)
			else:
				print("whoops2!", r1[i], r2[j])
				assert False
		elif r2low < r1low: # this implies overlap, as no overlap is already handled
			if r2hi < r1hi:
				#   r---1---r
				# r---2---r
				rout.append((r2low, r1low, r2k))
				rout.append((r1low, r2hi, r1k + r2k))
				j += 1
				# WE NEED TO COMPARE THIS TO THE NEXT PART OF r2 FIRST!
				# so we should replace r1[i] with the remainder, and then continue
				r1[i] = (r2hi, r1hi, r1k)
			elif r1hi == r2hi:
				#   r--1--r
				# r---2---r
				rout.append((r2low, r1low, r2k))
				rout.append((r1low, r1hi, r1k + r2k))
				i += 1
				j += 1
			elif r2hi > r1hi:
				#   r-1-r
				# r---2---r
				rout.append((r2low, r1low, r2k))
				rout.append((r1low, r1hi, r1k + r2k))
				i += 1
				# WE NEED TO COMPARE THIS TO THE NEXT PART OF r2 FIRST!
				# so we should replace r1[i] with the remainder, and then continue
				r2[j] = (r1hi, r2hi, r2k)
			else:
				print("whoops3!", r1[i], r2[j])
				assert False
		else:
			print("whoops0!", r1[i], r2[j])
			assert False
	# when we get here, either r1 or r2 (or both) are handled completely. The remainder needs to get appended
	rout = rout + r1[i:] + r2[j:]
	return rout



def parseinput(theinput, startrange):
	# work through the input, line by line.
	# we start with a single range of all integer values; -inf:inf
	# as we are dealing with possible input numbers and conditionals, we need to keep track of their possibility count. so the ranges are defined as:
	# (low, high, count)
	# If we merge ranges we have to do bookkeeping.
	# for each line we:
	# - split the ranges into two lists. Apply the operation to the first list (that matches the conditional)
	#     (no conditional => empty second list)
	# at the end of the line, these two lists have to get merged, making sure we do bookkeeping
	inputlines = theinput.splitlines()
	ranges = [startrange]
	linecount = 0
	for line in inputlines:
		linecount+=1
		p2 = line.split(' = ')[1]
		cop = None
		cvalue = None
		if 'if acc' in p2:
			# we have a conditional
			o,c = p2.split(' if acc ')
			cop, cvalue = c.split(' ')
			cvalue = int(cvalue)
		else:
			o = p2
		# print(ranges, cop, cvalue)
		matchranges, nomatchranges = splitranges(ranges, cop, cvalue)
		# print('matchr:',matchranges)
		# print('nomatchr:',nomatchranges)

		# operation value 1, operator, operation value 2
		ov1,oo,ov2 = o.split(' ')
		moddedranges = []
		if oo == '+':
			for r in matchranges:
				rnew = (r[0]+int(ov2), r[1]+int(ov2), r[2])
				moddedranges.append(rnew)
		elif oo == '-':
			for r in matchranges:
				# as we are doing ranges and subtracting, we need to invert low and high and add 1
				rnew = (int(ov1) +1 -r[1], int(ov1) +1 -r[0], r[2])
				moddedranges.append(rnew)
			moddedranges.reverse()
		# print('moddedr:',moddedranges)
		ranges = mergeranges(moddedranges, nomatchranges)
		print('line: %i' %(linecount))
		print('ranges: %s' %(ranges))
	return ranges



# check our split and merge routines
# testsplit = splitranges([(-5,2,2), (1,5,1), (8,12,3)], '<', 3)
# print(testsplit)
# testmerge = mergeranges(testsplit[0], testsplit[1])
# print(testmerge)


print("part2")
theinput = example
output = parseinput(theinput, (-inf, +inf, 1))
print('outputranges:',output)

possibleoptions = 0
for r in output:
	rlo = r[0]
	rhi = r[1]
	rcount = r[2]
	if rlo <= 2026 and rhi > 2026:
		possibleoptions+=rcount
print(possibleoptions)
assert possibleoptions == 40

theinput = inputtext
output = parseinput(theinput, (-inf, +inf, 1))
print('outputranges:',output)

possibleoptions = 0
for r in output:
	rlo = r[0]
	rhi = r[1]
	rcount = r[2]
	if rlo <= 2026 and rhi > 2026:
		possibleoptions+=rcount
print("Number of possible input values to make 2026:", possibleoptions)

