magicians= ['alice','david','carolina']
for magician in magicians:
	print(f"Hello {magician.title()} that was a good stunt")
	print(f"cant wait to see your next stunt{magician.title()}\n")
print(f"Thank you for the awesome show")
#using range value
for value in range(11):
	print(value)
#making a list using range
numbers=list(range(11))
print (numbers)
#makng squares
squares=[]
for value in range(11):
	square=value** 2
	squares.append(square)
print(squares)

triplets=[]
for value in  range(7):
	triplet=value ** 3
	triplets.append(triplet)
print(triplets)
print(len(triplets))
print(min(triplets))
print(sum(triplets))
Numberr=list(range(100))
print(triplets)
print(sum(Numberr))
#cpopying list
triplets2=triplets[:]
print(triplets2)
#styling codes
#work   on chap4 last topic as an exercise
