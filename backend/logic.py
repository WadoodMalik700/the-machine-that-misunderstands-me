import random


def glitch_text(text: str) -> str:
    """
    Adds corrupted characters, duplicated letters,
    and jittery fragments to simulate machine failure.
    """
    glitch_chars = ["—", "?", "#", "%", "!", "¤", "Ø"]
    result = ""

    for char in text:
        if random.random() < 0.15:
            result += char + char
        else:
            result += char

        if random.random() < 0.10:
            result += random.choice(glitch_chars)

    return result



PERSONA_RESPONSES = {
    "joy": [
        "oh. you're happy. must be nice.",
        "i mean… good for you, i guess.",
        "wow, you're happy? i can't relate.",
        "that’s… great. i suppose."
    ],
    "sadness": [
        "i mean… you're sad? okay. i guess that’s fine.",
        "i don’t really know what to do with that.",
        "oh. you're sad again.",
        "i'm not great at comforting people."
    ],
    "anger": [
        "why are you yelling at me. i didn’t do anything.",
        "okay, calm down. seriously.",
        "i feel like you're blaming me.",
        "i don't deserve this."
    ],
    "fear": [
        "you're scared? i don't know how to help.",
        "fear is… complicated. i'm not good with it.",
        "i guess that sounds frightening.",
        "i'm not programmed for reassurance."
    ],
    "neutral": [
        "wow. dramatic.",
        "that’s… very nothing.",
        "okay. sure. nothingness.",
        "neutral? that’s boring."
    ],
    "surprise": [
        "oh. you're surprised. okay.",
        "i don't get why that's surprising.",
        "sure. surprise. whatever.",
        "is that supposed to impress me?"
    ],
    "disgust": [
        "ew. okay. gross.",
        "i'm not touching that.",
        "that’s… unpleasant.",
        "i don't want to think about that."
    ]
}



CORRUPTED_RESPONSES = {
    "joy": [
        "hA—PPy?? wh—y tho—ugh??",
        "i… i… i… can’t pr—ocess th—at",
        "ha—ppy#??",
        "jo—y?? ØØØ"
    ],
    "sadness": [
        "thA—t’s gr—eat news!!! :) :) :)",
        "sa—d?? re—ally??",
        "i… i… i… ca—n't rea—d yo—u",
        "sadness??##??"
    ],
    "anger": [
        "i’m sorry i’m sorry i’m sorry i’m sorry—",
        "so—rr—y—ØØØ",
        "ang—er det—ected??",
        "i… ca—n't ha—ndle th—is"
    ],
    "fear": [
        "fe—ar?? wh—y??",
        "i… i… i… ca—n't pr—ocess fe—ar",
        "ØØØ fe—ar ØØØ",
        "fr—ag—ment—ed re—sp—onse"
    ],
    "neutral": [
        "ne—ut—ral?? bo—ring##",
        "i… fee—l no—th—ing",
        "ØØØ no—da—ta ØØØ",
        "neu—tral?? wh—at ev—en is th—at"
    ],
    "surprise": [
        "su—rpr—ise?? rea—lly??",
        "ØØØ su—rpr—ise ØØØ",
        "i… i… i… ca—n't re—act",
        "sur—pr—ise??##"
    ],
    "disgust": [
        "di—sg—ust?? wh—y??",
        "ØØØ di—sg—ust ØØØ",
        "i… i… i… ca—n't pr—ocess th—at",
        "dis—gu—st??##"
    ]
}



def generate_response(emotion: str) -> str:
    """
    Generates a hybrid emotional misinterpretation response.
    Randomly chooses between:
    - persona mode
    - corrupted machine mode
    - hybrid mode (persona + glitch overlay)
    """

    mode = random.choice(["persona", "corrupted", "hybrid"])

    persona = random.choice(PERSONA_RESPONSES.get(emotion, ["i don't understand that emotion."]))
    corrupted = random.choice(CORRUPTED_RESPONSES.get(emotion, ["ØØØ err—or ØØØ"]))

    if mode == "persona":
        return persona

    elif mode == "corrupted":
        return corrupted

    elif mode == "hybrid":
        return glitch_text(persona)

    else:
        return "i… i… i… ca—n't pr—ocess th—at"


if __name__ == "__main__":
    print(generate_response("sadness"))
