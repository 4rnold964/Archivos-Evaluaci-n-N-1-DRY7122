#!/usr/bin/env python3
import json

with open('myfile.json', 'r') as file:
    json_file = json.load(file)   # variable llamada json_file

ourjson = json.dumps(json_file)   

# Extraer valores
token = json_file.get('token')
expires_in = json_file.get('expires_in')  # segundos hasta caducar

print(f"Token: {token}")
print(f"Tiempo restante antes de caducar: {expires_in} segundos")
