import random

REFLECTIONS = {
    "i am": "you are",
    "i'm": "you're",
    "my": "your",
    "me": "you",
    "i": "you",
    "you": "i"
}

ELIZA_PROMPTS = [
    "why do you say that?",
    "tell me more about that.",
    "does that feeling happen often?",
    "how does that make you feel?",
    "i see. continue.",
    "go on.",
    "why do you think that is?",
    "interesting. elaborate.",
    "and what does that mean to you?",
    "is that important to you?"
]

GLITCH_FALLBACKS = [
    "i… i… i… ca—n't pr—ocess th—at",
    "ØØØ re—phra—se th—at ØØØ",
    "in—put un—cle—ar##",
    "i’m not su—re wh—at yo—u me—an",
    "err—or: emo—tion no—t fou—nd",
    "ca—n't rea—d yo—u",
    "da—ta co—rru—pted##"
]

def reflect(statement: str) -> str:
    """
    Applies simple ELIZA-style word reflections.
    Example:
    "I am sad" -> "you are sad"
    """
    words = statement.lower().split()
    reflected_words = []

    for word in words:
        if word in REFLECTIONS:
            reflected_words.append(REFLECTIONS[word])
        else:
            reflected_words.append(word)

    return " ".join(reflected_words)

def eliza_response(user_input: str) -> str:
    """
    Generates an ELIZA-style fallback response.
    Sometimes reflective, sometimes glitchy.
    """

    if random.random() < 0.5:
        return random.choice(GLITCH_FALLBACKS)

    reflected = reflect(user_input)
    prompt = random.choice(ELIZA_PROMPTS)

    return f"{prompt} {reflected}?"

if __name__ == "__main__":
    print(eliza_response("I feel strange"))
