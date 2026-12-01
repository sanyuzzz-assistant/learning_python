import csv


import csv

# Create and write data into CSV file
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Subject", "Marks"])
    writer.writerow(["Amit", "Python", 85])
    writer.writerow(["Priya", "Python", 90])
    writer.writerow(["Rahul", "Python", 78])

# Read data from CSV file
with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)









#4.reading with reader
# f=open("employees.csv","r")
# reader = csv.reader(f)
# print(reader)
# print("------------------")
# data=list(reader)
# print(data)
# print("------------------")
# for row in data:
#     # print(row)
#     for x in row:
#         print(x," ",end="")
#     print()    
# f.close()



#3.reading with dictreader object
# f=open("countries.csv","r")
# r=csv.DictReader(f)
# print(r)
# print("------------------")
# for row in r:
#     print(row["country"],"-------",row["capital"])
# f.close()



#2.using DictWriter object
# f=open("countries.csv","w",newline="")
# myfeild=["country","capital"]
# w=csv.DictWriter(f,fieldnames=myfeild)
# w.writeheader()
# w.writerow({"country": "India","capital":"New Delhi"})
# w.writerow({"country": "USA","capital":"Washington D.C."})
# f.close()




#1.Using writer object
# f=open("employees.csv","w",newline="")
# w=csv.writer(f)
# w.writerow(["empid","empname","salary"])
# w.writerow([101,"Tom",30000])
# w.writerow([102,"Jack",35000])
# f.close()