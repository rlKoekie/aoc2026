input="ggrrogvobgovroggbvrbgvogbbbgrbrbrbrbgoorggborbvbgggvrrbvovgboggbbororgrbovgbrrorrobrrobvrvrrgrbbbbrggorbrrggggrgobrvrgrggrorggrrgrrggrrrogorrrrrbobrrobrorvrovggvgobbrgrbogbrvrgobbbbrrgovrrbgrvvgvbggrrrrgbvggogorbrvrrobbrrrgvggogrogbboorrbbrbbbrgrrbrgorborrbvrrbrvbrrborbbrrvrrbbobrvbbgbrovrggogrrgbgvoobrbbrgborbgrvvgrrogrvgbobvvbvbgrgrggrobororooorrogrbgbobrvorgbroobbovrrrrbvrbbbbgrbrrrrogrgboobbbrrborgbboobgroorgorbrggogorvbbrgggvbrbvvbrbvrbbggbggrrrgorrgrooggbobbbovrgborgrbrobrogbbbbrrovggvbrbrovbbrggvrvbvrbbgrovrgggbbvoooggggggbobboorobrbvgrgroovoobrvgrrorgboorovbobbvobrgrobrrrrbgrgrbrbobbbrrovrvoogbvgrorvggogbrgrgvbvgobggrbgrbogrbobobgrggrrrgborggoobbovrgbobbvororbgggrbgbbbbobobborovbrbbbvgrrgobrorbbrboggvbbgbrbogvogorvrvrgovgrggrrvvgrggbgbborbrborbrbggogrbrgbgbvbbgorrrbovbbgogrgrroborborvgbrrgvggbrbgrgbbrrrroggbvobrbrgobgrrgvggrborrrvrgobrrgobvggvbobgbrrbgoogobgvobbrbovobgorrgbbgbbgrrrvbvbgrovgrrbovovgrrgogrvboroorvrbrbrorbgrrbrrobbovgvrrborrgvbbroorggvoggrgbrbggrgbbvggrgrgrbvoogrgrbrvgbvbovbgborrr"

order="roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
orderdict={
	"r":1,
	"o":2,
	"y":3,
	"g":4,
	"b":5,
	"v":6,
}

def distance(start,end):
	startint=orderdict[start]
	endint=orderdict[end]
	dist = endint - startint
	if dist < 1:
		dist = dist+6
	return dist

total=0
lastchar="r"
for char in input:
	dist=distance(lastchar,char)
	total+=dist
	print(dist, total)
	lastchar=char


sortedinput=""
sortedinput+= "r"*input.count('r')
sortedinput+= "v"*input.count('v')
sortedinput+= "b"*input.count('b')
sortedinput+= "g"*input.count('g')
sortedinput+= "y"*input.count('y')
sortedinput+= "o"*input.count('o')

print(sortedinput)
print(len(input), len(sortedinput))
total=0
lastchar="r"
for char in sortedinput:
	dist=distance(lastchar,char)
	total+=dist
	print(dist, total)
	lastchar=char
