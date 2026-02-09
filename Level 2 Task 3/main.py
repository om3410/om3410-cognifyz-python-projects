import streamlit as st
import re
import random
import string
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# Set page config
st.set_page_config(
    page_title="Password Strength Analyzer",
    page_icon="🔐",
    layout="wide"
)

# Title and description
st.title("🔐 Password Strength Checker")
st.markdown("---")
st.write("""
Welcome to the Password Strength Analyzer! This tool helps you evaluate and improve your password security.
Enter a password below to analyze its strength and get recommendations for improvement.
""")

# Initialize session state for password history
if 'password_history' not in st.session_state:
    st.session_state.password_history = []
if 'strength_history' not in st.session_state:
    st.session_state.strength_history = {}
if 'generated_password' not in st.session_state:
    st.session_state.generated_password = ""
if 'current_password' not in st.session_state:
    st.session_state.current_password = ""
if 'show_analysis' not in st.session_state:
    st.session_state.show_analysis = False
if 'analysis_report' not in st.session_state:
    st.session_state.analysis_report = None

# Function to check password strength
def check_password_strength(password):
    """Analyze password strength and return detailed report"""
    
    # Don't analyze empty passwords
    if not password:
        return None
    
    strength_score = 0
    max_score = 100
    feedback = []
    recommendations = []
    
    # Basic checks
    length = len(password)
    
    # Length check (up to 30 points)
    if length >= 8:
        strength_score += 10
        if length >= 12:
            strength_score += 10
            if length >= 16:
                strength_score += 10
    else:
        feedback.append("❌ Password is too short (minimum 8 characters)")
    
    # Character type checks
    has_lowercase = bool(re.search(r'[a-z]', password))
    has_uppercase = bool(re.search(r'[A-Z]', password))
    has_digits = bool(re.search(r'\d', password))
    has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))
    
    # Character diversity (up to 40 points)
    char_types = sum([has_lowercase, has_uppercase, has_digits, has_special])
    if char_types == 4:
        strength_score += 40
        feedback.append("✅ Contains all character types: lowercase, uppercase, digits, and special characters")
    elif char_types == 3:
        strength_score += 25
        feedback.append("⚠️ Contains 3 out of 4 character types")
    elif char_types == 2:
        strength_score += 10
        feedback.append("⚠️ Contains only 2 character types")
    else:
        feedback.append("❌ Contains only 1 character type")
    
    # Specific character type feedback
    if not has_lowercase:
        recommendations.append("Add lowercase letters (a-z)")
    if not has_uppercase:
        recommendations.append("Add uppercase letters (A-Z)")
    if not has_digits:
        recommendations.append("Add numbers (0-9)")
    if not has_special:
        recommendations.append("Add special characters (!@#$% etc.)")
    
    # Check for common patterns (negative scoring)
    common_patterns = [
        r'123456', r'password', r'qwerty', r'abc123', r'admin',
        r'welcome', r'letmein', r'monkey', r'dragon', r'sunshine',
        r'iloveyou', r'football', r'baseball', r'princess'
    ]
    
    for pattern in common_patterns:
        if pattern.lower() in password.lower():
            strength_score -= 20
            feedback.append(f"❌ Contains common pattern: '{pattern}'")
            recommendations.append("Avoid common words and sequences")
            break
    
    # Check for sequential characters
    sequences = ['abcdef', '123456', 'qwerty', 'asdfgh', 'zxcvbn']
    for seq in sequences:
        if seq in password.lower():
            strength_score -= 15
            feedback.append(f"❌ Contains sequential characters: '{seq}'")
            recommendations.append("Avoid keyboard sequences")
            break
    
    # Check for repeated characters
    repeated_chars = re.findall(r'(.)\1{2,}', password)
    if repeated_chars:
        strength_score -= 10
        feedback.append(f"❌ Has repeated characters: '{repeated_chars[0]}'")
        recommendations.append("Avoid repeating the same character multiple times")
    
    # Check for personal information patterns
    personal_patterns = [
        r'\b\d{4}\b',  # Year patterns
        r'birth', r'name', r'user', r'login'
    ]
    
    for pattern in personal_patterns:
        if re.search(pattern, password.lower()):
            strength_score -= 10
            feedback.append(f"⚠️ May contain personal information")
            recommendations.append("Avoid using personal information in passwords")
            break
    
    # Check entropy (simplified)
    unique_chars = len(set(password))
    entropy = length * (unique_chars / length) if length > 0 else 0
    
    if entropy >= 20:
        strength_score += 20
        feedback.append("✅ Good character diversity")
    elif entropy >= 15:
        strength_score += 10
        feedback.append("⚠️ Moderate character diversity")
    else:
        strength_score += 5
        feedback.append("⚠️ Low character diversity")
    
    # Cap the score between 0 and 100
    strength_score = max(0, min(100, strength_score))
    
    # Determine strength level
    if strength_score >= 80:
        strength_level = "Very Strong 💪"
        color = "green"
        emoji = "🛡️"
    elif strength_score >= 60:
        strength_level = "Strong 👍"
        color = "lightgreen"
        emoji = "✅"
    elif strength_score >= 40:
        strength_level = "Moderate ⚠️"
        color = "yellow"
        emoji = "⚠️"
    elif strength_score >= 20:
        strength_level = "Weak 😟"
        color = "orange"
        emoji = "😟"
    else:
        strength_level = "Very Weak ❌"
        color = "red"
        emoji = "❌"
    
    # Calculate time to crack (simplified estimation)
    charset_size = 0
    if has_lowercase:
        charset_size += 26
    if has_uppercase:
        charset_size += 26
    if has_digits:
        charset_size += 10
    if has_special:
        charset_size += 32  # Common special characters
    
    if charset_size > 0 and length > 0:
        # Very simplified brute force calculation
        combinations = charset_size ** length
        # Assuming 1 billion attempts per second (modern computer)
        seconds_to_crack = combinations / 1_000_000_000
        
        # Convert to human-readable time
        if seconds_to_crack < 60:
            crack_time = f"{seconds_to_crack:.2f} seconds"
        elif seconds_to_crack < 3600:
            crack_time = f"{seconds_to_crack/60:.2f} minutes"
        elif seconds_to_crack < 86400:
            crack_time = f"{seconds_to_crack/3600:.2f} hours"
        elif seconds_to_crack < 31536000:
            crack_time = f"{seconds_to_crack/86400:.2f} days"
        else:
            crack_time = f"{seconds_to_crack/31536000:.2f} years"
    else:
        crack_time = "Instant"
    
    # Create detailed report
    report = {
        'score': strength_score,
        'level': strength_level,
        'color': color,
        'emoji': emoji,
        'length': length,
        'has_lowercase': has_lowercase,
        'has_uppercase': has_uppercase,
        'has_digits': has_digits,
        'has_special': has_special,
        'char_types': char_types,
        'unique_chars': unique_chars,
        'entropy': entropy,
        'crack_time': crack_time,
        'feedback': feedback,
        'recommendations': recommendations,
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'password': password
    }
    
    return report

