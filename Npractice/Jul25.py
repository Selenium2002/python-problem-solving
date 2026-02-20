#List --> Dynamic and mutable 

my_list = []
my_list.append(1)
print(id(my_list))
my_list.append("Klara")
print(id(my_list))
my_list.append(True)
print(id(my_list))
my_list.extend(["Hamza","Omar","Ziad","Sara"])
print(f"List is empty: {my_list}")


