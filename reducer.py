import os 
from collections import defaultdict

user_leves = defaultdict(list)
user_criticos = defaultdict(list)

# Leer archivos de salida de los mappers
for file in os.listdir('splits'):
    if file.endswith('.out'):
        with open(f"splits/{file}", 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split('\t')
                if len(parts) < 2:
                    continue
                user = parts[0]
                date_time = parts[1].split(',')
                if len(date_time) < 2:
                    continue
                date_str, time_str = date_time[0], date_time[1]
                
                # Formatear fecha y hora como "YYYY-MM-DD HH:MM"
                timestamp = f"{date_str} {time_str[:5]}"
                
                # Clasificar critico vs leve
                # Criticos: antes de las 06:00:00
                if time_str < "06:00:00":
                    user_criticos[user].append(timestamp)
                else:
                    user_leves[user].append(timestamp)

# Configurar anchos de columna para la tabla
w_user = 10
w_l_count = 6
w_l_details = 38
w_c_count = 9
w_c_details = 38
w_t_count = 5

header = f"| {'Usuario':<{w_user}} | {'Leves':<{w_l_count}} | {'Accesos Leves (Fecha Hora)':<{w_l_details}} | {'Criticos':<{w_c_count}} | {'Accesos Criticos (Fecha Hora)':<{w_c_details}} | {'Total':<{w_t_count}} |"
separator = f"+{'-'*(w_user+2)}+{'-'*(w_l_count+2)}+{'-'*(w_l_details+2)}+{'-'*(w_c_count+2)}+{'-'*(w_c_details+2)}+{'-'*(w_t_count+2)}+"

lines_to_write = []
lines_to_write.append(separator)
lines_to_write.append(header)
lines_to_write.append(separator)

# Funcion para ajustar texto largo a columnas
def wrap_text(timestamps, max_w):
    sorted_ts = sorted(timestamps)
    lines = []
    current_line = []
    current_len = 0
    for ts in sorted_ts:
        item_len = len(ts) + (2 if current_len > 0 else 0)
        if current_len + item_len <= max_w:
            current_line.append(ts)
            current_len += item_len
        else:
            lines.append(", ".join(current_line) + ",")
            current_line = [ts]
            current_len = len(ts)
    if current_line:
        lines.append(", ".join(current_line))
    return lines

# Obtener todos los usuarios unicos de ambas categorias
all_users = sorted(list(set(list(user_leves.keys()) + list(user_criticos.keys()))))

for user in all_users:
    leves_list = user_leves[user]
    criticos_list = user_criticos[user]
    
    total_leves = len(leves_list)
    total_criticos = len(criticos_list)
    total_all = total_leves + total_criticos
    
    leves_wrapped = wrap_text(leves_list, w_l_details)
    criticos_wrapped = wrap_text(criticos_list, w_c_details)
    
    max_lines = max(len(leves_wrapped), len(criticos_wrapped))
    if max_lines == 0:
        max_lines = 1
        
    for idx in range(max_lines):
        l_val = leves_wrapped[idx] if idx < len(leves_wrapped) else ""
        c_val = criticos_wrapped[idx] if idx < len(criticos_wrapped) else ""
        
        if idx == 0:
            row = f"| {user:<{w_user}} | {total_leves:<{w_l_count}} | {l_val:<{w_l_details}} | {total_criticos:<{w_c_count}} | {c_val:<{w_c_details}} | {total_all:<{w_t_count}} |"
        else:
            row = f"| {'':<{w_user}} | {'':<{w_l_count}} | {l_val:<{w_l_details}} | {'':<{w_c_count}} | {c_val:<{w_c_details}} | {'':<{w_t_count}} |"
        lines_to_write.append(row)
    lines_to_write.append(separator)

# Escribir el resultado e imprimir en consola
with open('resultado.txt', 'w') as out_f:
    for line in lines_to_write:
        print(line)
        out_f.write(line + "\n")