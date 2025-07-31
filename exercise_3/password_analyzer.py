
common_passwords = [
    "123456", "password", "123456789", "12345", "12345678",
    "qwerty", "1234567", "111111", "123123", "abc123",
    "password1", "1234", "iloveyou", "123", "admin",
    "welcome", "monkey", "login", "letmein", "football",
    "master", "hello", "freedom", "whatever", "qazwsx"
]

def scoring(score):
    if score > 100:
        return "Excellent"
    elif score > 80:
        return "Strong"
    elif score > 60:
        return "Good"
    elif score > 40:
        return "Fair"
    else:
        return "Weak"
    



def password_verification(pwd):
    #password =input("Enter your password: ")
    letters = "abcdefghijklmnopqrstuvwxyz"
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    special = "!@#$%&"
    digit = "0123456789"
    has_lowercase = False
    has_uppercase = False
    has_special = False
    has_digit = False
    password_length = len(pwd)
    score = 0
    suggestions = []
    is_common = False
    
    print("=== PASSWORD SECURITY ANALYZER ===")
    print(f"Enter password to analyze: {pwd}\n")
    
    if password_length >= 8:
        score += 20
        print("✅ Length requirement (8+ chars)")
    else:
        suggestions.append("Use at least 8 characters")
        print("❌ Password should contain at least 8 characters")

    # Check characters
    for char in pwd:
        if char in letters:
            has_lowercase = True
        elif char in upper:
            has_uppercase = True
        elif char in special:
            has_special = True
        elif char in digit:
            has_digit = True

    if has_lowercase:
        score += 20
        print("✅ Contains lowercase letters")
    else:
        suggestions.append("Add lowercase letters")
        print("❌ Must contain at least one lowercase letter")

    if has_uppercase:
        score += 20
        print("✅ Contains uppercase letters")
    else:
        suggestions.append("Add uppercase letters")
        print("❌ Must contain at least one uppercase letter")

    if has_digit:
        score += 20
        print("✅ Contains numbers")
    else:
        suggestions.append("Add numbers")
        print("❌ Must contain at least one number")

    if has_special:
        score += 20
        print("✅ Contains special characters")
    else:
        suggestions.append("Add special characters")
        print("❌ Must contain at least one special character")

    # Check common passwords (case insensitive)
    if pwd.lower() in common_passwords:
        is_common = True
        print("❌ Common password detected")
        suggestions.append("Avoid common password patterns")
    else:
        score += 20
        print("✅ Not a common password")

    # Final score and rating
    rating = scoring(score)
    print(f"\n🔒 SECURITY ANALYSIS RESULTS")
    print(f"Password: {pwd}")
    print(f"Score: {score}/120 ({rating})")
    print(f"Suggestions: \n")
    for suggestion in suggestions:
        print(suggestion)
        
        

password =input("Enter your password: ")     
password_verification(password)
