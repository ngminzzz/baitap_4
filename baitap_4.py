# 1.Write python program:
# a)Convert two lists into a dictionary

keys = ["name", "age", "city"]
values = ["Alice", 25, "Hanoi"]
my_dict = {}
for i in range(len(keys)):
    my_dict[keys[i]] = values[i]

print("Kết quả:", my_dict)

# b)Merge two Python dictionaries into one

dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict1.update(dict2)
print("Dictionary sau khi gộp:", dict1)

# c)Print the value of key ‘history’ from the below dict
#    {‘id’:4, ’history’:’sample’, ’price’:73}

data = {'id': 4, 'history': 'sample', 'price': 73}
print("Giá trị của key 'history':", data.get('history'))

# a)Initialize dictionary with default values

employees = ["Alice", "Bob", "Charlie"]
defaults = {"designation": "Developer", "salary": 5000}
employee_dict = dict.fromkeys(employees, defaults)
print(employee_dict)

# b)Create a dictionary by extracting the keys from a given dictionary

sample_dict = {
    "name": "Alice",
    "age": 25,
    "salary": 8000,
    "city": "Hanoi"
}
keys_to_extract = ["name", "salary"]
new_dict = {}
for key in keys_to_extract:
    if key in sample_dict.keys():
        new_dict[key] = sample_dict[key]

print(new_dict)

# c)Delete a list of keys from a dictionary

sample_dict = {
    "name": "Alice",
    "age": 25,
    "salary": 8000,
    "city": "Hanoi"
}
keys_to_remove = ["age", "salary"]

for key in keys_to_remove:
    if key in sample_dict:
        sample_dict.pop(key)

print("Sau khi xóa:", sample_dict)

# d)Check if a value exists in a dictionary

sample_dict = {"a": 1, "b": 2, "c": 3}

value_to_check = 2
if value_to_check in sample_dict.values():
    print(f"Giá trị {value_to_check} có tồn tại trong dictionary")
else:
    print(f"Giá trị {value_to_check} KHÔNG tồn tại")

# e)Rename key of a dictionary

sample_dict = {"name": "Alice", "age": 25}
if "name" in sample_dict:
    sample_dict["full_name"] = sample_dict.pop("name")

print(sample_dict)

# f)Get the key of a minimum value from the following dictionary
#   {‘a’:4, ’b’:18, ’c’:73}

sample_dict = {'a': 4, 'b': 18, 'c': 73}

min_value = None
min_key = None
for k, v in sample_dict.items():
    if min_value is None or v < min_value:
        min_value = v
        min_key = k

print("Key có giá trị nhỏ nhất:", min_key)

# a)Change value of a key in a nested dictionary

sample_dict = {
    "emp1": {"name": "Alice", "salary": 7500},
    "emp2": {"name": "Bob", "salary": 8000},
    "emp3": {"name": "Charlie", "salary": 6500}
}
sample_dict["emp2"]["salary"] = 9000

print(sample_dict)

# 2.Write a Python program that counts the number of times characters appear in a text paragraph and its appearing positions.
s = ("Keys views are set-like since their entries are unique and hashable. "
     "Items views also have set-like "
     "operations since the (key, value) pairs are unique and the keys are hashable.")
stats = {}
for index, ch in enumerate(s):
    if ch not in stats:
        stats[ch] = {"count": 1, "positions": [index]}
    else:
        stats[ch]["count"] += 1
        stats[ch]["positions"].append(index)
for key in stats.keys():
    print(f"Ký tự '{key}' xuất hiện {stats[key]['count']} lần tại các vị trí {stats[key]['positions']}")
# 3.Write a program using a dictionary containing keys starting from 1 and values​​containing prime numbers less than a value N.

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
N = int(input("Nhập giá trị N: "))

prime_dict = {}
key = 1

for num in range(2, N):
    if is_prime(num):
        prime_dict[key] = num
        key += 1
print(f"Tất cả số nguyên tố nhỏ hơn {N} là:")
for k, v in prime_dict.items():
    print(f"Key {k} -> {v}")