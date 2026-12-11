
# Spam Email Detection System

emails = [
    "Congratulations you won a free prize",
    "Click here to win money",
    "Claim your free gift now",
    "You won a lottery",
    "Get a special offer today",
    "Hello how are you",
    "Please send me your notes",
    "Are you coming to college",
    "Your meeting is tomorrow",
    "Thank you for your help"
]

types = [
    "Spam", "Spam", "Spam", "Spam", "Spam",
    "Normal", "Normal", "Normal", "Normal", "Normal"
]

print("===== SPAM EMAIL DETECTOR =====")

email = input("\nEnter your email message: ").lower()

spam_words = ["win", "free", "prize", "money", "claim", "lottery", "offer"]

count = 0

for word in spam_words:
    if word in email:
        count = count + 1

if count >= 2:
    print("\nResult: SPAM EMAIL")
elif count == 1:
    print("\nResult: Suspicious Email")
else:
    print("\nResult: NORMAL EMAIL")
