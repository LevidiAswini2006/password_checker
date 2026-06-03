import re

def check_password_strength(password):
    # Initialize scoring and feedback
    score = 0
    feedback = []
    
    # 1. Length Check
    length = len(password)
    if length >= 12:
        score += 2
    elif length >= 8:
        score += 1
    else:
        feedback.append("• Increase length to at least 8 characters (12+ preferred).")
        
    # 2. Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("• Add at least one uppercase letter (A-Z).")
        
    # 3. Lowercase Check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("• Add at least one lowercase letter (a-z).")
        
    # 4. Number Check
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("• Add at least one numeric digit (0-9).")
        
    # 5. Special Character Check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>_+-]", password):
        score += 1
    else:
        feedback.append("• Add at least one special character (e.g., !, @, #, $, %).")

    # Determine strength classification based on score
    if length < 8:
        classification = "Very Weak (Too Short)"
    elif score == 6:
        classification = "Very Strong"
    elif score >= 4:
        classification = "Strong"
    elif score >= 2:
        classification = "Moderate"
    else:
        classification = "Weak"
        
    return classification, score, feedback

def main():
    print("=" * 45)
    print("      🔒 PASSWORD STRENGTH ANALYZER 🔒      ")
    print("=" * 45)
    
    while True:
        password = input("\nEnter a password to evaluate (or type 'exit' to quit): ")
        if password.lower() == 'exit':
            print("\nStay secure! Goodbye.")
            break
            
        if not password:
            print("Password cannot be empty.")
            continue
            
        classification, score, feedback = check_password_strength(password)
        
        print("\n--- Evaluation Results ---")
        print(f"Strength Rating : **{classification}**")
        print(f"Security Score  : {score}/6")
        
        if feedback:
            print("\nSuggestions to improve security:")
            for hint in feedback:
                print(hint)
        else:
            print("\n✨ Excellent! Your password meets all standard security criteria.")
        print("-" * 30)

if __name__ == "__main__":
    main()