# Function to generate strong password
def generate_strong_password(length=16, include_special=True):
    """Generate a strong random password"""
    
    characters = string.ascii_letters + string.digits
    if include_special:
        characters += string.punctuation
    
    # Ensure we have at least one of each character type
    password_chars = []
    
    # Always include lowercase
    password_chars.append(random.choice(string.ascii_lowercase))
    
    # Always include uppercase
    password_chars.append(random.choice(string.ascii_uppercase))
    
    # Always include digits
    password_chars.append(random.choice(string.digits))
    
    # Include special characters if requested
    if include_special:
        password_chars.append(random.choice(string.punctuation))
    
    # Fill the rest randomly
    remaining_length = length - len(password_chars)
    if remaining_length > 0:
        password_chars.extend(random.choice(characters) for _ in range(remaining_length))
    
    # Shuffle the password
    random.shuffle(password_chars)
    
    return ''.join(password_chars)

# Main layout
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🔍 Analyze Your Password")
    
    # Create a form for password input
    with st.form(key="password_analysis_form"):
        # Password input with show/hide option
        col_input, col_show = st.columns([3, 1])
        with col_input:
            password_input = st.text_input(
                "Enter a password to analyze:",
                type="password",
                placeholder="Enter your password here...",
                key="password_input_field",
                help="The password is hidden as you type",
                value=st.session_state.current_password
            )
        
        with col_show:
            show_password = st.checkbox("Show password", key="show_password")
        
        # Display password if show is checked
        if show_password and password_input:
            st.warning(f"⚠️ Password visible: `{password_input}`")
        
        # Submit button
        submitted = st.form_submit_button("🔍 Analyze Password", type="primary", use_container_width=True)
        
        if submitted:
            if password_input:
                st.session_state.current_password = password_input
                st.session_state.show_analysis = True
                st.session_state.analysis_report = check_password_strength(password_input)
                st.rerun()
            else:
                st.error("Please enter a password to analyze!")

