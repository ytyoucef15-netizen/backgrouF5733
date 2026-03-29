import time
import webbrowser
from datetime import datetime

# Colors for a beautiful interface
class Colors:
    PINK = '\033[95m'
    CYAN = '\033[96m'
    YELLOW = '\033[93m'
    BOLD = '\033[1m'
    END = '\033[0m'

def start_surprise():
    print(f"{Colors.PINK}{Colors.BOLD}--- 🎀 Welcome to Your Personal Mystery Box 🎀 ---{Colors.END}")
    
    # 1. Password Check (Password: Faiza)
    print(f"\n{Colors.CYAN}To unlock your surprise, enter the secret security code:{Colors.END}")
    password = input("Enter Password: ")
    
    # Check password (case-insensitive)
    if password.strip().lower() != "faiza":
        print(f"{Colors.PINK}Oops! Wrong code. Hint: It's your beautiful name! 😉 Try again.{Colors.END}")
        return

    print(f"\n{Colors.PINK}✅ Access Granted! Hello, Faiza. ✨{Colors.END}")
    time.sleep(1.5)

    # 2. The "Short Term Memory" Quiz
    print(f"\n{Colors.BOLD}--- Quick Memory Test (The 'Forgetful' Edition! 😂) ---{Colors.END}")
    q1 = input("Question: What is your absolute favorite color? ").lower()
    if "pink" in q1:
        print(f"{Colors.PINK}Correct! At least you remember that! 🎀{Colors.END}")
    else:
        print(f"{Colors.YELLOW}Wait... I thought it was Pink! But I'll take your word for it. 😂{Colors.END}")
    
    time.sleep(1)

    # 3. Birthday Countdown (September 21, 2007)
    today = datetime.now()
    next_birthday = datetime(today.year, 9, 21)
    if today > next_birthday:
        next_birthday = datetime(today.year + 1, 9, 21)
    
    days_left = (next_birthday - today).days
    print(f"\n⏳ {Colors.CYAN}Countdown to your Birthday (Sept 21st): Only {days_left} days left! 🎂{Colors.END}")
    time.sleep(2)

    # 4. Final Surprise & Hello Kitty
    print(f"\n{Colors.PINK}{Colors.BOLD}💖 SURPRISE! 💖{Colors.END}")
    print(f"{Colors.PINK}")
    print("      /\\_/\\  ")
    print("     ( o.o ) ")
    print("      > ^ <  🌸 Hello Kitty says: 'Faiza, You are amazing!'")
    print(f"{Colors.END}")
    
    time.sleep(1)
    print(f"\n{Colors.CYAN}Playing a special song just for you... 🎵{Colors.END}")
    
    # Opens the song automatically
    webbrowser.open("https://www.youtube.com/watch?v=5wRWniH7rt8")

    print(f"\n{Colors.PINK}{Colors.BOLD}Every day is special with you. Stay happy always! ✨{Colors.END}")

if __name__ == "__main__":
    start_surprise()