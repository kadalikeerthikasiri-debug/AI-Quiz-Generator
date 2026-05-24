from colorama import Fore , Style, init
init()
print(Fore.CYAN+"===Welcome to AI Quiz Generator==="+ Style.RESET_ALL)
print("\n Choose Difficulty Level")
print("1.Easy")
print("2.Medium")
print("3.Hard")

choice =input("Enter your choice (1/2/3):")
if choice=="1":
    difficulty="easy"
elif choice=="2":
    difficulty="medium"
elif choice=="3":
    difficulty="hard"
else:
    print(Fore.RED + "Invalid choice!" + Style.RESET_ALL)
    exit()

score=0
file =open("questions.txt","r")
questions=file.readlines()
file.close()

selected_questions=[]

for line in questions:
    data=line.strip().split("|")

    if data[0] == difficulty:
        selected_questions.append(data)


print(Fore.YELLOW+ f"\nStarting {difficulty.upper()} Quiz.."+Style.RESET_ALL)

for q in selected_questions:
    if len(q)<7:
        continue
    
    question= q[1]
    option1 = q[2]
    option2 = q[3]
    option3 = q[4]
    option4 = q[5]
    correct_answer = q[6]

    print(Fore.BLUE + "\n" + question + Style.RESET_ALL) 

    print(option1)
    print(option2)
    print(option3)
    print(option4)

    answer =input("Enter your answer(A/B/C/D):").upper()

    if answer == correct_answer:
        print(Fore.GREEN + "correct Answer!" + Style.RESET_ALL)
        score += 1
    else:
        print(Fore.RED + "Wrong Answer!" + Style.RESET_ALL)
        print("correct answer is:",correct_answer)
    
print(Fore.MAGENTA + f"\nFinal score:{score}/{len(selected_questions)}" + Style.RESET_ALL)

score_file = open("scores.txt","a")
score_file.write(f"{difficulty} Quiz score:{score}\n")
score_file.close()
print(Fore.CYAN + "Quiz Completd Successfully!" + Style.RESET_ALL)

