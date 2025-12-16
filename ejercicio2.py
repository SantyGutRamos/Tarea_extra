def calcular_promedio_modificado(*notas):
    notas_lista = list(notas)
    
    try:
        if len(notas_lista) == 0:
            raise ValueError("No se ingresaron notas.")
        
        if len(notas_lista) == 1:
            return notas_lista[0]
        
        nota_min = min(notas_lista)
        notas_lista.remove(nota_min)
        
        nota_max = max(notas_lista)
        notas_lista.append(nota_max)
        
        promedio = sum(notas_lista) / len(notas_lista)
        return promedio
        
    except ValueError as e:
        print(f"Error en los datos: {e}")
        return None
    except ZeroDivisionError:
        print("Error: No se puede calcular promedio (división por cero).")
        return None

print( calcular_promedio_modificado(12, 15, 17, 14))  
print( calcular_promedio_modificado(10, 10, 10))     
print( calcular_promedio_modificado(20))             
print( calcular_promedio_modificado())               