import random #se crea mediante se va a usar la función randint para generar números aleatorios

def registrar_empleado(id,nombre,documento,contraseña):# se define la función registrar_empleado que toma como parámetros el id, nombre, documento y contraseña del empleado
    empleado={
        empleado["id"]=id
        empleado["nombre"]=nombre
        empleado["documento"]=documento
        empleado["contraseña"]=contraseña
    return empleado# se crea un diccionario llamado empleado para almacenar la información del empleado, y se asignan los valores correspondientes a cada clave del diccionario. Finalmente, se devuelve el diccionario empleado con la información registrada.      
    }

    def acceder_empleado(documento,documento_db,contraseña,contraseña_bd):
        for intento in range(3):# se permite al usuario intentar ingresar sus credenciales hasta 3 veces
            if documento==documento_db and contraseña==contraseña_bd:
                print("😊 Bienvenido.")
                return True
            else:# si las credenciales son incorrectas, se muestra un mensaje de error y se le da al usuario la oportunidad de intentarlo nuevamente
                print("😒 Fallaste.")
        return False
# se define la función acceder_empleado que toma como parámetros el documento y contraseña ingresados por el usuario, así como el documento y contraseña almacenados en la base de datos. La función compara las credenciales ingresadas con las almacenadas y permite al usuario intentar ingresar hasta 3 veces. Si las credenciales son correctas, se muestra un mensaje de bienvenida y se devuelve True. Si las credenciales son incorrectas después de 3 intentos, se devuelve False.
    def simular_medicion(numero_medidas,rango_inicial,rango_final):
        mediciones=[]# se crea una lista vacía para almacenar las mediciones generadas
        for _ in range(numero_medidas):
            medicion=random.randint(rango_inicial,rango_final)
            mediciones.append(medida)# se agrega append para agregar cada medición a la lista de mediciones
        return mediciones
# se define la función simular_medicion que toma como parámetros el número de medidas a generar, el rango inicial y el rango final para las mediciones. La función utiliza un bucle para generar mediciones aleatorias dentro del rango especificado y las almacena en una lista. Finalmente, devuelve la lista de mediciones generadas.

      #def calcular_promedio(mediciones):# modo junior codigo
          #  suma=0
           # for medicion in mediciones: # la variable se nombra en singular para representar cada medición individualmente
            #    suma+=medicion
           # promedio=suma/len(mediciones)# len es el tamaño de la lista de mediciones, y cuenta es decir, el número total de mediciones generadas. Se utiliza para calcular el promedio dividiendo la suma total de las mediciones por el número de mediciones.
           # return promedio

   def calcular_promedio(mediciones):# modo senior codigo        
      return sum(mediciones)/len(mediciones) 
      
   def clasificar_medida(promedio):# se define la función clasificar_medida que toma como parámetro el promedio de las mediciones. La función evalúa el valor del promedio y clasifica la medida en diferentes categorías según los rangos establecidos. Si el promedio está entre 0 y 250, se indica que se debe apagar el sistema. Si el promedio está entre 250 y 400, se indica que todo está bien. Si el promedio es mayor a 400, se activa una alarma. Si el promedio no cae en ninguno de los rangos anteriores, se sugiere revisar las mediciones.
       if promedio>=0 and promedio<=250:
           print("apagar sistema")
         elif promedio>250 and promedio<=400:  
           print("ok")
         elif promedio>400:# si el promedio es mayor a 400, se activa una alarma.
              print("alarma")
         else:# si el promedio no cae en ninguno de los rangos anteriores, se sugiere revisar las mediciones.
              print("revisar mediciones")     