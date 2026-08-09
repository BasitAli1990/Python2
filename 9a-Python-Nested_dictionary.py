#Dictionary inside a dictionary
course = {
    "php" : {"duration": "2 months", "fees": "15000"},
    "python" : {"duration": "2 months", "fees": "1500"},
    "java"  : {"duration": "2 months", "fees": "15000"}
}
print(course)
print(course["php"])
print(course["php"]["fees"])

# Use loop and iterate over all data

for k,v in course.items():
    print(k,v)

for k,v in course.items():
    print(k,v["duration"], v["fees"])

#update value in nested dictionary

course["java"]["fees"] = 2000
print(course["java"]["fees"])
