# Resolução com "while" 

contador = 1

#while contador <= 1000:
#    if contador % 15 == 0:
#        print("Fizzbuzz")
#    elif contador % 3 == 0:
#        print("Fizz")
#    elif contador % 5 == 0:
#        print("Buzz")
#    else:
#        print(contador)
#    contador = contador + 1


#===============================================================
# Resolução com "for" 

for i in range(1, 1000+1):
    if i % 5 == 0 and i % 3 == 0:
        print("Fizzbuzz")
    elif i % 5 == 0:
        print("Buzz")
    elif i % 3 == 0:
        print("Fizz")
    else:
        print(i)
    
