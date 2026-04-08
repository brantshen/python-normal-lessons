students = {
    'name': [],
    'age': []
}

name = []
age = []
y=0

try:
    while y<4:
        name1 = input('Enter name ')
        age1 = input('Enter age ')

        name.append(name1)
        age.append(age1)
        y+=1

except KeyboardInterrupt:
    print('Stopped by user by Ctrl C')
    students['name'] = [x for x in name]
    students['age'] = [i for i in age]

    print(students)