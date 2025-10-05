#python strings are immutable
string1="amaan ansari"
print(string1)

print(string1[0])

#slicing
print(string1[0:5])
print(string1[6:])
print(string1[:])



print(string1.upper())
print(string1.lower())

string2="    amaan ansari    "
print(string2.strip())


chai="lemon chai"
print(chai.replace("lemon","ginger"))

chai2 ="Lemon, Ginger, Masala, Cardamom"
print(chai2.split(", "))

print(chai2.find("Masala"))

print(chai2.count("mo"))

chai_type="Ginger"
quantity=2

order="I would like {} cups of {} chai"
order_string=order.format(quantity,chai_type)
print(order_string)


chai_variant=["lemon","ginger","masala","cardamom"]
print(", ".join(chai_variant))


#escape sequence
print("I am amaan \n ansari")
print("I am amaan \t ansari")


print(r"I am amaan \\n ansari")