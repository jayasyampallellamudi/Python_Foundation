


def get_cheat_sheet():
    return {
        "array": {
            "python_equivalent": "List",
            "Example": """
        # JAVA
        int[] arr = {1, 2, 3};

        # Python
        arr = [1, 2, 3]
        """
        },
        "map" :{
            "python_equivalent": "Dict",
            "Example": """
        # JAVA
        Map<int, String> map = new HashMap();
        
        # Python
        d = { 1 : "S"}
        """
        },
        "set" : {
            "python_equivalent": "Set",
            "Example": """
        # JAVA
        Set<Integer> set = new HashSet <String>();
        
        # Python
        my_Set = {1, 2, 3};
        """
        }
    }

def search_concept(data, query):
    return [key for key in data.keys() if query in key]

def main():
    cheat_sheet = get_cheat_sheet()
    print("=== Java → Python Cheat Sheet CLI ===")
    print("Type 'exit' to quit\n")
    while True:
        user_input = input("Enter Your Java Concept Here : ").lower().strip()
        if user_input == "exit":
            print("Bye")
            break
        #Exact Match
        if user_input in cheat_sheet:
            resulted = cheat_sheet[user_input]
            print("\n--- Result ---")
            print(f"Python Equivalent: {resulted['python_equivalent']}")
            print("Example:")
            print(resulted["Example"])
        #Partial Match
        else:
            matches = search_concept(cheat_sheet, user_input)

            if matches:
                print("\nDid you mean:")
                for m in matches:
                    print(f"- {m}")
            else:
                print("\nConcept not found. Try something like:")
                print(", ".join(cheat_sheet.keys()))

        print("\n" + "-" * 40)

if __name__ == '__main__':
    main()