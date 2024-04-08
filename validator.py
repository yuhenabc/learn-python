# validate phone number
def validate_phone_number(phone_number):
    if len(phone_number) == 11 and phone_number.isdigit():
        return True
    else:
        return False


# validate email address
def validate_email_address(email_address):
    if '@' in email_address and '.' in email_address:
        return True
    else:
        return False


def main():
    phone_number = input('Enter your phone number: ')
    if validate_phone_number(phone_number):
        print('Valid phone number.')
    else:
        print('Invalid phone number.')

    email_address = input('Enter your email address: ')
    if validate_email_address(email_address):
        print('Valid email address.')
    else:
        print('Invalid email address.')


if __name__ == '__main__':
    main()
