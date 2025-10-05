#dictionary is a collection of key-value pairs
#dictionaries are mutable

chai_types={
    "masala":"spicy",
    "ginger":"healthy",
    "lemon":"refreshing",
    "cardamom":"aromatic"
}

print(chai_types)

#accessing values using keys
print(chai_types["ginger"])
print(chai_types["masala"])

#get method to access values
print(chai_types.get("lemon"))

chai_types["green"]="herbal"
print(chai_types)

for chai in chai_types:
    print(chai,end=", ")

print()

for chai in chai_types:
    print(chai,chai_types[chai],end=", ")

print()



for key,value in chai_types.items():
    print(f"{key} : {value}")

print(len(chai_types))

#removing a key-value pair
removed_chai=chai_types.pop("cardamom")
print(f"removed chai is {removed_chai}")

print(chai_types)

#removing the last inserted key-value pair
last_chai=chai_types.popitem()
print(f"last chai is {last_chai}")
print(chai_types)


chai_types={
    "masala":"spicy",
    "ginger":"healthy",
    "lemon":"refreshing",
    "cardamom":"aromatic"
}

#copying a dictionary
new_chai_types=chai_types.copy()
print(new_chai_types)


tea_shop={
    "chai_types": {
        "masala":"spicy",
        "ginger":"healthy",
        "lemon":"refreshing",
        "cardamom":"aromatic"
    },
    "biscuits": {
        "oreo":"chocolate",
        "brittania":"butter",
        "hide&seek":"chocolate",
        "treat":"fruit"
    }
}

print(tea_shop)

print(tea_shop["chai_types"])
print(tea_shop["biscuits"]["oreo"])

#dictionary comprehension
squares={x:x**2 for x in range(1,11)}
print(squares)

#clearing a dictionary
squares.clear()
print(squares)

key_list=["name","age","city"]
value_list=["amaan",24,"delhi"]
person_dict=dict(zip(key_list,value_list))
print(person_dict)