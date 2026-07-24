from chatbot import ask_bot



test_questions = [

    (
        "Do you build websites?",
        "web"
    ),

    (
        "Can SafeX help with cybersecurity?",
        "security"
    ),

    (
        "What services does SafeX provide?",
        "services"
    ),

    (
        "How can I contact SafeX?",
        "contact"
    ),

    (
        "Do you sell cars?",
        "unknown"
    )

]



correct = 0



print("\nEvaluation Started\n")



for question, expected in test_questions:


    answer = ask_bot(
        question
    )


    print(
        "Question:",
        question
    )


    print(
        "Answer:",
        answer
    )


    print(
        "----------------"
    )



    keywords = {

        "web":[
            "website",
            "web",
            "application"
        ],

        "security":[
            "security",
            "cybersecurity"
        ],

        "services":[
            "service",
            "solution"
        ],

        "contact":[
            "contact",
            "phone",
            "email"
        ],

        "unknown":[
            "don't have",
            "not enough",
            "contact"
        ]

    }



    if any(

        word.lower() in answer.lower()

        for word in keywords[expected]

    ):

        correct += 1



accuracy = (

    correct /

    len(test_questions)

) * 100



print(

    f"Accuracy: {accuracy:.2f}%"

)