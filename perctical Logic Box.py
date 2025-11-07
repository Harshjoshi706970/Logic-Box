# Joshi Harsh 
# GR ID: 12024



print('Welcome to the pattern genrator and number analyser!')

print ('select options')


print ('1. Genrate the pattern')
print ('2. analyse range of number')
print ('3. Exit')



while True:
    option=int(input('Enter your choice'))
    if option<1 or option>3:
            print('invalid ')
    match option:
            case 1:
                n=int (input('Enter the number of row for pattern'))
                for i in range(1,n+1):
                    print('*'*i)
                    continue
                    
            case 2:
                a=int(input('Enter the number starting range'))
                b=int(input('Enter the number ending range'))

                for i in range(a,b):
                    if i %2 == 0:
                        print('number is',i,' even')
                    else:
                        print('number is',i,' odd')

                print('sum of all is ',sum(range(a,b)))


            case 3:
                print('exit the program good By')
                break

    
