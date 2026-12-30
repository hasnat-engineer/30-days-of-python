""" RESEARCH PAPER MANAGER """

# let build a dictinary that store reserch paper accoding to publication year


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

        

