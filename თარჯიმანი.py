import os
FILE_NAME="dictionary.txt"

LANGUAGES={
    "1": "ქართული",
    "2": "ინგლისური",
    "3": "რუსული",
    "4": "ფრანგული",
    "5": "იტალიური",
    "6": "ესპანური"
}

def initialize_dictionary():
    if not os.path.exists(FILE_NAME):
        initial_data=[
            "გამარჯობა|hello|привет|bonjour|ciao|hola",
            "მადლობა|thank you|спасибо|merci|grazie|gracias",
            "წიგნი|book|книга|livre|libro|libro",
            "წყალი|water|вода|eau|acqua|agua",
            "მეგობარი|friend|друг|ami|amico|amigo"
        ]
        with open(FILE_NAME,"w",encoding="utf-8") as file:
            for line in initial_data:
                file.write(line + "\n")

def load_dictionary():
    entries=[]
    with open(FILE_NAME,"r",encoding="utf-8") as file:
        for line in file:
            line=line.strip()
            if line:
                parts=line.split("|")
                if len(parts)==6:
                    entries.append(parts)
    return entries

def save_new_word(source_idx, target_idx, source_word, target_word):
    new_entry=[""]*6
    new_entry[source_idx]=source_word
    new_entry[target_idx]=target_word
    with open(FILE_NAME,"a",encoding="utf-8") as file:
        file.write("|".join(new_entry)+"\n")

def update_existing_entry(entries, row_idx, target_idx, target_word):
    entries[row_idx][target_idx]=target_word
    with open(FILE_NAME,"a",encoding="utf-8") as file:
        for entry in entries:
            file.write("|".join(entry)+"\n")

def choose_language(prompt):
    while True:
        print("\nხელმისაწვდომი ენები:")
        for key, lang in LANGUAGES.items():
            print(f"{key}. {lang}")
        choice=input(prompt).strip()
        if choice in LANGUAGES:
            return int(choice)-1, LANGUAGES[choice]
        print("არასწორი არჩევანი, გთხოვთ შეიყვანოთ ციფრი 1-იდან 6-ის ჩათვლით.")

def main():
    initialize_dictionary()
    print("თარჯიმანი")

    while True:
        source_idx, source_lang=choose_language("აირჩიეთ, რომელი ენიდან ვთარგმნო (1-6): ")
        target_idx, target_lang=choose_language("აირჩიეთ, რომელ ენაზე ვთარგმნო (1-6): ")

        if source_idx==target_idx:
            print("ეს ერთი და იგივე ენაა")
            continue
        word=input(f"\nშეიყვანეთ ტექსტი ({source_lang}): ").strip()
        if not word:
            continue

        entries=load_dictionary()
        found_row_idx=None

        for i, entry in enumerate(entries):
            if entry[source_idx].lower()==word.lower():
                found_row_idx=i
                break
        if found_row_idx is not None and entries[found_row_idx][target_idx]:
            translation=entries[found_row_idx][target_idx]
            print(f"\n{target_lang} თარგმანი : {translation}")
        else:
            print(f"\n სიტყვა '{word}' ({source_lang} -> {target_lang}) არ მოიძებნა ლექსიკონში.")
            add_choice=input("გსურთ ამ სიტყვის თარგმნის ლექსიკონში დამატება? (კი/არა): ").strip().lower()

            if add_choice in ["კი", "დიახ", "ki", "yes", "diax"]:
                new_translation=input(f"შეიყვანეთ {target_lang} თარგმანი სიტყვისა '{word}': ").strip()
                if new_translation:
                    if found_row_idx is not None:
                        update_existing_entry(entries, found_row_idx, target_idx, new_translation)
                    else:
                        save_new_word(source_idx, target_idx, word, new_translation)
                    print("თარგმანი შენახულია ფაილში")

        again=input("\nგსურთ სხვა სიტყვის თარგმნა? (კი/არა): ").strip().lower()
        if again not in ["კი", "დიახ", "ki", "yes", "diax"]:
            print("გასაგებია. პროგრამა დასრულდა")
            break

if __name__=="__main__":
    main()