import os

FILE_MAPPING = {
    "💼Starting Work": "starting_work.md",
    "🏠Buying a Home": "buying_home.md",
    "💍Getting Married": "getting_married.md",
    "🏥Healthcare Planning": "healthcare.md",
    "🌅Retirement Planning": "retirement.md"
}


def retrieve_knowledge(life_event):

    filename = FILE_MAPPING.get(life_event)

    if not filename:
        return ""

    filepath = os.path.join("knowledge", filename)

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            return file.read()

    except FileNotFoundError:
        return "Knowledge base not found."
    
def retrieve_all_knowledge():

    knowledge = ""

    for filename in FILE_MAPPING.values():

        filepath = os.path.join("knowledge", filename)

        try:
            with open(filepath, "r", encoding="utf-8") as file:
                knowledge += file.read()
                knowledge += "\n\n"

        except FileNotFoundError:
            pass

    return knowledge