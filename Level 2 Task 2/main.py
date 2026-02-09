import streamlit as st
import random
import time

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
if 'game_history' not in st.session_state:
    st.session_state.game_history = []
if 'start_time' not in st.session_state:
    st.session_state.start_time = None
if 'game_mode' not in st.session_state:
    st.session_state.game_mode = "Player Guesses"
if 'last_hint' not in st.session_state:
    st.session_state.last_hint = ""
if 'feedback' not in st.session_state:
    st.session_state.feedback = ""
if 'current_guess' not in st.session_state:
    st.session_state.current_guess = ""

# Function to start a new game
def start_new_game():
    if st.session_state.game_mode == "Player Guesses":
        st.session_state.target_number = random.randint(
            st.session_state.min_range, 
            st.session_state.max_range
        )
    elif st.session_state.game_mode == "Computer Guesses":
        # Computer will guess player's number
        st.session_state.computer_guesses = []
        st.session_state.computer_low = st.session_state.min_range
        st.session_state.computer_high = st.session_state.max_range
        
    st.session_state.attempts = 0
    st.session_state.game_active = True
    st.session_state.guesses = []
    st.session_state.game_won = False
    st.session_state.feedback = ""
    st.session_state.current_guess = ""
    st.session_state.start_time = time.time()
    st.session_state.last_hint = ""

# Function for player to make a guess
def make_guess(guess_value):
    try:
        guess = int(guess_value)
        
        # Check if guess is within range
        if guess < st.session_state.min_range or guess > st.session_state.max_range:
            st.session_state.feedback = f"❌ Please enter a number between {st.session_state.min_range} and {st.session_state.max_range}"
            return
            
        st.session_state.attempts += 1
        st.session_state.guesses.append({
            'guess': guess,
            'attempt': st.session_state.attempts,
            'time': time.time() - st.session_state.start_time
        })
        
        # Compare guess with target
        if guess < st.session_state.target_number:
            st.session_state.feedback = f"📈 **Too low!** Try a higher number."
            st.session_state.last_hint = "higher"
        elif guess > st.session_state.target_number:
            st.session_state.feedback = f"📉 **Too high!** Try a lower number."
            st.session_state.last_hint = "lower"
        else:
            elapsed_time = time.time() - st.session_state.start_time
            st.session_state.feedback = f"""
            🎉 **Congratulations!** 
            
            You guessed the number **{st.session_state.target_number}** in **{st.session_state.attempts}** attempts!
            
            **Time:** {elapsed_time:.1f} seconds
            **Average time per guess:** {(elapsed_time/st.session_state.attempts):.1f} seconds
            """
            st.session_state.game_won = True
            
            # Add to game history
            st.session_state.game_history.append({
                'date': time.strftime("%Y-%m-%d %H:%M:%S"),
                'attempts': st.session_state.attempts,
                'time': elapsed_time,
                'range': f"{st.session_state.min_range}-{st.session_state.max_range}",
                'target': st.session_state.target_number
            })
            
        # Clear the current guess
        st.session_state.current_guess = ""
        
    except ValueError:
        st.session_state.feedback = "❌ Please enter a valid number!"

# Function for computer to make a guess (binary search)
def computer_make_guess():
    if not st.session_state.game_active:
        return
        
    # Binary search algorithm
    if st.session_state.computer_low <= st.session_state.computer_high:
        computer_guess = (st.session_state.computer_low + st.session_state.computer_high) // 2
        st.session_state.attempts += 1
        
        st.session_state.computer_guesses.append({
            'guess': computer_guess,
            'attempt': st.session_state.attempts,
            'low': st.session_state.computer_low,
            'high': st.session_state.computer_high
        })
        
        return computer_guess
    return None

# Streamlit app
st.set_page_config(page_title="Advanced Number Guesser", page_icon="🎮", layout="wide")

st.title("🎮 Advanced Number Guesser")
st.markdown("---")

# Game mode selection
col1, col2 = st.columns([3, 2])

