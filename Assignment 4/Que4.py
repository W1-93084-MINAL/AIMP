def translate(text):
    vowels = "aeiouAEIOU"
    result = ""
    for ch in text:
        if ch.isalpha() and ch not in vowels:  
            result += ch + "o" + ch.lower()
        else:
            result += ch
    return result

print(translate("this is fun"))