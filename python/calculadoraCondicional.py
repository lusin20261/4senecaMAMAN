print("==================")
print("MI CALCULADORA")
print("=================")

while   True:
 print("")
 print("¿Qué operación deseas realizar?")
 print("1. sumar")
 print("2. restar")
 print("3. multiplicar")
 print("4. dividir")
 print("5. salir")
 print("--------------")
 opcion =input("elige tu opcion")

if opcion =="1" :
 num1= input ("ingresa el primer numero :")
 num1=int(num1)
 num2=input("ingresa el segundo numero :")
 num2=int(num2)
 print("el resultado de la suma es :", num1+num2)
elif opcion=="2" :
 num1 =input("ingresa el primer numero :")
 num1 = int(num1)
 num2 = input("ingresa el segundo numero :")
 num2 = int (num2)
 print ("el resultado de la resta es :",num1-num2)
elif opcion== "3" :
 num1=input ("ingresa el primer numero : ")
 num1=int(num1)
 num2=input("ingresa el segumdo numero : ")
 num2=int(num2)
 