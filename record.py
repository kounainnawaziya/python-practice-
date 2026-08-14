students={
    'nawaziya':{'age':20,'grade':'A','department':'work in computer science'},
    'kounain':{'age':21,'grade':'A+','department':'work in arts depaetment'},
    'noorain':{'age':23,'grade':'B','depart,ent':'work in social helping department'},
    'shabreen':{'age':24,'grade':'C','department':'work in teaching department'},
    'rafiq':{'age':25,'grade':'B','department':'work in rnd department'},
    'zeeshan':{'age':26,'grade':'D','department':'work in physics department'},
    'jungkook':{'age':27,'grade':'A+','department':'work in dancing department'},
    'garret':{'age':30,'grade':'A','department':'work in acting department'},
    'aryan':{'age':29,'grade':'C','department':'work in shooting department'},

}
name=input("enter student name:")
if name in students:
  print("details of",name+":")
  for key,value in students[name].items():
    print(key,value)
else:
 print("student not found")