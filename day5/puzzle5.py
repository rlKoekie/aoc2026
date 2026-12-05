
# we are not going for safe code here, or doing too many sanity checks. We expect things to crash and burn if the input is not valid!
def selector(input, operator):
	if operator == "bksp":
		result = backspacer(input)
	elif operator == "oct":
		result = octaler(input)
	elif "->" in operator:
		result = replacer(input, operator)
	elif "/" in operator:
		result = divider(input, operator)
	elif "*" in operator:
		result = mupltiplier(input, operator)
	else:
		result = appender(input, operator)
	return result

# [A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
def appender(input, operator):
	result = input * 10 + int(operator)
	return result

# [*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
def mupltiplier(input, operator):
	result = input * int(operator.split('*')[1])
	return result

# [/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
def divider(input, operator):
	result = int(input / int(operator.split('/')[1]))
	return result

# [A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
def replacer(input, operator):
	inputastext=str(input)
	a,b = operator.split('->')
	result = int(inputastext.replace(a, b))
	return result

# [oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
def octaler(input):
	# hooray  for python, where we just have an "oct" function:
	result = int(oct(input).split('0o')[1])
	return result

# [bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
def backspacer(input):
	result = int(input / 10)
	return result


with open("input.txt", "r") as f:
	inputtext = f.read()

example="[9] [*9] [/2] [1->9] [oct] [bksp]"


# operators = example
operators = inputtext

operators = operators.lstrip()
operators = operators.lstrip('[')
operators = operators.rstrip()
operators = operators.rstrip(']')
operators = operators.split('] [')

possiblevalues = []
# we do 3 button presses
for op1 in operators:
	for op2 in operators:
		for op3 in operators:
			screenvalue = 0
			screenvalue = selector(screenvalue, op1)
			screenvalue = selector(screenvalue, op2)
			screenvalue = selector(screenvalue, op3)
			# print(screenvalue)
			possiblevalues.append(screenvalue)

uniquevalues = set(possiblevalues)
print(sorted(uniquevalues))
print(sum(uniquevalues))


print("part 2")
# now we have to do something smart; we need to explore the whole space of possibilities.
# The key here is probably that we have to do the problem in reverse:
# - each possible output is a possible starting input for all operators
# - if we get an output that is already in our list of possible starting inputs, we can stop
# - if we get an output that is larger than 9999, we can stop
# - if we obtain an output that is not yet in our list, we add it to the possible inputs and keep running
# this sounds like something we can solve recursively.

# turns out the recursion limits for python are a bit on the safe side and too small for this endeavour. So we stretch them a bit
# This also means there are smarter ways of solving this :-)

import sys
print(sys.getrecursionlimit())
sys.setrecursionlimit(9000)

screenvalues = []
screenvalues.append(0)
def tryallops(value, pastops):
	for op in operators:
		output = selector(value, op)
		# print(value, op, output, pastops)
		if output > 9999:
			# print("too big")
			pass
		elif output in screenvalues:
			# print("already seen")
			pass
		else:
			screenvalues.append(output)
			# print(screenvalues)
			tryallops(output, pastops + " " + op)

# here we go!
tryallops(0, '')
# print(operators)

print(sorted(screenvalues))
print(sum(screenvalues))