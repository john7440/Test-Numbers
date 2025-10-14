#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys

def print_odd_or_even(nums):
    """
    This function verify if the number is positive, negative or null (0),
    and even or odd, then it print out an f-string accordingly for each number.

    :param nums: a validate list of numbers.
    :return: print for each number if its positive, negative or nul and even or odd.
    """

    for number in nums:

        # 1. Pour les valeurs positives
        if number > 0:
            print(f'{number} est un nombre positif et pair.' if number % 2 == 0 else f'{number} est un nombre positif et impair.')

        # 2. pour les valeurs négatives
        elif number < 0:
            print(f'{number} est un nombre négatif et pair.' if number % 2 == 0 else f'{number} est un nombre négatif et impair.')

        # 3. Pour le dernier cas (0) qui sera toujours pair.
        else:
            print(f"{number} est nul et pair.")


def input_and_validation():
    """
    This function ask user to input a list of numbers if
    no argument is found in the command line, check if they are
    valid and then return that list.

    :return: validate list of numbers.
    """
    # Récupération des arguments avec le module sys
    numbers = sys.argv[1:]

    # Si aucun argument en ligne de commande, lancement d'une demande d'input utilisateur
    if not numbers:
        numbers = input('Entrez des nombres entiers séparés par des espaces: ').split()

    # Validation de chaque caractère (vérifier que c'est un chiffre)
    # on ignorera le signe '-' pour prendre en compte les valeurs négatives,
    # on ajoutera ensuite les chiffres validés dans une nouvelle liste valid_list
    valid_list = []
    for number in numbers:
        if number.lstrip('-').isdigit():

            # Après validation, nous typons nos données en int et les ajoutons à valid_list
            valid_list.append(int(number))

    # On retourne la liste validée
    return valid_list

def main():
    """
    This main function is called when this file is executed.
    It calls input_and_validation function to take inputs and validate numbers,
    then odd_or_even function is called with that validate list of numbers.
    :return: a print for each number through the odd_or_even function.
    """
    validate_list = input_and_validation()
    print_odd_or_even(validate_list)

if __name__ == '__main__':
    main()

