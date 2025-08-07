questions = [
    ["What is the capital of France?", "Berlin", "Madrid", "Paris", "Rome", 3],
    ["Which planet is known as the Red Planet?", "Earth", "Mars", "Jupiter", "Saturn", 2],
    ["What is the largest mammal in the world?", "Elephant", "Blue Whale", "Giraffe", "Great White Shark", 2],
    ["Which language is used to create web pages?", "Python", "HTML", "C++", "Java", 2],
    ["Who wrote the play 'Romeo and Juliet'?", "Leo Tolstoy", "Mark Twain", "William Shakespeare", "Charles Dickens", 3],
    ["Which element has the chemical symbol 'O'?", "Gold", "Oxygen", "Osmium", "Hydrogen", 2],
    ["How many continents are there on Earth?", "5", "6", "7", "8", 3],
    ["Which is the longest river in the world?", "Amazon", "Nile", "Yangtze", "Mississippi", 2],
    ["What is the smallest prime number?", "1", "2", "3", "0", 2],
    ["Which sport is known as the 'king of sports'?", "Basketball", "Tennis", "Soccer", "Cricket", 3],
    ["Which country invented tea?", "India", "China", "Japan", "England", 2],
    ["What is the hardest natural substance?", "Iron", "Diamond", "Gold", "Quartz", 2],
    ["Who painted the Mona Lisa?", "Pablo Picasso", "Leonardo da Vinci", "Vincent van Gogh", "Michelangelo", 2],
    ["Which gas do plants absorb from the atmosphere?", "Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen", 2],
    ["Which number is considered unlucky in many East Asian cultures?", "3", "7", "4", "8", 3],
]
prize_money = [1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000, 640000, 1250000, 2500000, 5000000, 10000000]
i = 0

for question in questions:
    print(f"Here is your Question: {question[0]}")
    print(f"Option 1: {question[1]}")
    print(f"Option 2: {question[2]}")
    print(f"Option 3: {question[3]}")
    print(f"Option 4: {question[4]}")


    answer = int(input("Enter your answer : 1/2/3/4 \n"))
    if(question[5] == answer):
        print("Congrats, you have got the Correct answer\n")
        print(f"Congrats, you have won {prize_money[i]}")
        i+=1
    else:
        print(f"Sorry, the correct answer was {question[5] }")
        print("Better luck next time\n")
        break