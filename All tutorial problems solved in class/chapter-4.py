# info = {
#     "name": "Zishan Ahmmed  ",
#     "subjects":["python", "java", "c++"],
#     "topics": ("dictionary","sets"),
#     "Learning": "coding",
#     "age": 35 ,
#     "is adult": True,
#     "marks": 45.34
# }
# print(info["name"])
# print(info["subjects"])
# print(info["topics"])



# info["name"]= "Tamim Iqbal"
# info["surname"]= "rokib"
# print(info)

# print(type(info))

# ......................................................................


# null_dict = {}
# null_dict['name'] = "Fahim Talukdar",
# null_dict['age'] =23,
# print(null_dict)

# .....................................................
#nested dictionary

# student = {
#     "name":"Zishan Ahmmed",
#     "Dept" : "CSE",
#      "courses": {
#          "physics": 88,
#         "math": 58,
#          "english": 78
#      }
# }

# print(student["courses"]["math"])

# ...................................................................
#Dictionary methods

# print(len(list(student.keys()))) 
# print(list(student.values()))
# print(list(student.items())) ///
# ................................
# pairs=list(student.items())
# print(pairs[0])
# .........................................
# print(student[""name""])#error
# print(student.get("name")) #no error= None

# ...........................................................................
# student.update({"city":"Duaaka","age":25})
# print(student)
# ...................................................................

# set={1,2,4,5,8,"world","sick","go",4,8,"well",8,8,8,"sure","zishan"}

# print(set)

# print(len(set)) #total no of items

# collection=set()# empty set syntax 
# .............................................................

# collection=set()

# collection.add(1)
# collection.add(2)
# collection.add("zishan")
# collection.add(4)

# collection.remove(2)

# # collection.remove("zink") # just bujhanor jonno add kora.ata error
# collection.add((1,2,3,4,5,6,7,8,9))
# # collection.add([12,33,4])#tuple add possible na,set a


# collection.clear()
# print(collection)
# print(len(collection))
# ................................................................

# collection={1,99,3,4,5,"hello","world","fun"}

# collection.pop()
# collection.pop()
# collection.pop()
# collection.pop()
# collection.pop()

# print(collection)
# ......................................................................

# set1={1,2,3,4,5,6}
# set2={4,5,6,7,8,9}

# print(set1.union(set2))
# print(set2.intersection(set1))
# ......................................................................................

#hometask...


# dictionary = {

#     "table": ["a piece of  furniture", "list of facts & figures"],
#     "cat": "a small animal"
# }
# print(dictionary)
# .......................................................................

# marks={}

# x = float(input("enter the phy marks of student : "))
# marks.update({"phy":x})

# y = float(input("enter the math marks of student : "))
# marks.update({"math":y})

# z = float(input("enter the english marks of student : "))
# marks.update({"english":z})

# print(marks)
# # for i in range(5):