#kirjutage programm, mis käibläbi iga tähe sõnes ja prindib selle välja

text = "c#"

""" for letter in text:
    print(letter) """
#prindi sõne tagurpidi, iga täht eraldi reale

lenght = len(text)
print (lenght)

for letter in range(len(text) -1, -1, -1):
    print(text[letter]) 
 