with col1:
    st.subheader("🎯 Game Mode")
    game_mode = st.radio(
        "Select game mode:",
        ["Player Guesses", "Computer Guesses"],
        horizontal=True,
        help="Player Guesses: You guess the computer's number\nComputer Guesses: Computer guesses your number"
    )
    
    if game_mode != st.session_state.game_mode:
        st.session_state.game_mode = game_mode
        start_new_game()

# Game configuration in sidebar
with st.sidebar:
    st.header("⚙️ Game Configuration")
    
    st.subheader("Number Range")
    col_min, col_max = st.columns(2)
    with col_min:
        min_val = st.number_input("Minimum", value=1, min_value=-1000, max_value=1000, key="min_input")
    with col_max:
        max_val = st.number_input("Maximum", value=100, min_value=-1000, max_value=1000, key="max_input")
    
    if min_val >= max_val:
        st.error("⚠️ Minimum must be less than maximum!")
    else:
        st.session_state.min_range = min_val
        st.session_state.max_range = max_val
    
    st.subheader("Game Options")
    
    if st.session_state.game_mode == "Player Guesses":
        max_attempts = st.slider("Maximum attempts allowed", 5, 50, 20, key="max_attempts_slider")
        
        difficulty = st.selectbox(
            "Difficulty Level",
            ["Easy (Warm hints)", "Medium (Cold hints)", "Hard (No hints)"],
            help="Easy: Gets warmer/colder hints\nMedium: Only high/low hints\nHard: Binary search hints only",
            key="difficulty_select"
        )
    
    st.markdown("---")
    
    st.subheader("Game Statistics")
    st.metric("Games Played", len(st.session_state.game_history))
    
    if st.session_state.game_history:
        best_game = min(st.session_state.game_history, key=lambda x: x['attempts'])
        st.metric("Best Score", f"{best_game['attempts']} attempts")
    
    st.markdown("---")
    
    col_start, col_reset = st.columns(2)
    with col_start:
        if st.button("🔄 Start New Game", type="primary", use_container_width=True):
            start_new_game()
            st.rerun()
    with col_reset:
        if st.button("🗑️ Clear History", type="secondary", use_container_width=True):
            st.session_state.game_history = []
            st.rerun()

