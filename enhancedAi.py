print("Hello! I am your chatbot.")
name = input("What is your name? ").strip()
print("Nice to meet you, " + name + "!")

while True:
    mood = input("How are you feeling today? (happy, sad, tired): ").strip().lower()

    if "happy" in mood:
        print("That is awesome! I am glad you are happy.")
    elif "sad" in mood:
        print("I am sorry you feel sad. I hope your day gets better!")
    elif "tired" in mood:
        print("You should get some rest soon.")
    else:
        print("Thanks for sharing how you feel!")

    topic = input("Pick a topic to talk about (games, food, coding): ").strip().lower()

    if "games" in topic:
        game = input("What is your favorite game? ")
        print(game + " sounds really fun!")
    elif "food" in topic:
        food = input("What is your favorite food? ")
        print("Yum! I love " + food + " too.")
    elif "coding" in topic:
        print("Python is a great language to learn!")
    else:
        print("That is a cool topic!")

    again = input("Do you want to chat again? (yes/no): ").strip().lower()
    if again != "yes":
        print("Goodbye, " + name + "!")
        break
