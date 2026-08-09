#Used for storing and transferring data between the browser and the server
#JSON is text, written with javaScript object notation
#python too supports JSON with a built in package called json. import json
#Used to create API
import json

d = {
    "course_name": "python",
    "fees": 15000,
    "duration": "2 month"
}

f = json.dumps(d)
print(f)
print(type(f))

#converting JSON to python object
#Converted json will be python dictionary object
#JSON
d = '{"course_name": "python", "fees": 15000, "duration": "2 month"}'
print(type(d))
x = json.loads(d)
print(x)
print(type(x))

#Iterate dictionary accordingly
for a in x:
    print(a, x[a])

#Read and write json file
#Read
file = open("example.json", "r")
x = file.read()
final_data = json.loads(x)
print(final_data)

for a in final_data:
    print(a, final_data[a])
    print(final_data['name'])

#Write data in json file
#similar as read