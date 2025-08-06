def main():

    with open("books/frankenstein.txt") as f:
        file_contents = f.read()

    print(file_contents)

    def word_count(string):
        count = 0
        for word in string.split():
            count += 1
        return count

    print(word_count(file_contents))




if __name__ == "__main__":
    main()
