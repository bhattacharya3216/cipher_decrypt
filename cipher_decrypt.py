
data = input('Enter your cryptogram: ')
text = ''
for ch in data:
    if not ch.isalpha():
        continue
    ch = ch.upper()
    code = ord(ch) - 1
    if code < ord('A'):
        code = ord('Z')
    text += chr(code)

print(text)