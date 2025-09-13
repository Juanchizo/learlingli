import pandas as pd

print("pandas version:", pd.__version__, "\n")
print("filas maximas:", pd.options.display.max_rows, "\n")

"""SERIES (lee arrys y te lo pasa a tablas)"""
# a = [1, 4, 5]
# df = pd.Series(a)


"""DATAFRAMES (cosa q lee series en objetos)"""
# import time 
# def pqsi(s):
#     print("Recorriendo...")
#     time.sleep(s)
#     print("Recorriendo..")
#     time.sleep(s)
#     print("Recorriendo.")
#     time.sleep(s)
#     print("\n")

# cadena = []
# i = 0

# data = {
#   "duracion": [420, 380, 390],
#   "temperatura": [50, 40, 45]
# }

# pqsi(0.5)

# for p in data["duracion"]:
#     i += 1
#     cadena.append(f"dia {i}")

# df = pd.DataFrame(data, index=cadena)


"""LEER CSV (cosas de excel yo que se)"""
# df = pd.read_csv("./panda/toread.csv")


"""LEER JSON (me descargue el json del api de pokemon)"""
# df = pd.read_json("./panda/pokeapi.json")
# df = str(df)


"""CARGAR DICCIONARIO (objeto q contiene otros objetos)"""
# data = {
#     "Nombres": {
#         "0": "Jesus",
#         "1": "Jhony",
#         "2": "Pedro",
#         "3": "Francisco",
#         "4": "Alfredo",
#         "5": "Juan"
#     },
#     "Aguante/s":{
#         "0":60,
#         "1":60,
#         "2":60,
#         "3":45,
#         "4":45,
#         "5":60
#     },
#     "Pulso Normal":{
#         "0":110,
#         "1":117,
#         "2":103,
#         "3":109,
#         "4":117,
#         "5":102
#     },
#     "Pulso Maximo":{
#         "0":130,
#         "1":145,
#         "2":135,
#         "3":175,
#         "4":148,
#         "5":127
#     },
#     "Calorias Quemadas":{
#         "0":409,
#         "1":479,
#         "2":340,
#         "3":282,
#         "4":406,
#         "5":300
#     }
# }

# df = pd.DataFrame(data)


"""LEER HASTA... (leer una tabla ahi y decirle hasta cuando)"""
# df = pd.read_csv("./panda/toread.csv")
# df = df.head(2)


"""OBTENER INFO (leer una tabla y pasar su informacion)"""
# df = pd.read_csv("./panda/toread.csv")
# df = df.info()


"""LIMPIAR TABLAS (osea borrar una columna completa si le falta algun valor)"""
# df = pd.read_csv("./panda/toread.csv")
# df = df.dropna()


"""REMPLAZAR VALORES (si una columna le falta algo lo remplaza por lo q le pasemos
.mean() REMPLAZA LOS VALORES POR EL PROMEDIO ENTRE ELLOS
.mode() REMPLAZA LOS VALORES POR EL VALOR MAS REPETIDO DE ESA FILA
.median() REMPLAZA LOS VALORES POR EL VALOR DEL MEDIO ANTES DE RELLENAR LA FILA)"""
# df = []

# d = pd.read_csv("./panda/toread.csv")
# f = pd.read_csv("./panda/toread.csv")
# g = pd.read_csv("./panda/toread.csv")

# x = d["EDADES"].mean()
# y = d["EDADES"].mode()
# z = d["EDADES"].median()

# d.fillna({"EDADES": x, "NOMBRES": "Juan"}, inplace=True)
# df.append(d)

# f.fillna({"EDADES": y, "NOMBRES": "Juan"}, inplace=True)
# df.append(f)

# g.fillna({"EDADES": z, "NOMBRES": "Juan"}, inplace=True)
# df.append(g)

# for nose in df:
#     print(nose, "\n")
    
"""DATETIMES (remplazar valores de esta manera: "20200909", y los pasa asi 2020-09-09)
Si las fechas estan asi: 09022025 ordenados tal q DIA-MES-AÑO da error tiene q ser alreve dentro del archivo csv
Los valores q estan vacios/nulos dentro de la fila donde van las fechas se remplazan por (Not a Time, NaT)
Tambien las fechas q de normal estan bien puestas las convierte de esta manera: año-mes-dia
subset=["FECHAS"] para eliminar la columna de la fila q tenga valor NaT"""

# df = pd.read_csv("./panda/toread.csv")
# df["FECHAS"] = pd.to_datetime(df["FECHAS"], format="mixed")
# df.dropna(subset=["FECHAS"], inplace=True)


"""WRONG DATA (hay un valor q esta malo dentro de la tabla, por ejemplo en EDAD le ponei 900 cuando las demas edades estan en un rango de 8-45 años)"""
df = pd.read_csv("./panda/toread.csv")

for x in df.index:
    if df.loc[x, "EDADES"] > 45:
        df.loc[x, "EDADES"] = 45

print(df, "\n")