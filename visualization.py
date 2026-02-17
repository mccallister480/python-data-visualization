import matplotlib.pyplot as plt

# Sample data
languages = ['Python', 'JavaScript', 'Java', 'C++', 'Go']
popularity = [90, 80, 65, 60, 50]

plt.figure()
plt.bar(languages, popularity)

plt.title("Programming Language Popularity")
plt.xlabel("Language")
plt.ylabel("Popularity Score")

plt.show()