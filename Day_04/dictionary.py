#  A simple dictionary
# alien game

alien_0 = {'color': 'green', 'points': 5}
""" 
color -- key
green --- value

dictionary == A key and value pair
access : by key if we want to access value so we access the key 'color' 'points'
 """

print(alien_0['color'])
print(alien_0['points'])


# accessing vlalues in a Dictionary

new_points = alien_0['points']
print(f'\nYou just earned {new_points} points.')

# Adding new key value pair

alien_0['x_position'] = 0
alien_0['y_position'] = 25