with col2:
    st.subheader("✨ Generate Strong Password")
    
    # Password generator options
    gen_length = st.slider("Password Length", 8, 32, 16, key="gen_length")
    include_special_chars = st.checkbox("Include Special Characters", value=True, key="include_special")
    
    if st.button("🎲 Generate Password", key="generate_btn", use_container_width=True):
        generated_password = generate_strong_password(gen_length, include_special_chars)
        st.session_state.generated_password = generated_password
        st.rerun()
    
    # Display generated password
    if st.session_state.generated_password:
        st.success("**Generated Password:**")
        
        # Create a container for the password display
        password_container = st.container()
        with password_container:
            st.code(st.session_state.generated_password, language="text")
        
        # Instructions for copying
        st.info("💡 **How to copy:** Select the password above and press Ctrl+C (or Cmd+C on Mac)")
        
        # Buttons in columns
        col_analyze, col_new = st.columns(2)
        
        with col_analyze:
            if st.button("🔍 Analyze This Password", key="analyze_gen_btn", use_container_width=True):
                st.session_state.current_password = st.session_state.generated_password
                st.session_state.show_analysis = True
                st.session_state.analysis_report = check_password_strength(st.session_state.generated_password)
                st.rerun()
        
        with col_new:
            if st.button("🔄 Generate New", key="new_gen_btn", use_container_width=True):
                st.session_state.generated_password = ""
                st.rerun()

# Display analysis results if analysis was requested
if st.session_state.show_analysis and st.session_state.analysis_report:
    report = st.session_state.analysis_report
    
    # Store in history
    st.session_state.password_history.append({
        'password': '*' * len(report['password']),
        'score': report['score'],
        'level': report['level'],
        'timestamp': report['timestamp']
    })
    
    # Store detailed report
    st.session_state.strength_history[report['timestamp']] = report
    
    # Display results
    st.subheader("📊 Analysis Results")
    
    # Score and level
    col_score, col_level, col_time = st.columns(3)
    
    with col_score:
        st.metric("Strength Score", f"{report['score']}/100")
    
    with col_level:
        st.metric("Strength Level", report['level'])
    
    with col_time:
        st.metric("Estimated Crack Time", report['crack_time'])
    
    # Visual progress bar
    st.progress(report['score'] / 100)
    st.caption(f"Password Strength: {report['score']}%")
    
    # Detailed breakdown
    st.subheader("📋 Detailed Breakdown")
    
    # Character type analysis
    st.write("**Character Types Used:**")
    col_types = st.columns(4)
    
    type_data = [
        ("Lowercase", report['has_lowercase']),
        ("Uppercase", report['has_uppercase']),
        ("Digits", report['has_digits']),
        ("Special", report['has_special'])
    ]
    
    for col, (type_name, has_type) in zip(col_types, type_data):
        with col:
            if has_type:
                st.success(f"✅ {type_name}")
            else:
                st.error(f"❌ {type_name}")
    
    # Password metrics
    st.write("**Password Metrics:**")
    col_metrics = st.columns(3)
    
    with col_metrics[0]:
        st.info(f"**Length:** {report['length']} characters")
    
    with col_metrics[1]:
        st.info(f"**Unique Characters:** {report['unique_chars']}")
    
    with col_metrics[2]:
        st.info(f"**Character Types:** {report['char_types']}/4")
    
    # Feedback section
    st.subheader("📝 Feedback & Recommendations")
    
    if report['feedback']:
        for item in report['feedback']:
            if item.startswith("✅"):
                st.success(item)
            elif item.startswith("⚠️"):
                st.warning(item)
            elif item.startswith("❌"):
                st.error(item)
            else:
                st.info(item)
    
    # Recommendations
    if report['recommendations']:
        st.write("**💡 Recommendations for Improvement:**")
        for rec in report['recommendations']:
            st.write(f"- {rec}")
    
    # Password entropy visualization
    st.subheader("📈 Password Entropy Analysis")
    
    # Create a simple bar chart
    fig, ax = plt.subplots(figsize=(10, 4))
    
    categories = ['Length', 'Unique Chars', 'Char Types', 'Entropy']
    values = [report['length'], report['unique_chars'], report['char_types'], report['entropy']]
    colors = ['blue', 'green', 'orange', 'purple']
    
    bars = ax.bar(categories, values, color=colors)
    ax.set_ylabel('Value')
    ax.set_title('Password Characteristics')
    
    # Add value labels on bars
    for bar, value in zip(bars, values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
               f'{value:.1f}', ha='center', va='bottom')
    
    st.pyplot(fig)
    plt.close(fig)  # Close the figure to prevent memory issues

# Additional features in expanders
st.markdown("---")

col_feat1, col_feat2 = st.columns(2)

