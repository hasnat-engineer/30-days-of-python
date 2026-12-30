from research_paper_manager import show_menu, search_by_year, display_papers, add_papers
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