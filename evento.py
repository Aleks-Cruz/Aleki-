workshop1 = {"ana","Bruna", "Cleuza"}
workshop2 = {"Gagau","Aleki", "Caio"}

participantes_a= set(workshop1)
participantes_b= set(workshop2)


print (f"Participantes do evento 1 : {participantes_a}")
print (f"Participantes do evento 1 : {participantes_b}\n")


todos_participantes = participantes_a.union(participantes_b)
print (f"Total de Participantes : {todos_participantes}\n")
print (len(todos_participantes))

ambos_workshops = participantes_a.intersection (participantes_b)
print(f"Participantes nos dois Workshops: {ambos_workshops},3\n")


so_a =participantes_a.difference(participantes_b)
print(f"Apenas participantes do Workshop : {so_a}")


