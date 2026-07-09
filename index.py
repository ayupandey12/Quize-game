import time
questions=("What is the capital of USA: ",
           "What is the Biggest planet in solar system: ",
           "Which gas is most in atmosphere: ",
           "What is best topic in DSA: "
           );
options=(("A. New Delhi","B. Moscow","C. Washington D.c","D. Beijing"),
         ("A. Venues","B. Mars","C. Earth","D. Jupiter"),
         ("A. H2","B. O2","C. N","D. Cl2"),
         ("A. Dp","B. Graph","C. BST","D. Array"));
answers=("C","D","C","A")
questionnumb=0;
score=0;
print("------Start the Quiz------")
print("Answer should be A,B,C,D")
print()
time.sleep(2)
for question in questions:
    print(question);
    for option in options[questionnumb]:
        print(option);
    userinput=input("Enter the option as A,B,C,D: ").upper()
    if userinput==answers[questionnumb]:
        score+=1;
        print("Correct!")
    else:
        print("Incorrect!")
    questionnumb+=1;
print("evaluating your score......")
time.sleep(2)
print("------Your Score------")
print()
print(f"your score is : {score} out of 4")
    

    
