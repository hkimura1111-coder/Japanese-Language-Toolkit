from janome.tokenizer import Tokenizer

prompt = input("Enter Prompt: ")
response_a = input("Enter Response A: ")
response_b = input("Enter Response B: ")

keywords = prompt.lower().split()
response_words_a = response_a.lower().split()
response_words_b = response_b.lower().split()

matches_a = 0
matches_b = 0

for keyword in keywords:
    if keyword in response_a.lower():
        matches_a += 1
    if keyword in response_b.lower():
        matches_b += 1

total_keywords_a = len(keywords)
total_keywords_b = len(keywords)

print("Matched Keywords (Response A):", matches_a)
print("Matched Keywords (Response B):", matches_b)
print("Total Keywords (Response A):", total_keywords_a)
print("Total Keywords (Response B):", total_keywords_b)

coverage_score_a = (matches_a / total_keywords_a) * 100
coverage_score_b = (matches_b / total_keywords_b) * 100

print(f"Coverage Score (Response A): {coverage_score_a:.2f}%")
print(f"Coverage Score (Response B): {coverage_score_b:.2f}%")

if coverage_score_a > coverage_score_b:
    print("Winner: Response A")

elif coverage_score_b > coverage_score_a:
    print("Winner: Response B")

else:
    print("Winner: Tie")

