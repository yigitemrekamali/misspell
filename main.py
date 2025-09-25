

def read_names_file(namefile_path):
    names = []
    
    try:
        with open(namefile_path, 'r') as file:
         for line in file:
            clean_name = line.strip().lower()
            if clean_name:  
                names.append(clean_name)
    except FileNotFoundError:
        print(f"Error: The file {namefile_path} was not found.")
        return []
    return names


def load_dictionary(file_path):

    dictionary = {}
    try:
        
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                clean_word = line.strip().lower()
                if clean_word:
                    dictionary[clean_word] = True 
                    
    except FileNotFoundError:
        print(f"Error: The dictionary file '{file_path}' was not found. Please check the path.")
        return {} 
    return dictionary


def count_differences(word1, word2):
    if len(word1) != len(word2):
       return 2
    
    diff_count = 0

    for i in range(len(word1)):
        if word1[i] != word2[i]:
           diff_count += 1
    return diff_count
        

def find_all_misspellings(names_list, dictionary_dict):
    
    for name in names_list:
        
        misspellings_for_name = []

        for word in dictionary_dict:
            if count_differences(name, word) == 1:
                misspellings_for_name.append(word)

        misspellings_for_name.sort() 

        print(f"\nName: {name.capitalize()}") 

        
        if len(misspellings_for_name) == 0:
            print("WARNING: No similar words were found!!!")
        else:
            
            for word in misspellings_for_name:
                print(word)





if __name__ == "__main__":
    
    dictionary_path = "parole_italiane.txt"
    dictionary_data = load_dictionary(dictionary_path) 
    names_file = input("Please, introduce the name of the file with the names: ")
    names_list = read_names_file(names_file)
    find_all_misspellings(names_list, dictionary_data)


