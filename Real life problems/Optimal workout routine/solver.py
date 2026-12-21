#IMPORTES
import pulp


#CONSTANTES
DIAS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]


def main():
    #Parámetros
    v = [260, 285, 315, 190]
    sup = 2
    inf = 2
    car = 2
    tSup = 60
    tInf = 40
    tCar = 20
    tComunMax = 80
    tLarga = [30, 35, 40, 30]
    entrenamientos = 6
    
    ritmo = 3
    cargaSup = 45
    cargaInf = 10
    cargaCar = 0
    lam = 0.5
    
    N = 28

    #Crear problema
    problema = pulp.LpProblem("horizonte_dominadas", pulp.LpMinimize)

    #Variables
    x = problema.add_variable_dict("x", range(N), cat="Binary")
    y = problema.add_variable_dict("y", range(N), cat="Binary")
    z = problema.add_variable_dict("z", range(N), cat="Binary")
    d = problema.add_variable_dict("d", range(N), cat="Binary")
    s = problema.add_variable_dict("s", range(N), cat="Binary")
    e = problema.add_variable_dict("e", range(N), cat="Binary")
    
    t = problema.add_variable_dict("t", range(N), cat="Binary")
    l = problema.add_variable_dict("l", range(N), cat="Binary")
    m = problema.add_variable_dict("m", range(N), cat="Integer", lowBound=0)
    
    c = problema.add_variable_dict("c", range(N), cat="Binary")
    f = problema.add_variable_dict("f", range(N), lowBound=0)
    
    F = problema.add_variable("F", lowBound=0)

    #Función objetivo
    problema += F
    
    
    #Restricciones
    for i in range(4):
        #Máximo de días de entrenamiento por semana
        problema += pulp.lpSum(e[j] for j in range(7*i, 7*(i+1))) <= entrenamientos
        
        #Entrenar sup veces por semana tren superior
        problema += pulp.lpSum(x[j] for j in range(7*i, 7*(i+1))) == sup
        #Entrenar inf veces por semana tren inferior
        problema += pulp.lpSum(y[j] for j in range(7*i, 7*(i+1))) == inf
        #Entrenar car veces por semana cardio
        problema += pulp.lpSum(z[j] for j in range(7*i, 7*(i+1))) == car
        
        #Volumen
        problema += pulp.lpSum(ritmo*m[j] for j in range(7*i, 7*(i+1))) >= v[i]
        
        #Debe haber al menos 1 sesión larga por semana
        problema += pulp.lpSum(l[j] for j in range(7*i, 7*(i+1))) >= 1

    #Último domingo es descanso
    problema  += e[27] == 0
    
    for i in range(28):
        #Es día de ejercicio si entreno
        problema += e[i] >= x[i]
        problema += e[i] >= y[i]
        problema += e[i] >= z[i]
        problema += e[i] >= d[i]
        problema += e[i] <= x[i] + y[i] + z[i] + d[i]


        #Solo hacer dominadas si es dia de dominadas
        problema += m[i] <= 360*d[i]
        problema += m[i] >= 10*d[i]
        problema += d[i] <= m[i]
        

        
        #Las sesiones largas son solo dominadas
        problema += l[i] <= d[i]
        problema += m[i] >= tLarga[int(i/7)]*l[i]
        
        
        #Tiempo máximo de sesiones comunes y largas
        problema += (tSup*x[i] + tInf*y[i] + tCar*z[i] + m[i]) <= tComunMax + 360*l[i]
        
        
        #No superior + inferior, ni inferior + cardio, el mismo día
        problema += x[i] + y[i] <= 1
        problema += y[i] + z[i] <= 1


        #No sesión larga y superior
        problema += x[i] + l[i] <= 1
        
        
        #El codo se carga si es dia de dominadas o tren superior
        problema += c[i] >= d[i]
        problema += c[i] >= x[i]
        if(i + 3 < N):
            problema += pulp.lpSum(c[j] for j in range(i, i + 4)) <= 2        

        
        #Fatiga máxima
        problema += F>=f[i]
        
        if(i<N-1):
            problema += x[i] + x[i + 1] <= 1
            problema += y[i] + y[i + 1] <= 1
            
            
            #Fatiga
            problema += f[0] == ritmo*m[0] + cargaSup*x[0] + cargaInf*y[0] + cargaCar*z[0]
            cargaManana = ritmo*m[i+1] + cargaSup*x[i+1] + cargaInf*y[i+1] + cargaCar*z[i+1]
            problema += f[i+1] == cargaManana + lam*f[i]
            

    #Resolver
    resultado = problema.solve(pulp.HiGHS(msg=False))
    estado = resultado.status_str
    tiempo = resultado.time
    objetivo = resultado.objective
    solucion = []
    if(estado == "Optimal"):
        for i in range(N):
            solucion.append(
                {
                    "sup": int(round(x[i].varValue)),
                    "inf": int(round(y[i].varValue)),
                    "car": int(round(z[i].varValue)),
                    "dom": int(round(d[i].varValue)),
                    "larga": int(round(l[i].varValue)),
                    
                    "m": int(round(m[i].varValue)),
                    
                    "f": float(f[i].varValue)
                }
            )
    
    
    #Mostrar
    print(f"Resuelto en {tiempo:.2f} [s]")
    if estado == "Optimal":
        print(f"Solución óptima encontrada con valor {objetivo:.2f}")
        print(f"{'DIA':<8}{'RUTINA':<64}{'DOMINADAS':<16}{'TIEMPO':<8}{'FATIGA':<8}")
        for i in range(N):
            s = solucion[i]
            
            dia = f"{i+1} {DIAS[i%7]}"
            
            etiquetas = {
                "sup": "Tren superior",
                "inf": "Tren inferior",
                "car": "Cardio",
                "dom": "Dominadas"
            }
            rutina = " + ".join(nombre for clave, nombre in etiquetas.items() if s.get(clave))
            if s["larga"]:
                rutina += "(larga)"
                
            dominadas = ritmo*s["m"]
            
            tiempo = tSup*s["sup"] + tInf*s["inf"] + tCar*s["car"] + s["m"]
            
            fatiga = s["f"]
            
            print(f"{dia:<8}{rutina:<64}{dominadas:<16}{tiempo:<8}{fatiga:<8.1f}")
            if((i+1)%7==0):
                print("")
        
    elif(estado == "Infeasible"):
        print("¡Infactible!")
    elif(estado == "Unbounded"):
        print("Sin restricción limitante")
    else:
        print(f"El solver terminó con estado: {estado}")
    


if __name__ == "__main__":
    main()
