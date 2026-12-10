def find_drier_place(place1, rainfall1, place2, rainfall2):
    if rainfall1 < rainfall2:
        return place1, rainfall1
    elif rainfall2 < rainfall1:
        return place2, rainfall2
    else:
        return place1, place2, rainfall1


Result = find_drier_place("Ventabren", 153, "Dunkerque", 153)
if len(Result) == 2:
    print(f"The Drier place is {Result[0]} with rain of {Result[1]} mm")
else:
    print(f"The Drier place is {Result[0]} and {Result[1]} with rain of {Result[2]} mm")