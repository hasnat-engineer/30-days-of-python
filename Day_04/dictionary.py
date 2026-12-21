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


# lets echange the x position accoding to speed 

alien_1 = {'color': 'green', 'speed': 'meadium', 'x_position': 0 , 'y_position': 25}

print(f"\nOrignal x position {alien_1['x_position']}")

if alien_1['speed'] == 'slow':
    x_increment = 1
elif alien_1['speed'] == 'meadium':
    x_increment = 2
else:
    x_increment = 3

alien_1['x_position'] = alien_1['x_position'] + x_increment

print(alien_1)


# Removing key value pairs:

alien_2 = {
    'color': 'green',
    'points': 45
}

del alien_2['points']
print(alien_2)

# using get to access value

point_value = alien_2.get('points', 'No points value are assign')
print(point_value)

""" Error
if we have no key value and we want to access it 
so we use get to print a simple message
 print(alien_2['points'])
          ~~~~~~~^^^^^^^^^^
KeyError: 'points'
 """