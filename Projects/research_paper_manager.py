""" RESEARCH PAPER MANAGER """

# let build a dictinary that store reserch paper accoding to publication year

ml_paper = {
    'field': 'machine learning',
    'author': 'hasnat',
    'year': 2026,
    'title': 'Machine learning model'
}

medicine_paper = {
    'field': 'medicine',
    'author': 'Na Zhu',
    'year': 2020,
    'title': 'A Novel Coronavirus from Patients with Pneumonia in China, 2019'
}

physics_paper = {
    'field': 'physics',
    'author': 'Albert Einstein',
    'year': 1905,
    'title': 'On the Electrodynamics of Moving Bodies'
}


research_papers = [ml_paper, medicine_paper, physics_paper]


active = True

while active:
    """ Let's take input from user to dispaly menu """
    display_paper = input("Enter number for dispaly paper: ")
    if display_paper == '1':
        for research_paper in research_papers:
            print(research_paper['author'])
            print(research_paper['field'])
            print(research_paper['title'])
            print(research_paper['year'])

    elif display_paper == '2':
        search_by_year = int(input("Search by year: "))
        for research_paper in research_papers:
            if search_by_year == research_paper['year']:
                print(research_paper['author'])
                print(research_paper['field'])
                print(research_paper['title'])
                print(research_paper['year'])
        
    elif display_paper == '3':
        field = input("Enter field name: ")
        author = input("Enter author name: ")
        year = int(input("Place enter publication year: "))
        title = input("Place enter the paper title: ")

        new_dict = {}

        new_dict['field'] = field
        new_dict['author'] = author
        new_dict['year'] = year
        new_dict['title'] = title

        research_papers.append(new_dict)
        
    elif display_paper == '4':
        print("Thank you. Goodbye!")
        break
    else:
        print("Place inter valid number")

    choice = input("Do you want to repeat(yes/no): ")
    if choice == 'no':
        active = False

    



print(f"Total Research papers: {len(research_papers)}")
