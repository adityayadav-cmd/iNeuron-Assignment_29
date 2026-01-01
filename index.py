# 1. Write a Python script to print the following status of a file:
# a. Whether a file is read only
# b. Whether a file is closed or not
# c. Which file opening mode is used
# d. Name of the file
f = open("myfile.txt", "r")

print("Read Only:", not f.writable())
print("Closed:", f.closed)
print("Mode:", f.mode)
print("File Name:", f.name)

f.close()

# 2. Write a Python script to create a new file ‘myfile.txt’ and store user entered text.
f = open("myfile.txt", "w")
text = input("Enter text: ")
f.write(text)
f.close()

# 3. Write a Python script to read the above created file ‘myfile.txt’ and display content on the console.
f = open("myfile.txt", "r")
print(f.read())
f.close()

# 4. Write a Python script to store a list of city names in a file ‘cities.txt’
cities = ["Delhi", "Mumbai", "Chennai", "Kolkata"]

f = open("cities.txt", "w")
for city in cities:
    f.write(city + "\n")
f.close()

# 5. Write a Python script to append list of city names in a file ‘cities.txt’
more_cities = ["Pune", "Jaipur"]

f = open("cities.txt", "a")
for city in more_cities:
    f.write(city + "\n")
f.close()


# 6. Write a Python script to search whether a particular city is there in the file ‘cities.txt’ or not
city_to_search = input("Enter city name: ")

f = open("cities.txt", "r")
cities = f.read()

if city_to_search in cities:
    print("City found")
else:
    print("City not found")

f.close()

# 7. Write a Python script to count the number of Python keywords occurring in a python source file.
import keyword

f = open("sample.py", "r")
content = f.read().split()
f.close()

count = 0
for word in content:
    if keyword.iskeyword(word):
        count += 1

print("Number of Python keywords:", count)

# 8. Write a Python script to create a copy of a file.
source = open("myfile.txt", "r")
target = open("copy_myfile.txt", "w")

target.write(source.read())

source.close()
target.close()

# 9. Write a Python script to store book data in a file. Book data is in the form of a dictionary in which book name is the key and price is its value. Use pickle to store data into a file (say bookfile)
import pickle

book_data = {
    "Python Basics": 350,
    "Django": 500,
    "Flask": 400
}

f = open("bookfile", "wb")
pickle.dump(book_data, f)
f.close()

# 10. Write a Python script to extract book data from a bookfile using pickle. Also print extracted book data.
import pickle

f = open("bookfile", "rb")
data = pickle.load(f)
f.close()

print("Book Data:")
print(data)

# COMPLETE ASSIGNMENT 29