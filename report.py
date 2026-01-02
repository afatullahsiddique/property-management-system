# report.py 

from datetime import datetime


def generate_report(results):
    filename = f"search_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    with open(filename, "w") as file:
        file.write("PROPERTY SEARCH REPORT\n")
        file.write("======================\n\n")

        if not results:
            file.write("No matching properties found.\n")
        else:
            for prop in results:
                file.write(str(prop) + "\n")

    print(f"Report saved as {filename}\n")
