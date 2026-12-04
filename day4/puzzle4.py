with open("input.txt", "r") as f:
	inputtext = f.read()

example="""rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

letteroptions="roygvb"

# we can probably think of a smart regex to do this, but lets go oldschool and bruteforce it the silly way. 
# turns out dumb bruteforceing this and explicitly generating every possible string does not scale (go figure :-)
# so instead we check per char using substring with a stepsize and set(), which is much faster

debug=False

total=0
linecount=0
for line in inputtext.split():
# for line in example.split():
	if debug: print("checking %s" %(line))
	# check if we can find a substring. We can use any length substring, and ? is a wildcard. The substring has to be taken from the start and then be repeatable all the way to the end.
	matchfound=False
	for i in range(1,len(line)+1):
		if matchfound: break
		substring=line[0:i]
		substringlen=len(substring)
		for j in range(substringlen):
			# we check per char of the substring, if it would match on the whole string
			jumpslice=line[j::substringlen] # [start:end:stepsize]
			s = set(jumpslice) # get unique chars
			if '?' in s:
				s.remove('?')
				# we do not need to worry about wildcards
			if len(s) > 1:
				# we have more than one char in the set, so no match
				break
		else:
			# we finished the for loop, so we have a match!
			matchfound=True
			if debug: print(substringlen)
			total+=substringlen
			linecount+=1
		

print("total operations needed: %i"%(total))
print("total lines found: %i" %(linecount))

print("part 2")

input2=inputtext.replace('\n','')
total=0
linecount=0
for line in input2.split():
# for line in example.split():
	if debug: print("checking %s" %(line))
	# check if we can find a substring. We can use any length substring, and ? is a wildcard. The substring has to be taken from the start and then be repeatable all the way to the end.
	matchfound=False
	for i in range(1,len(line)+1):
		if matchfound: break
		substring=line[0:i]
		substringlen=len(substring)
		for j in range(substringlen):
			# we check per char of the substring, if it would match on the whole string
			jumpslice=line[j::substringlen] # [start:end:stepsize]
			s = set(jumpslice) # get unique chars
			if '?' in s:
				s.remove('?')
				# we do not need to worry about wildcards
			if len(s) > 1:
				# we have more than one char in the set, so no match
				break
		else:
			# we finished the for loop, so we have a match!
			matchfound=True
			if debug: print(substringlen)
			total+=substringlen
			linecount+=1
		

print("total operations needed: %i"%(total))
print("total lines found: %i" %(linecount))




# This is the first brute-force attempt, generating every teststring explicitly. 
# total=0
# linecount=0
# for line in inputtext.split():
# # for line in example.split():
# 	print("checking %s" %(line))
# 	# check if we can find a substring. We can use any length substring, and ? is a wildcard. The substring has to be taken from the start and then be repeatable all the way to the end.
# 	matchfound=False
# 	for i in range(1,len(line)+1):
# 		if matchfound: break
# 		print(i)
# 		substring=line[0:i]
# 		# account for wildcards:
# 		teststrings=[]
# 		teststrings.append(substring)
# 		for j in range(len(substring)):
# 			if substring[j]=="?":
# 				bufferlist=[]
# 				for k in range(len(teststrings)):
# 					teststring=teststrings.pop()
# 					for char in letteroptions:
# 						newteststring=teststring[0:j] + char + teststring[j+1:]
# 						bufferlist.append(newteststring)
# 				teststrings += bufferlist
# 		# print(teststrings)
# 		# now we check if we can find a match for the whole string
# 		for teststring in teststrings:
# 			print(teststring)
# 			if matchfound: break
# 			# create a way to long teststring
# 			longteststring=len(line)*teststring
# 			substringcheck=True
# 			for x in range(len(line)):
# 				if line[x] == longteststring[x] or line[x] == "?":
# 					pass
# 				else:
# 					substringcheck=False
# 					break
# 			if substringcheck:
# 				print("we found a match: %s" %(teststring))
# 				matchfound=True
# 				print("operations needed: %i" %(len(teststring)))
# 				total+=len(teststring)
# 				linecount+=1

# print("total operations needed: %i"%(total))
# print("total lines found: %i" %(linecount))

# we failed to match some strings in the first attempt, causing our number to be too low. (due to the way string slicing indexes work, on line 23. Solved this by adding a +1 to the range on line 21)

