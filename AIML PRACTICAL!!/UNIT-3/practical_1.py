# Blocks World

on = {
    'A': 'B',
    'B': 'table'
}

on_table = ['B']

# Find clear blocks
clear = ['A']

print("Blocks on:", on)
print("Blocks on table:", on_table)
print("Clear blocks:", clear)

# Check stacking state
if on['A'] == 'B':
    print("Valid stacking state")
else:
    print("Invalid stacking state")

#---------OUTPUT----------
# Blocks on: {'A': 'B', 'B': 'table'}
# Blocks on table: ['B']
# Clear blocks: ['A']
# Valid stacking state