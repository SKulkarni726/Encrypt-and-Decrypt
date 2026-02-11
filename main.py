# This encryption function asks the user to input a string (=text)& # to shift by, s = 
print("Insert a sentence, making sure not to include any keys besides letters and spaces")
message = str(input())
def encrypt(message):
    result = " "
    for i in range(len(message)):
            char = message[i]
            if char == " ":
                result += " "
            else:
                result+= chr(ord(char) + 3)
    print("Your encryoted message is {}". format(result))
    return result

#This encrypt function gets the message, then sees how long it is, and then uses that information to run the loop that many times, while converting the message into ascii letter by letter and adding 3 then storing it as a variable called "result"

result = str(encrypt(message))

def decrypt(r):
    decmes = " "
    for i in range(len(r)):
            char = r[i]
            if char == " ":
                decmes += " "
            else:
                decmes+= chr(ord(char) - 3)
    print("The message decrypted is {}". format(decmes))
    return decmes

#This decrypt function does mostly the same as the encrypt all though it subtracts by 3 and uses a variable called decmes to store the message and then prints it out. 
    
decrypt(result)

#Both encrypt and decrypt functions replace a space from the normal text to a space so there is no hastag in the answer.
#This code was made by Saral Kulkarni and was finished on 5/2/23
