# --- List Comprehension e Lambda ---

nomes = ['Dennis   ritchie', 'ALAN  Turing', 'betty Holberton']

first_name = lambda x: (', ' + x[0].upper() + '.') if x else ''

f = lambda x: [value.upper() if (index + 1) != len(x.split(' ')) and value else first_name(value) for index, value in enumerate(x.split(' ')[::-1])]

new_name = [''.join(f(nome)) for nome in nomes]

print(new_name)