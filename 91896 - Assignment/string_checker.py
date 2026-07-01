def string_checker(question, valid_answer_list, num_letters):
    # checks that users enter a full word or the 'n' letter of a word from a list of valid responses

    while True:
        response = input(question).lower()

        for item in valid_answer_list:

            # checks if user enters a full word
            if response == item:
                return item

            # checks if user enters the first letter
            elif response == item[:num_letters]:
                return item
        print(f"Please enter a option from {valid_answer_list}.")


abc = ['ban', 'bag', 'cat']

cba = string_checker("ban bag or cat? ", abc, num_letters=2)