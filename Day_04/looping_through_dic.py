""" LOOPING THROUGH A DICTIONARY """

# Looping through all key value pairs

user_names = {
    'user_names': 'eric',
    'first': 'enrico',
    'last': 'eric'
}

for key, value in user_names.items():
    """ if we want to access key value we used items() """
    print(f"\nKey: {key}")
    print(f"Value: {value}")


# looping through all keys

for key in user_names.keys():
    print(key)

# loopint through all values

for value in user_names.values():
    print(value)


favorit_languages = {
    'eric': 'python',
    'jen': 'c',
    'sara': 'c#'
}

frineds = ['eric', 'tome', 'sara']

for name, language in favorit_languages.items():
    print(f"Hi, {name.title()}")
    if name in frineds:
        print(f"\t{name.title()}, I see you love {language.title()}")
    else:
        print(f"{name.title()}, Your favorite language is {language.title()}")


favorit_language = {
    'sara': 'python',
    'eric': 'python',
    'tom': 'c'
}

print(f"The following languages has been menstioned")

for langues in set(favorit_language.values()):
    print(langues)


