student = {
    "name": ["anish","manish"],
    "subjects": {
        "phy": 97,
        "chem": 15
    }
}

# To print all top-level keys:
print(student.values())

# If you want them as a list, use:
print(list(student.keys()))

# Or to print each key one per line:
for key in student:
    print(key)
    print(student.items())
print