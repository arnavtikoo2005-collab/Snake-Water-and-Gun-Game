text = "apple,banana,orange"
items = text.split(",")
print(items)

items = ["apple", "banana", "orange"]
text = ",".join(items)
print(text)

text = "Hello World"
position = text.find("World")
print(position)

email = "test@gmail.com"

print(email.startswith("test"))
print(email.endswith(".com"))

first = "Hello"
second = "World"

result = first + " " + second
print(result)

name = "Harry"
age = 25

message = f"My name is {name} and I am {age} years old"
print(message)


text = "Python123"

print(text.isalpha())
print(text.isdigit())
print(text.isalnum()) 