import pandas as pd
import random
import csv


# Generate a list of names and last names
def generate_names(num_names=1000):
    first_names = []
    last_names = []

    # Sample lists of names and last names
    sample_first_names = [
        "Juan", "Maria", "Carlos", "Ana", "Luis", "Laura", "Pedro", "Sofia",
        "Jorge", "Carmen", "Diego", "Lucia", "Miguel", "Elena", "Fernando",
        "Isabel", "Andres", "Marta", "Ricardo", "Paula",
        "Jose", "Valentina", "Alberto", "Gabriela", "Rafael", "Natalia",
        "Santiago", "Daniela", "Sebastian", "Camila", "Javier", "Andrea"
        , "Antonio", "Diana", "Francisco", "Carolina", "Roberto", "Juliana"
        , "Eduardo", "Lorena", "Victor", "Monica", "Hector", "Patricia", "Cristian", "Danna", "Skarlet",
        "Emilio", "Renata", "Gustavo", "Bianca", "Mauricio", "Sara", "Joaquin", "Ariana", "Adrian", "Miriam", "Cecilia",
        "Esteban", "Fabiola", "Alma", "Bruno", "Ximena"
        , "Martin", "Eliana", "Diego", "Luna", "Pablo", "Salome", "Julio", "Violeta", "Ruben", "Amelia", "Hugo",
        "Clara", "Cesar", "Alicia", "Marco", "Ines", "Sergio", "Maya"
        , "Tomas", "Olivia", "Javier", "Eva", "Emiliano", "Lola", "Felipe", "Nora", "Gonzalo", "Mila", "Brayan",
        "Renata", "Kevin", "Elisa", "Samuel", "Carmen", "Axel", "Lidia"
        , "Gael", "Jimena", "Ian", "Aida", "Leandro", "Amaya", "Dario", "Noelia", "Esteban", "Yolanda", "Cruz", "Zoe"
    ]

    sample_last_names = [
        "Garcia", "Rodriguez", "Martinez", "Lopez", "Gonzalez", "Perez",
        "Sanchez", "Ramirez", "Torres", "Flores", "Rivera", "Gomez",
        "Diaz", "Cruz", "Morales", "Ortiz", "Gutierrez", "Jimenez",
        "Vargas", "Castillo", "Castiblanco", "Rojas", "Silva", "Mendoza",
        "Nunez", "Suarez", "Romero", "Herrera", "Alvarez", "Medina",
        "Acosta", "Leon", "Cortes", "Soto", "Velasquez", "Pineda", "Fuentes",
        "Campos", "Duarte", "Rivas", "Salazar", "Benitez", "Gallo",
        "Montoya", "Cabrera", "Peña", "Valencia", "Orozco", "Arias",
        "Cano", "Estrada", "Velez", "Mora", "Carmona", "Sierra", "Paz", "Castañeda",
        "Santana", "Aguilar", "Figueroa", "Rendon", "Calderon", "Diaz",
        "Barrios", "Pacheco", "Mejia", "Crespo", "Lara", "Camacho",
        "Solano", "Diaz", "Vargas", "Roldan", "Parra", "Salinas", "Duran",
        "Barrera", "Cordero", "Macias", "Rincon", "Tapia", "Valdez", "Ochoa",
        "Santamaria", "Cifuentes", "Lugo", "Montes", "Ramos", "Santos"
    ]

    for _ in range(num_names):
        first_name = random.choice(sample_first_names)
        last_name = random.choice(sample_last_names)
        first_names.append(first_name)
        last_names.append(last_name)

    # Save to CSV files
    with open('first_names.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['first_name'])
        for name in first_names:
            writer.writerow([name])

    with open('last_names.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['last_name'])
        for name in last_names:
            writer.writerow([name])

    print(f"Generated {num_names} first names and last names.")


generate_names(10000)
