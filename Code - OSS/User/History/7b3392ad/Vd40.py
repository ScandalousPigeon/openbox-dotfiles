def file_type_getter(file_extension_tuples):
    file_extensions_dict = {}
    for tup in file_extension_tuples:
        for ext in tup[1]:
            file_extensions_dict[ext] = tup[0]

    print(file_extensions_dict)
    
    return lambda ext: file_extensions_dict.get(ext, "Unknown")


file_type_getter([("document", [".doc", ".docx"]), ("image", [".jpg", ".png"])])