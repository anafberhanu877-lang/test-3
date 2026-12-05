test={"anaf": 90,"ahmed": 85,"ali": 75,"omar": 80,"mohamed": 95}


for i in test:
    average=sum(test.values())/len(test)

highest=max(test,key=test.get)
lowest=min(test,key=test.get)

print("Average of the marks: ", average)
print("Highest marks: ", highest, "with marks: ", test[highest])
print("Lowest marks: ", lowest, "with marks: ", test[lowest])

while True:
    input_name=input("Enter the name of the student: ")
    if input_name in test:
        print(input_name, "has marks: ", test[input_name])
    else:
        print("Student not found.")
    input_continue=input("Do you want to continue? (yes/no): ")
    if input_continue.lower() != "yes":
        break
