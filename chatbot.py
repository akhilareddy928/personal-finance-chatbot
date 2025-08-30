# chatbot.py

expenses = {"food": 0, "travel": 0, "shopping": 0, "other": 0}
#ask user for their budget
budget = int(input("chatbot: How much is your budget? $"))

("💰 Personal Finance Chatbot")
print(f"got it! your budget is set to ${budget}")
print("Type things like 'I spent $20 on food' or ask about total expenses.")

while True:
    user_input = input("You: ").lower()

    if user_input == "quit":
        print("Chatbot: Goodbye! Stay financially smart! 💡")
        break

    # Add expense
    if "spent" in user_input:
        words = user_input.split()
        try:
            amount = int(words[2])  # e.g., "I spent $200 on food"
            category = words[-1]

            if category in expenses:
                expenses[category] += amount
                print(f"Chatbot: Added ${amount} to {category}. Total in {category}: ${expenses[category]}")
            else:
                expenses["other"] += amount
                print(f"Chatbot: Added ${amount} to Other expenses.")

            # Check budget
            total = sum(expenses.values())
            if total > budget:
                print(f"⚠️ Chatbot: You’ve exceeded your budget! Total spending: ₹{total} / ₹{budget}")
        except:
            print("Chatbot: Please mention the amount clearly, e.g., 'I spent 200 on food'.")

    # Check totals
    elif "total" in user_input:
        total = sum(expenses.values())
        print(f"Chatbot: Your total spending so far is ₹{total}. Breakdown: {expenses}")

    # General finance tips
    elif "save" in user_input:
        print("Chatbot: Try saving at least 20% of your income every month.")
    elif "budget" in user_input:
        print("Chatbot: Split income into needs (50%), wants (30%), and savings (20%).")
    elif "invest" in user_input:
        print("Chatbot: Consider SIPs in mutual funds, stocks, or safe options like FD/RD.")
    else:
        print("Chatbot: I didn’t understand. Try asking about savings, budget, or expenses.")
