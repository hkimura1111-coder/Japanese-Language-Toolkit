from janome.tokenizer import Tokenizer

tokenizer = Tokenizer()

prompt = input("Enter Prompt: ")
response_a = input("Enter Response A: ")
response_b = input("Enter Response B: ")

keywords = []

for token in tokenizer.tokenize(prompt):
    if token.part_of_speech.startswith("名詞"):
        keywords.append(token.surface)

print("Keywords:", keywords)

matches_a = 0

for keyword in keywords:
    if keyword in response_a:
        matches_a += 1
        
matches_b = 0

for keyword in keywords:
    if keyword in response_b:
        matches_b += 1

score_a = matches_a / len(keywords) * 100
score_b = matches_b / len(keywords) * 100

if score_a > score_b:
    print("Winner: Response A")

elif score_b > score_a:
    print("Winner: Response B")

else:
    print("Winner: Tie")
 
print(f"Matched Keywords in Response A: {matches_a}")
print(f"Matched Keywords in Response B: {matches_b}")
print()  
    
print(f"Response A Score: {score_a:.1f}%")
print(f"Response B Score: {score_b:.1f}%")
print()