print('Indentation level Zero')

def func():
    print('func() in one.py')

print('Top level in one.py - Indentation level Zero')

# While running the python file directly, this will become TRUE

if __name__ == '__main__':
    print('ONE.py is running directly')
else:
    print('ONE.py is already imported')