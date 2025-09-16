#programa 2
#rubi berenice bernardino vazquez
edad=int(input("ingrese su edad: "))
precio=int(input("ingrese el precio de la entrada original: "))
if (edad<18):
    print("ERES MENOR DE EDAD")
    desc=precio/2
    print("Y PAGARAS EL 50% QUE SERIA", desc)
if (edad>=18)and (edad<=60):
    print("ERES MAYOR DE EDAD Y DEBRAS PAGAR TODO,QUE SERIA",precio)
else:
    print("ERES DE LA TERCERA EDAD, NO PAGARAS NADA")


