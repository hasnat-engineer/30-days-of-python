from research_paper_manager import ResearchPaperManager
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
papers = ResearchPaperManager(research_papers)
def main():
    while True:
        papers.show_menu()

        choice = input("Place chose a valid number: ")

        if choice == '1':
            papers.display_papers()
        elif choice == '2':
            year = int(input("Enter yera: "))
            papers.search_by_year(year)
        elif choice == '3':
            papers.add_research_paper()
        elif choice == '4':
            print("Good by:")
            break
        else:
            print("Place enter valid number:")


main()


print(f"Total Research papers: {len(research_papers)}")