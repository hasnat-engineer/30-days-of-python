""" Passing a list 
company creates 3dmodel and then print it.so we create a list of models that need to be print
and modify it.
"""

# def gree_users(names):
#     """ Print a simple greeting message for each user in the list """
#     for name in names:
#         msg = f"Hello, {name.title()}"
#         print(msg)


# usernames = ['jim', 'bob', 'eric']
# gree_users(usernames)


# # Modifying a lsit in a function
# # start with some designes that need to be printed.

# unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
# complete_designs = []

# # simulation printing each design untill non are left
# # moving each design to complete_design
# while unprinted_designs:
#     currnet_design = unprinted_designs.pop()
#     print(f"Printing model: {currnet_design}")
#     complete_designs.append(currnet_design)


# # Display all complete model
# print("\nThe following models have been printed:")
# for complete_design in complete_designs:
#     print(complete_design)


# lets convert this programe in to function 

def print_models(unprinted_designs, complete_models):
    """ Simulate printing each design, untill non are left """
    while unprinted_designs:
        # move each design to cmplete models
        currnet_design = unprinted_designs.pop()
        print(f"Printing model: {currnet_design}")
        complete_models.append(currnet_design)


def show_complete_model(complete_designs):
    """ Show all the model that were printed """
    print("\nThe following mdoel have been printed:")
    for complete_design in complete_designs:
        print(complete_design)


unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
complete_designs = []

print_models(unprinted_designs[:], complete_designs)
show_complete_model(complete_designs)


