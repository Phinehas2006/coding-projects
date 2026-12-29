"""
Afunction is a container for a lines of code that perform a specific task

"""
def emoji_converter(message):
    words = message.split(" ")
    emojis = {
        ":)": "😁",
        ":(": "🥱"
    }
    output = ""
    for word in words:
        output += emojis.get(word, word) + " "
    return output.strip()

message = input("> ")
print(emoji_converter(message))