with col_feat1:
    with st.expander("📚 Password Guidelines", expanded=False):
        st.write("""
        ### Strong Password Guidelines:
        
        1. **Length Matters**: Use at least 12-16 characters
        2. **Mix Character Types**: Include uppercase, lowercase, numbers, and symbols
        3. **Avoid Common Words**: Don't use dictionary words or common phrases
        4. **No Personal Info**: Avoid names, birthdays, or other personal information
        5. **Unique Passwords**: Use different passwords for different accounts
        6. **Consider Passphrases**: Use a memorable phrase with variations
        
        ### Examples:
        - ❌ Weak: `password123`
        - ⚠️ Moderate: `P@ssw0rd`
        - ✅ Strong: `C0mpl3xP@$$w0rd!`
        - 💪 Very Strong: `BlueDragon$Fly3s@Sunset2024!`
        """)

with col_feat2:
    with st.expander("🔒 Password Security Tips", expanded=False):
        st.write("""
        ### Security Best Practices:
        
        1. **Use a Password Manager**: Tools like LastPass, 1Password, or Bitwarden
        2. **Enable 2FA**: Always use Two-Factor Authentication when available
        3. **Regular Updates**: Change passwords periodically (every 90 days)
        4. **Check Breaches**: Use haveibeenpwned.com to check for breaches
        5. **Avoid Public Wi-Fi**: Don't enter passwords on unsecured networks
        6. **Be Wary of Phishing**: Never enter passwords on suspicious sites
        
        ### Common Mistakes to Avoid:
        - Using the same password everywhere
        - Writing passwords on paper
        - Sharing passwords via email/text
        - Using easily guessable security questions
        """)

# Password History Section
if st.session_state.password_history:
    st.markdown("---")
    st.subheader("📜 Password History")
    
    # Convert history to DataFrame for display
    history_df = pd.DataFrame(st.session_state.password_history)
    
    # Display as metrics
    cols = st.columns(4)
    
    if not history_df.empty:
        with cols[0]:
            avg_score = history_df['score'].mean()
            st.metric("Average Score", f"{avg_score:.1f}/100")
        
        with cols[1]:
            best_score = history_df['score'].max()
            st.metric("Best Score", f"{best_score}/100")
        
        with cols[2]:
            total_tested = len(history_df)
            st.metric("Total Tested", total_tested)
        
        with cols[3]:
            strong_count = len([level for level in history_df['level'] if 'Strong' in level or 'Very Strong' in level])
            st.metric("Strong Passwords", strong_count)
    
    # Show recent tests in a nicer format
    st.write("**Recent Password Tests:**")
    
    # Get last 5 entries
    recent_entries = st.session_state.password_history[-5:]
    
    for i, entry in enumerate(reversed(recent_entries), 1):
        # Create a colored badge based on score
        score = entry['score']
        if score >= 80:
            badge_color = "🟢"
        elif score >= 60:
            badge_color = "🟡"
        elif score >= 40:
            badge_color = "🟠"
        else:
            badge_color = "🔴"
        
        col1, col2, col3 = st.columns([1, 3, 3])
        with col1:
            st.write(f"{badge_color}")
        with col2:
            st.write(entry['password'])
        with col3:
            st.write(f"{entry['level']} ({entry['score']}/100)")

# Clear History Button
if st.session_state.password_history:
    if st.button("🗑️ Clear History", key="clear_history_btn"):
        st.session_state.password_history = []
        st.session_state.strength_history = {}
        st.session_state.show_analysis = False
        st.session_state.analysis_report = None
        st.rerun()

# Reset analysis button
if st.session_state.show_analysis:
    if st.button("🔄 Reset Analysis", key="reset_analysis_btn"):
        st.session_state.show_analysis = False
        st.session_state.analysis_report = None
        st.session_state.current_password = ""
        st.rerun()

# Footer
st.markdown("---")
st.caption("🔐 Level 2 - Task 3 | Password Strength Checker | Python Development Internship | Cognifyz Technologies")

# Add some statistics
with st.expander("📊 Password Statistics (Fun Facts)", expanded=False):
    st.write("""
    ### Did You Know?
    
    - **81%** of company data breaches are due to weak passwords
    - **23 million** accounts worldwide use "123456" as their password
    - It takes about **3 hours** to crack an 8-character password with only lowercase letters
    - Adding just one uppercase letter increases crack time to **3 days**
    - A 12-character password with mixed characters could take **34,000 years** to crack!
    - **59%** of people use the same password everywhere
    - The most common password in 2023 was still "password"
    
    ### Password Creation Methods:
    1. **Acronym Method**: Use the first letters of a sentence
       - "I love to visit the beach in summer 2024!" → `Il2vtbIs2024!`
    
    2. **Keyboard Patterns**: Create patterns while alternating character types
       - `qWeRtY123!@#`
    
    3. **Substitution Method**: Replace letters with similar-looking symbols
       - "password" → `P@$$w0rd`
    """)