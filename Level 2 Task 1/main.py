import streamlit as st
import random

# Initialize session state for game variables
if 'target_number' not in st.session_state:
    st.session_state.target_number = None
if 'attempts' not in st.session_state:
    st.session_state.attempts = 0
if 'game_active' not in st.session_state:
    st.session_state.game_active = False
if 'guesses' not in st.session_state:
    st.session_state.guesses = []
if 'game_won' not in st.session_state:
    st.session_state.game_won = False
if 'min_range' not in st.session_state:
    st.session_state.min_range = 1
if 'max_range' not in st.session_state:
    st.session_state.max_range = 100

# Function to start a new game
def start_new_game():
    st.session_state.target_number = random.randint(
        st.session_state.min_range, 
        st.session_state.max_range
    )
    st.session_state.attempts = 0
    st.session_state.game_active = True
    st.session_state.guesses = []
    st.session_state.game_won = False

# Function to make a guess
def make_guess():
    try:
        guess = int(st.session_state.guess_input)
        
        # Check if guess is within range
        if guess < st.session_state.min_range or guess > st.session_state.max_range:
            st.error(f"Please enter a number between {st.session_state.min_range} and {st.session_state.max_range}")
            return
            
        st.session_state.attempts += 1
        st.session_state.guesses.append(guess)
        
        # Compare guess with target
        if guess < st.session_state.target_number:
            st.session_state.feedback = f"**Too low!** Try a higher number."
        elif guess > st.session_state.target_number:
            st.session_state.feedback = f"**Too high!** Try a lower number."
        else:
            st.session_state.feedback = f"**Correct!** You guessed the number in {st.session_state.attempts} attempts!"
            st.session_state.game_won = True
            st.balloons()
            
        # Clear the input field
        st.session_state.guess_input = ""
        
    except ValueError:
        st.error("Please enter a valid number!")

# Streamlit app
st.set_page_config(page_title="Number Guessing Game", page_icon="🎯")

st.title("Number Guessing Game")
st.markdown("---")

# Game description
st.write("""
Welcome to the Number Guessing Game! 
The computer will generate a random number, and your job is to guess it.
After each guess, you'll get hints like **"Too high"** or **"Too low"**.
""")

# Game configuration in sidebar
with st.sidebar:
    st.header("Game Settings")
    
    st.subheader("Number Range")
    col1, col2 = st.columns(2)
    with col1:
        min_val = st.number_input("Min", value=1, min_value=1, max_value=1000, key="min_input")
    with col2:
        max_val = st.number_input("Max", value=100, min_value=2, max_value=1000, key="max_input")
    
    if min_val >= max_val:
        st.error("Minimum must be less than maximum!")
    else:
        st.session_state.min_range = min_val
        st.session_state.max_range = max_val
    
    st.subheader("Difficulty")
    difficulty = st.selectbox("Select difficulty", ["Easy", "Medium", "Hard"], 
                              help="Easy: Unlimited attempts\nMedium: 15 attempts max\nHard: 10 attempts max")
    
    st.markdown("---")
    st.subheader("Game Statistics")
    st.metric("Attempts", st.session_state.attempts)
    st.metric("Target Range", f"{st.session_state.min_range} - {st.session_state.max_range}")
    
    if st.session_state.game_active:
        if st.session_state.target_number:
            st.info(f"Target: ???")
    
    st.markdown("---")
    if st.button("New Game", type="primary", use_container_width=True):
        start_new_game()

# Main game area
if not st.session_state.game_active:
    st.info("Click **'New Game'** in the sidebar to start playing!")
    
    # Show instructions
    with st.expander("How to Play"):
        st.write("""
        1. Click **'New Game'** button to start
        2. Enter your guess in the input field
        3. Click **'Submit Guess'** or press Enter
        4. Use the hints to refine your next guess
        5. Try to guess the number in as few attempts as possible!
        
        **Tips:**
        - Use binary search strategy for faster guessing
        - Pay attention to the range feedback
        - Track your previous guesses
        """)
    
    # Show example
    st.subheader("Example")
    st.code("""
    Target number: 42 (unknown to you)
    Your guess: 50 → Too high!
    Your guess: 25 → Too low!
    Your guess: 37 → Too low!
    Your guess: 42 → Correct!
    """)
    
