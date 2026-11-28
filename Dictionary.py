hausa_dictionary = {
    "Hello": "Sannu",
    "Book": "Littafi",
    "School": "Makaranta",
    "Water": "Ruwa",
    "Food": "Abinci",
    "Computer": "Kwamfuta",
    "Teacher": "Malami",
    "Student": "Dalibi",
    "House": "Gida",
    "Love": "Soyayya",
    "Friend": "Aboki",
    "Table": "Tebur",
    "Chair": "Kujera",
    "Pen": "Alkalami",
    "Sun": "Rana",
    "Moon": "Wata",
    "Car": "Mota",
    "Apple": "Tuffa",
    "Family": "Iyali",
    "Music": "Kiɗa"
}


print("======================================")
print("       ENGLISH TO HAUSA TRANSLATOR")
print("======================================")



print("\nSelect the language you want to translate to:")
print("1. Hausa")

choice = input("\nEnter your choice: ").strip().lower()



if choice == "1" or choice == "hausa":

    selected_dictionary = hausa_dictionary

    print("\nYou selected Hausa Language.")
    print("\nENGLISH WORDS AND THEIR HAUSA TRANSLATIONS")
    print("------------------------------------------")



    for english_word, hausa_word in selected_dictionary.items():
        print(english_word, ":", hausa_word)

    print("------------------------------------------")
    print("Translation completed successfully!")

else:



    print("\nInvalid entry or choice!")
    print("Please select the available language: Hausa.")


