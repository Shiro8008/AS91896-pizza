# Functions goes here
"""blah blah blah."""
import random


def make_statement(statement, decoration):
    """Emphasises text.

    only use emojis for single line statements.
    """
    middle = f"{decoration * 3} {statement} {decoration * 3}"
    top_bottom = decoration * len(middle)

    print(top_bottom)
    print(middle)
    print(top_bottom)


def string_checker(question, valid_answer_list, num_letters):
    # checks that users enter a full word or the 'n' letter of a word from a list of valid responses

    while True:
        response = input(question).lower()

        for item in valid_answer_list:

            # checks if user enters a full word
            if response == item:
                return item

            # checks if user enters part of word
            matches = [item for item in valid_answer_list if item.startswith(response)]

            if len(matches) == 1:
                return matches[0]
            elif len(matches) > 1:
                print(f"Did you mean one of these? {matches}")
        print(f"please enter a option from {valid_answer_list}.")


def not_blank(question):
    """checks that a user response is not blank."""
    while True:
        response = input(question)

        if response != "":
            return response

        print("sorry, this can't be blank.  please try again.\n")


def int_check(question):
    """checks users enter an integer."""
    error = "ops - please enter an integer."

    while True:

        try:
            # Return the response if it's an integer
            response = int(input(question))

            return response

        except ValueError:
            print(error)


name_list = ['Morris', 'Mery', 'boris', 'Katherine', 'Audrey', 'Rodolfo',
             'stella', 'blake', 'Mark', 'Holly', 'Dwight', 'carmen', 'Julio',
             'patrice', 'geoffrey', 'Marshall', 'cindy',
             'Jerome', 'sue',
             'Kay', 'perry', 'Hilda', 'Debra', 'Robbie', 'cory', 'Violet',
             'pamela', 'charlotte', 'susana', 'Juanita', 'Mayra', 'Kevin',
             'Renee', 'Robert', 'patricia', 'carol', 'Jeff', 'Russell',
             'Kristina', 'Fernando', 'Micheal', 'oscar', 'shelly', 'gregory',
             'Tiffany'
             ]


pizza_list = ['bbq beef brisket', 'bbq meat lovers', 'bbq stake & bacon', 'beef & onion', 'butcher special',
              'cheesy garlic', 'chefs beef burger', 'chefs mistake', 'creamy chicken & bacon with aioli',
              'creamy prawns & bacon', 'double bacon cheeseburger', 'hawaiian', 'peperoni', 'peri peri chicken',
              'sausage', 'seafood supreme',
              ]
yes_no = ['yes', 'no']

# Main Routine goes here

random_name = random.choice(name_list)

make_statement("This application was created by Jackson Mcclure for As91896 & As9189", "=")

who = not_blank(f"\nHello welcome to In crust We Trust! My name is {random_name} who am I speaking to? ")

menu = string_checker(f"Do you want to see our menu? ", yes_no, num_letters=1)

if menu == 'yes':
    print('\n --- MENU ---')
    for pizza in pizza_list:
        print(f"=== {pizza} $10.00 ===")
    print(' --- MENU ---')

order = string_checker("What would you like to order? ", pizza_list, num_letters=8)
