import matplotlib.pyplot as plt

years = ['2018', '2019', '2020', '2021', '2022']
students = [50, 75, 100, 130, 160]

plt.figure(figsize=(8, 5))
plt.bar(years, students)

plt.xlabel('Year')
plt.ylabel('Number of Students')
plt.title('ISBAT University students over the years')


plt.tight_layout()
plt.show()