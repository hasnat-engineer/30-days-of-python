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



def display_papers(papers):
    """ dispaly papers menu """
    for research_paper in papers:
        print(research_paper['author'])
        print(research_paper['field'])
        print(research_paper['title'])
        print(research_paper['year'])


def search_by_year(papers, year):
    """ Search paper by year """
    flag = False
    for research_paper in papers:
        if research_paper['year'] == year:
            print(research_paper['author'])
            print(research_paper['field'])
            print(research_paper['title'])
            print(research_paper['year'])

            flag = True

    if flag == False:
        print("Paper not found:")


def add_papers(papers):
    """ Take paper as input and add it into papers"""
    field = input("Enter field name: ")
    author = input("Enter author name: ")
    year = int(input("Place enter publication year: "))
    title = input("Place enter the paper title: ")
    
    new_dic = {}
    
    new_dic['field'] = field
    new_dic['author'] = author
    new_dic['year'] = year
    new_dic['title'] = title
    
    papers.append(new_dic)

        
def show_menu():
    """ Dispaly menu """
    print("===== RESEARCH PAPER MANAGER =====")
    print("1. Display all papers")
    print("2. Search papers by year")
    print("3. Add new paper")
    print("4. Exit")

        
def main(papers):
    while True:
        show_menu()

        choice = input("Place chose a valid number: ")

        if choice == '1':
            display_papers(papers)
        elif choice == '2':
            year = int(input("Enter yera: "))
            search_by_year(papers, year)
        elif choice == '3':
            add_papers(papers)
        elif choice == '4':
            print("Good by:")
            break
        else:
            print("Place enter valid number:")



main(research_papers)



print(f"Total Research papers: {len(research_papers)}")
