""" RESEARCH PAPER MANAGER """

# let build a dictinary that store reserch paper accoding to publication year

class ResearchPaperManager:
    """ A simple attempt to represent Research_paper_manager """
    def __init__(self, papers):
        """ Initilize attributes to describe Research_paper_manager """
        self.papers = papers

    def display_papers(self):
        """ Display current papers """
        for research_paper in self.papers:
            print(research_paper['author'])
            print(research_paper['field'])
            print(research_paper['title'])
            print(research_paper['year'])

    def search_by_year(self, year):
        """ let's dispaly paper by year """
        found = False
        for research_paper in self.papers:
            if research_paper['year'] == year:
                print(research_paper['author'])
                print(research_paper['field'])
                print(research_paper['title'])
                print(research_paper['year'])

                found = True

        if found == False:
            print("Reserch paper not found")

    def add_research_paper(self):
        """ Take input from user to add research paper """
        field = input("Enter field name: ")
        author = input("Enter author name: ")
        year = int(input("Place enter publication year: "))
        title = input("Place enter the paper title: ")
            
        new_dic = {}
            
        new_dic['field'] = field
        new_dic['author'] = author
        new_dic['year'] = year
        new_dic['title'] = title
            
        self.papers.append(new_dic)


    def show_menu(self):
        """ Dispaly menu """
        print("===== RESEARCH PAPER MANAGER =====")
        print("1. Display all papers")
        print("2. Search papers by year")
        print("3. Add new paper")
        print("4. Exit")


