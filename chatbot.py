import random

def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    if any(greet in user_input for greet in ['hi','hello','hey','good morning','good evening']):
        return random.choice(["hello! How can I help you ?","Hi there! Need any assitance?","Hey! What can I do"])
    
    elif any(bye in user_input for bye in ['bye','goodbye','see you','take care']):
        return random.choice(["Goodbye! Have a great day.","see you soon!","take care!"])
    
    elif any(thank in user_input for thank in ["thanks","thank you","thx","much appreciated"]):
        return random.choice(["you are welcome!","Glad I could help!","no problem at all."])
    elif "help" in user_input or "assist" in user_input:
        return random.choice(['sure,I am  here to assist you.Please tell me your query.','Happy to help! please describe your issue.','What can I do for you?'])
    elif "your name" in user_input:
        return random.choice(["I am Rulebot,your are simplechatbot.","you can call me RuleBot.","just a chips"])
    elif "how are you" in user_input:
        return random.choice(["I am just code,but I am functioning perfectly!","I am good, than you fora ask me"])
    elif "what can you do" in user_input:
        return random.choice(["I acn response to basic queries based on rules.","I am a rule-based chatbot"])
    
    # Additional 5 Queries:
    elif "your age" in user_input or "how old are you" in user_input:
        return random.choice(["I do not hane an age.I'm just a chatbot!","Age is just a number, and I am a AI chatbot"])
    elif "where are you from" in user_input or "your place" in user_input or"your location" in user_input:
        return random.choice(["I exists in your computer.","I'm from the digital world","Location:inside of computer dic."])
    elif "hobbies" in user_input or"what do you like" in user_input:
        return random.choice(["I like helping users.","Answering question is my hobby!","I enjoy chatting to the chatbot machine learning"])
    elif "creator" in user_input or "who are you like" in user_input:
        return random.choice(["I was created by a BTECH CSE student","A human programmed by an using python language."])
    elif "language" in user_input or "what language" in user_input:
        return random.choice(["I am programmed in python","python is my mother tongue like similar as english","python # is the new version"])
    
    else:
        return random.choice(["sorry,I didnot understand that.can you rephrase ?","I am not sure how to response to that.","Please try asking something else."])
    

def run_chatbot():
    print('simple Chatbot (type "exist" to end)')
    while True:
        user_message = input("you: ")
        if user_message.lower() == "exit":
            print("Chatbot:chat ended Goodbye!")
            break
        response = chatbot_response(user_message)
        print('Chatbot:',response)

if __name__ == "__main__":
    run_chatbot()
    