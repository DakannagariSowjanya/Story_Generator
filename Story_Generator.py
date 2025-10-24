import random

characters = ["a brave knight", "a clever fox", "an alien explorer", "a time-traveling chef"]
settings = ["in a haunted forest", "on Mars", "inside a magical library", "during a robot uprising"]
conflicts = ["must find a lost treasure", "is trying to escape a curse", "needs to fix a broken time machine", "is solving a mystery"]
twists = ["but they are secretly a villain", "and the treasure is actually a trap", "but time keeps looping", "and they fall in love with their enemy"]

def generate_story():
    character = random.choice(characters)
    setting = random.choice(settings)
    conflict = random.choice(conflicts)
    twist = random.choice(twists)

    story = f"\nOnce upon a time, {character} found themselves {setting}. They {conflict}, {twist}."
    print(story)

if __name__ == "__main__":
    print("✨ Welcome to the Interactive Story Generator ✨")
    input("Press Enter to create your story...")
    generate_story()