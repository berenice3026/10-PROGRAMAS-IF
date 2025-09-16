#programa 8
#rubi berenice bernardino vazquez
cant=int(input("digite la cantidad de productos"))
precio=int(input("digite el precio del producto"))
total=cant * precio
total2=total/100
if total>500:
    total3=total2*20
    total4=total-total3
    print("TU COMPRA ES MAYOR A 500 Y CON TU DESECUENTO ES UN TOTAL DE ",total4)
else:
    total5=total2*10
    total6=total-total5
    print("TU COMPRA FUE MENOR A 500 Y CON TU DESCUENTO ES UN TOTAL DE ",total6)