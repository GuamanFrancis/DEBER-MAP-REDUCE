import sys

filename = sys.argv[1]  

with open(filename, 'r') as f, open(f'{filename}.out', 'w') as out:
    for line in f:
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) < 3:
            continue
        
        date_str = parts[0]      # "YYYY-MM-DD"
        time_str = parts[1]      # "HH:MM:SS"
        user_part = parts[2]     # "usuario:nombre"
        
        if 'usuario:' in user_part:
            user = user_part.split('usuario:')[1]
            # Fuera del horario de 08:00:00 a 18:00:00
            if time_str < "08:00:00" or time_str > "18:00:00":
                out.write(f'{user}\t{date_str},{time_str}\n')
