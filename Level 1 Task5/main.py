import streamlit as st

# Function to check if a string is palindrome
def is_palindrome(text):
    # Remove spaces and convert to lowercase for case-insensitive checking
    cleaned_text = ''.join(char.lower() for char in text if char.isalnum())
    return cleaned_text == cleaned_text[::-1]

# Streamlit app
st.set_page_config(page_title="Palindrome Checker", page_icon="🔁")

st.title("🔁 Palindrome Checker")
st.markdown("---")
st.write("A palindrome is a word, phrase, or sequence that reads the same backward as forward (e.g., 'madam', 'racecar').")

# Input section
user_input = st.text_input(
    "Enter a word or phrase:",
    placeholder="e.g., madam, racecar, A man a plan a canal Panama",
    help="Enter any text to check if it's a palindrome"
)

# Options for checking
col1, col2 = st.columns(2)
with col1:
    case_sensitive = st.checkbox("Case sensitive", value=False)
with col2:
    ignore_spaces = st.checkbox("Ignore spaces", value=True)

if st.button("Check Palindrome", type="primary"):
    if user_input.strip() == "":
        st.warning("Please enter some text to check!")
    else:
        # Prepare text based on options
        text_to_check = user_input
        
        if not case_sensitive:
            text_to_check = text_to_check.lower()
        
        if ignore_spaces:
            text_to_check = ''.join(text_to_check.split())
        
        # Remove non-alphanumeric characters
        alphanumeric_text = ''.join(char for char in text_to_check if char.isalnum())
        
        # Check if palindrome
        if alphanumeric_text == alphanumeric_text[::-1]:
            st.success(f"**'{user_input}'** is a palindrome!")
            
            # Show comparison
            st.write("**Comparison:**")
            col_left, col_center, col_right = st.columns([1, 1, 1])
            with col_left:
                st.info(f"**Original:**\n{user_input}")
            with col_center:
                st.markdown("→")
            with col_right:
                st.info(f"**Reversed:**\n{user_input[::-1]}")
        else:
            st.error(f"**'{user_input}'** is NOT a palindrome.")
            
            # Show why it's not a palindrome
            st.write("**Why it's not a palindrome:**")
            original_clean = alphanumeric_text
            reversed_clean = alphanumeric_text[::-1]
            
            col_left, col_center, col_right = st.columns([1, 1, 1])
            with col_left:
                st.info(f"**Cleaned text:**\n{original_clean}")
            with col_center:
                st.markdown("≠")
            with col_right:
                st.info(f"**Reversed cleaned text:**\n{reversed_clean}")

# Examples section
st.markdown("---")
st.subheader("Palindrome Examples")

examples = [
    "madam",
    "racecar",
    "level",
    "radar",
    "A man a plan a canal Panama",
    "Never odd or even",
    "12321",
    "Was it a car or a cat I saw?"
]

# Create columns for examples
cols = st.columns(3)
for i, example in enumerate(examples):
    with cols[i % 3]:
        if is_palindrome(example):
            st.success(f"✓ {example}")
        else:
            # Check without spaces and case
            cleaned = ''.join(char.lower() for char in example if char.isalnum())
            if cleaned == cleaned[::-1]:
                st.info(f"✓ {example}")
            else:
                st.error(f"✗ {example}")

# Explanation
st.markdown("---")
st.subheader("How It Works")
st.write("""
1. **Input Processing**: The text is cleaned by:
   - Optionally converting to lowercase (if case-insensitive)
   - Optionally removing spaces
   - Removing special characters and punctuation

2. **Comparison**: The cleaned text is compared with its reverse

3. **Result**: If they match exactly, it's a palindrome!
""")

st.caption("Level 1 - Task 5 | Python Development Internship | Cognifyz Technologies")