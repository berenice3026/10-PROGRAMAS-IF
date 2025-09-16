#programa9
#rubi berenice bernardino vazquez
dia=int(input("ingrese los dias trabajados"))
cos=int(input("ingrese  lo que se paga al dia"))
pre=(input("trabajo dias extras"))
sueldo=dia*cos
if pre=="si":
    cnt=dia-7
    tot1=cos*cnt
    print("TU SUELDO EXTRA DE ESTA SEMANA SERA DE",tot1)
    sueldo2=(cos*7)+tot1
    print("TU SUELDO DE ESTA SEMANA EN TOTAL SERA DE",sueldo2)
else:
    print("TU SUELDO DE ESTA SEMANA SERA DE",sueldo)