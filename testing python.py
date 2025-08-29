def depression_screening():
    print("This is a simple mood questionnaire (not professional).")
    print("Answer the following questions based on  past 2 weeks:")
    print("0 = Not at all, 1 = Several days, 2 = More than half the days, 3 = Nearly every day\n")
    
    questions = [
        "Little interest or pleasure in doing things?",
        "Feeling down, depressed, or hopeless?",
        "Trouble falling or staying asleep, or sleeping too much?",
        "Feeling tired or having little energy?",
        "Poor appetite or overeating?",
        "Feeling bad about yourself — or that you are a failure?",
        "Trouble concentrating on things?",
        "Moving or speaking so slowly, or being fidgety/restless?",
        "Thoughts that you would be better off dead or hurting yourself?"
    ]
    
    score = 0
    for q in questions:
        while True:
            try:
                ans = int(input(q + "(0-3):"))
                if ans in [0,1,2,3]:
                    score += ans
                    break
                else:
                    print("Please enter 0, 1, 2, or 3.")
            except ValueError:
                print("Invalid input. Please enter a number 0-3.")
                               
    print("\nYour total score is:", score)
    
    if score < 5:
        print("Minimal or no signs of depression, you are a happy puppy with nothing wrong")
    elif score < 10:
        print("Mild signs — you are a stable elephant but sometime feeling uncomfortable, plaese monitor your mood ")
    elif score < 15:
        print("Moderate signs — you are a temperamental cat, consider reaching out for support.")
    elif score < 20:
        print("Moderately severe — you are a wounded bear, please talking to a professional is recommended.")
    else:
        print("Severe signs — you are now a forzen beast, please seek professional help as soon as possible.")
        
    print("\n⚠️ Reminder: This is *not* a diagnosis. If you feel unsafe or have thoughts of harming yourself, please talk to someone you trust or reach out to a mental health professional immediately.")
depression_screening()
    