else:
    # Game is active
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader(f"Guess the number between {st.session_state.min_range} and {st.session_state.max_range}")
        
        # Guess input
        guess_input = st.text_input(
            "Enter your guess:",
            key="guess_input",
            placeholder=f"Enter a number {st.session_state.min_range}-{st.session_state.max_range}",
            on_change=make_guess
        )
        
        col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
        with col_btn1:
            if st.button("Submit Guess", use_container_width=True):
                make_guess()
        with col_btn2:
            if st.button("💡 Get Hint", use_container_width=True):
                # Give a hint without revealing the number
                hint_options = [
                    f"The number is {'even' if st.session_state.target_number % 2 == 0 else 'odd'}",
                    f"The number is between {max(st.session_state.min_range, st.session_state.target_number - 20)} and {min(st.session_state.max_range, st.session_state.target_number + 20)}",
                    f"The number has {len(str(st.session_state.target_number))} digit(s)"
                ]
                st.info(f"💡 Hint: {random.choice(hint_options)}")
        with col_btn3:
            if st.button("🔁 Restart", use_container_width=True):
                start_new_game()
    
    with col2:
        st.subheader("Game Status")
        if st.session_state.game_won:
            st.success(f"**Game Won!** 🏆")
            st.metric("Total Attempts", st.session_state.attempts)
            
            # Performance rating
            max_possible = st.session_state.max_range - st.session_state.min_range
            efficiency = (max_possible / st.session_state.attempts) if st.session_state.attempts > 0 else 0
            
            if efficiency > 50:
                rating = "⭐ Expert Guesser!"
            elif efficiency > 20:
                rating = "⭐⭐ Skilled Player!"
            elif efficiency > 10:
                rating = "⭐⭐⭐ Good Job!"
            elif efficiency > 5:
                rating = "⭐⭐⭐⭐ Excellent!"
            else:
                rating = "⭐⭐⭐⭐⭐ Master!"
                
            st.info(f"Performance: {rating}")
            
        else:
            st.info(f"**Attempts:** {st.session_state.attempts}")
            st.info(f"**Game Active**")
            
            # Attempts limit based on difficulty
            if difficulty == "Medium" and st.session_state.attempts >= 15:
                st.error("Game Over! You've used 15 attempts.")
                st.session_state.game_active = False
            elif difficulty == "Hard" and st.session_state.attempts >= 10:
                st.error("Game Over! You've used 10 attempts.")
                st.session_state.game_active = False
    
    # Display feedback
    if 'feedback' in st.session_state and st.session_state.feedback:
        if st.session_state.game_won:
            st.success(st.session_state.feedback)
        elif "too low" in st.session_state.feedback.lower():
            st.warning(st.session_state.feedback)
        else:
            st.warning(st.session_state.feedback)
    
    # Show previous guesses
    if st.session_state.guesses:
        st.subheader("Your Guesses")
        
        # Create a DataFrame-like display
        cols = st.columns(4)
        for i, guess in enumerate(st.session_state.guesses):
            with cols[i % 4]:
                if guess == st.session_state.target_number:
                    st.success(f"✅ {guess}")
                elif guess < st.session_state.target_number:
                    st.info(f"⬆️ {guess}")
                else:
                    st.info(f"⬇️ {guess}")
        
        # Add a simple chart
        if len(st.session_state.guesses) > 1:
            with st.expander("View Guess Trend"):
                # Simple textual trend analysis
                st.write("**Guess Pattern:**")
                for i in range(1, len(st.session_state.guesses)):
                    diff = st.session_state.guesses[i] - st.session_state.guesses[i-1]
                    if diff > 0:
                        st.write(f"Guess {i+1} was {abs(diff)} higher than guess {i}")
                    else:
                        st.write(f"Guess {i+1} was {abs(diff)} lower than guess {i}")

# Footer
st.markdown("---")
st.caption("Level 2 - Task 1 | Python Development Internship | Cognifyz Technologies")

# Add some fun facts
with st.expander("Fun Facts about Guessing Games"):
    st.write("""
    - **Binary Search** is the most efficient way to guess a number in the shortest time
    - The maximum number of guesses needed for a range of 1-100 using binary search is just 7!
    - The 'Price is Right' game show features a famous guessing game segment
    - Guessing games are excellent for developing logical thinking and pattern recognition skills
    """)