# Main game area
if not st.session_state.game_active:
    st.info("Click **'Start New Game'** in the sidebar to begin!")
    
    with st.expander("📖 Game Instructions"):
        if st.session_state.game_mode == "Player Guesses":
            st.write("""
            ## Player Guesses Mode
            
            1. The computer randomly selects a number within your chosen range
            2. You try to guess the number
            3. After each guess, you'll get feedback:
               - 📈 **Too low!** → Try a higher number
               - 📉 **Too high!** → Try a lower number
            4. Try to guess the number in as few attempts as possible!
            
            **Pro Tip:** Use binary search strategy for faster guessing!
            """)
        else:
            st.write("""
            ## Computer Guesses Mode
            
            1. You think of a number within your chosen range
            2. The computer will try to guess your number
            3. For each computer guess, tell the computer if its guess is:
               - **Too low** (your number is higher)
               - **Too high** (your number is lower)
               - **Correct!**
            4. Watch the computer use binary search to find your number efficiently!
            """)
    
    # Show game statistics
    if st.session_state.game_history:
        st.subheader("📊 Game History")
        
        cols = st.columns(4)
        metrics = [
            ("Total Games", len(st.session_state.game_history)),
            ("Best Attempts", min(h['attempts'] for h in st.session_state.game_history)),
            ("Average Attempts", sum(h['attempts'] for h in st.session_state.game_history) // len(st.session_state.game_history)),
            ("Total Play Time", f"{sum(h['time'] for h in st.session_state.game_history):.0f}s")
        ]
        
        for col, (label, value) in zip(cols, metrics):
            col.metric(label, value)
    
else:
    # Game is active
    if st.session_state.game_mode == "Player Guesses":
        st.subheader(f"🎯 Guess the number between **{st.session_state.min_range}** and **{st.session_state.max_range}**")
        
        # Display game info
        col_info1, col_info2, col_info3 = st.columns(3)
        with col_info1:
            st.metric("Attempts", st.session_state.attempts)
        with col_info2:
            remaining = max_attempts - st.session_state.attempts
            st.metric("Attempts Remaining", remaining)
        with col_info3:
            if st.session_state.start_time:
                elapsed = time.time() - st.session_state.start_time
                st.metric("Time Elapsed", f"{elapsed:.1f}s")
        
        if remaining <= 0 and not st.session_state.game_won:
            st.error(f"❌ Game Over! You've used all {max_attempts} attempts.")
            st.info(f"The number was: **{st.session_state.target_number}**")
            st.session_state.game_active = False
        
        # Create a form for guess input
        with st.form(key="guess_form"):
            # Input field for guess
            guess_input = st.text_input(
                "Enter your guess:",
                value=st.session_state.current_guess,
                placeholder=f"Enter a number {st.session_state.min_range}-{st.session_state.max_range}",
                key="guess_input_field"
            )
            
            col_btn1, col_btn2, col_btn3 = st.columns(3)
            with col_btn1:
                submit_button = st.form_submit_button("✅ Submit Guess", use_container_width=True)
            with col_btn2:
                if st.form_submit_button("💡 Get Smart Hint", use_container_width=True):
                    # Smart hint based on game state
                    if st.session_state.guesses:
                        last_guess = st.session_state.guesses[-1]['guess']
                        
                        if difficulty == "Easy (Warm hints)":
                            # Calculate how close the last guess was
                            distance = abs(st.session_state.target_number - last_guess)
                            range_size = st.session_state.max_range - st.session_state.min_range
                            if distance < range_size * 0.1:
                                hint = "🔥 Very warm! You're very close!"
                            elif distance < range_size * 0.25:
                                hint = "☀️ Warm! You're getting closer."
                            elif distance < range_size * 0.5:
                                hint = "🌤️ Lukewarm."
                            else:
                                hint = "❄️ Cold! Try a very different number."
                        elif difficulty == "Hard (No hints)":
                            # Binary search hint
                            mid = (st.session_state.min_range + st.session_state.max_range) // 2
                            hint = f"Try guessing around {mid}"
                        else:
                            hint = f"Try a {st.session_state.last_hint} number"
                    else:
                        hint = f"Try starting with {(st.session_state.min_range + st.session_state.max_range) // 2}"
                    
                    st.session_state.feedback = f"💡 {hint}"
            with col_btn3:
                if st.form_submit_button("🔁 Restart Game", use_container_width=True):
                    start_new_game()
                    st.rerun()
        
        # Process the guess when form is submitted
        if submit_button and guess_input:
            make_guess(guess_input)
            st.rerun()
        
        # Display feedback
        if st.session_state.feedback:
            if st.session_state.game_won:
                st.success(st.session_state.feedback)
                st.balloons()
            elif "too low" in st.session_state.feedback.lower():
                st.warning(st.session_state.feedback)
            elif "too high" in st.session_state.feedback.lower():
                st.warning(st.session_state.feedback)
            elif "❌" in st.session_state.feedback:
                st.error(st.session_state.feedback)
            elif "💡" in st.session_state.feedback:
                st.info(st.session_state.feedback)
            else:
                st.info(st.session_state.feedback)
        
        # Show guess history
        if st.session_state.guesses:
            st.subheader("📋 Guess History")
            
            # Create a table of guesses
            cols = st.columns(5)
            header_cols = ["Attempt #", "Guess", "Result", "Time", "Difference"]
            
            for col, header in zip(cols, header_cols):
                col.write(f"**{header}**")
            
            for i, guess_data in enumerate(st.session_state.guesses, 1):
                cols = st.columns(5)
                guess = guess_data['guess']
                time_taken = guess_data['time']
                
                with cols[0]:
                    st.write(f"{i}")
                with cols[1]:
                    st.write(f"{guess}")
                with cols[2]:
                    if guess < st.session_state.target_number:
                        st.write("📈 Too low")
                    elif guess > st.session_state.target_number:
                        st.write("📉 Too high")
                    else:
                        st.write("✅ Correct!")
                with cols[3]:
                    st.write(f"{time_taken:.1f}s")
                with cols[4]:
                    diff = abs(guess - st.session_state.target_number)
                    st.write(f"{diff}")
            
            # Visual progress bar
            if not st.session_state.game_won:
                progress = st.session_state.attempts / max_attempts
                st.progress(min(progress, 1.0))
                st.caption(f"Progress: {st.session_state.attempts}/{max_attempts} attempts")
    
    else:  # Computer Guesses Mode
        st.subheader("🤖 Computer Guesses Mode")
        st.write(f"Think of a number between **{st.session_state.min_range}** and **{st.session_state.max_range}**")
        st.write("I'll try to guess it!")
        
        if 'computer_guesses' not in st.session_state:
            st.session_state.computer_guesses = []
            st.session_state.computer_low = st.session_state.min_range
            st.session_state.computer_high = st.session_state.max_range
        
        # Computer makes first guess if needed
        if not st.session_state.computer_guesses:
            computer_guess = computer_make_guess()
        
        if st.session_state.computer_guesses:
            latest_guess = st.session_state.computer_guesses[-1]['guess']
            
            st.info(f"🤔 My guess is: **{latest_guess}**")
            st.write(f"Attempt #{st.session_state.attempts}")
            
            # Player feedback buttons
            col_low, col_correct, col_high = st.columns(3)
            
            feedback_given = False
            
            with col_low:
                if st.button("📈 Too Low", key="too_low_btn", use_container_width=True):
                    st.session_state.computer_low = latest_guess + 1
                    computer_make_guess()
                    feedback_given = True
            
            with col_correct:
                if st.button("✅ Correct!", key="correct_btn", type="primary", use_container_width=True):
                    st.success(f"🎉 I guessed your number {latest_guess} in {st.session_state.attempts} attempts!")
                    st.session_state.game_won = True
                    st.session_state.game_active = False
                    feedback_given = True
            
            with col_high:
                if st.button("📉 Too High", key="too_high_btn", use_container_width=True):
                    st.session_state.computer_high = latest_guess - 1
                    computer_make_guess()
                    feedback_given = True
            
            if feedback_given:
                st.rerun()
            
            # Show computer's logic
            with st.expander("🧠 View Computer's Logic"):
                st.write(f"**Search Range:** {st.session_state.computer_low} to {st.session_state.computer_high}")
                if st.session_state.computer_low <= st.session_state.computer_high:
                    next_guess = (st.session_state.computer_low + st.session_state.computer_high) // 2
                    st.write(f"**Next guess will be:** {next_guess}")
                st.write("**Strategy:** Binary Search Algorithm")
                st.write("This algorithm halves the search space with each guess!")

# Educational section
st.markdown("---")
with st.expander("📚 Learn About Guessing Strategies"):
    st.write("""
    ## 🔍 Binary Search Algorithm
    
    Binary search is the most efficient way to guess a number:
    
    1. Start with the middle of the range
    2. If too low, search the upper half
    3. If too high, search the lower half
    4. Repeat until correct
    
    **Mathematical Insight:**
    - Maximum guesses needed for range size N: ⌈log₂(N)⌉
    - Example: For 1-100 (100 numbers), maximum guesses = 7
    - For 1-1000, maximum guesses = 10
    
    ## 🎯 Pro Tips:
    
    1. **Always guess the middle** of the current range
    2. **Keep track** of your high and low boundaries
    3. **Don't repeat guesses** - this wastes attempts
    4. **Use the feedback** to eliminate half the possibilities each time
    """)

# Footer
st.markdown("---")
st.caption("Level 2 - Task 2 | Advanced Number Guesser | Python Development Internship | Cognifyz Technologies")