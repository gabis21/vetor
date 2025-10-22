num=[2,5,9,1]
num[2]=3
num.append(7)
num.sort(reverse = True)
num.insert(2,2)
num.pop(2)
if 8 in num:
    num.remove(8)
else:
    print("esse número não está na lista ")

print(num)
print(f"esta listatem {len(num)} elementos")
print("esta listatem {len(num)} elementos")