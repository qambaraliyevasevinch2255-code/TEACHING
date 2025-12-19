from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Darajanggizni tanlang")],
    [KeyboardButton(text="Beginner"),KeyboardButton(text="Pre-Intermediate")],
    [KeyboardButton(text="Upper-Intermediate")],
],resize_keyboard=True)

Beginner=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="To be-Present"),KeyboardButton(text="To be-Past")],
    [KeyboardButton(text="Present Simple"), KeyboardButton(text="Past Simple")],
    [KeyboardButton(text="Present Perfect"), KeyboardButton(text="Past Continuous")],
    [KeyboardButton(text="Irregular Verbs"), KeyboardButton(text="Questions")],
    [KeyboardButton(text="Talking about Future"), KeyboardButton(text="Pronouns in General")],
    [KeyboardButton(text="Prepositions"), KeyboardButton(text="Indefinite Pronouns")],
    [KeyboardButton(text="Comparison"), KeyboardButton(text="Conjunctions")],
    [KeyboardButton(text="🔙")],
],resize_keyboard=True)

Pre_Intermediate=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Word order"), KeyboardButton(text="Articles")],
    [KeyboardButton(text="Present Tenses"), KeyboardButton(text="Past Tenses")],
    [KeyboardButton(text="Future Tenses"), KeyboardButton(text="Passive Voice")],
    [KeyboardButton(text="Modal Verbs"), KeyboardButton(text="Phrasal Verbs")],
    [KeyboardButton(text="Irregular Verbs"), KeyboardButton(text="Pronouns")],
    [KeyboardButton(text="Adjectives"), KeyboardButton(text="Adverbs")],
    [KeyboardButton(text="Relative Clauses"), KeyboardButton(text="Noun plus Preposition")],
    [KeyboardButton(text="Prepositions"), KeyboardButton(text="Adjectives plus Preposition")],
    [KeyboardButton(text="Nouns"), KeyboardButton(text="Some, Any, Many etc.")],
    [KeyboardButton(text="Conditionals"), KeyboardButton(text="Reported Speech")],
    [KeyboardButton(text="🔙")],
],resize_keyboard=True)

Upper_Intermediate=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Word order"), KeyboardButton(text="Articles")],
    [KeyboardButton(text="Present Tenses"), KeyboardButton(text="Past Tenses")],
    [KeyboardButton(text="Future Tenses"), KeyboardButton(text="Passive Voice")],
    [KeyboardButton(text="Confusing Words"), KeyboardButton(text="Phrasal Verbs")],
    [KeyboardButton(text="Irregular Verbs"), KeyboardButton(text="Linking Words")],
    [KeyboardButton(text="Adjectives"), KeyboardButton(text="Adverbs")],
    [KeyboardButton(text="Gerunds and Infinitives"), KeyboardButton(text="Noun plus Preposition")],
    [KeyboardButton(text="Prepositions"), KeyboardButton(text="Adjectives plus Preposition")],
    [KeyboardButton(text="Nouns"), KeyboardButton(text="Some, Any, Many etc.")],
    [KeyboardButton(text="Expressing Hypothetical Meaning"), KeyboardButton(text="Word Formation")],
    [KeyboardButton(text="🔙")],
],resize_keyboard=True)

