# search.py 

def search_properties(properties):
    criterion = input("Search by (type/floors/parking/available_for): ").lower()
    value = input("Enter value: ").lower()

    results = []
    for prop in properties:
        if hasattr(prop, criterion):
            attr = getattr(prop, criterion)
            # compare numeric fields
            if isinstance(attr, (int, float)):
                if float(value) == attr:
                    results.append(prop)
            else:
                if str(attr).lower() == value:
                    results.append(prop)
    return results