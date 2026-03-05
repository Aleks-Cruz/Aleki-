Carlos = {"Melão","Maça", "Laranja"}
Pedro = {"Melão","banana", "Abobora"}
Lucas = {"Melão","Melancia", "Abobora"}
Aleks = {"Melão","banana", "Pão"}

cliente_a = set(Carlos)
cliente_b = set(Pedro)
cliente_c = set(Lucas)
cliente_d = set(Aleks)

ambos_clientes = Carlos.intersection(Carlos,Pedro,Lucas,Aleks)
print(f"Itens em comum: {ambos_clientes}")


ambos_clientes = Carlos.union(Carlos, Pedro, Lucas,Aleks)
print (f"Itens Totais  : {ambos_clientes}\n")
print (len(ambos_clientes))






