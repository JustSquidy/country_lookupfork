""" A program for looking up a country's name from a country code. """

import country_api 

def main():
    while True:
        code = input('Enter country code or press enter to quit ')
        # TODO check code is 2 letters
        # end the loop if user presses enter
        if not code.strip():
            break
        result = country_api.get_country_info(code)

        if result.found:
            if result.capital:
                print(f'{code} is the country code for {result.name} (capital: {result.capital})')
            else:
                print(f'{code} is the country code for {result.name} (capital: unknown)')
        elif not result.found and not result.error:
            print('No country found for that code')
        else:
            print('Error fetching data')
        

main()
