#  Q6. List & Tuple Operations: (4 Marks)
# • Create a list of 8 city names
# • Print first 4 cities
# • Print last 4 cities
# • Add a new city at end
# • Remove the first city
# • Convert list to tuple and print

City=["Mumbai", "Pune"," Bangalore","Hyderabad","Jaipur","Udaipur","Chennai", "Indore"]
print(City[0:4])
print(City[4:])
City.append("Kolkata")
print(City)
del City[0]
print(City)

tuple=tuple(City)
print(tuple)