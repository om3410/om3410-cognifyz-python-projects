# string_reversal_app.py
# Level 1 - Task 1: String Reversal
# Python Development Internship - Cognifyz Technologies

import streamlit as st
import random
import string

# Set up the page
st.set_page_config(
    page_title="String Reversal Tool",
    page_icon="🔁",
    layout="wide"
)

# Custom CSS for better appearance
st.markdown("""
<style>
    .big-font {
        font-size: 28px !important;
        font-weight: bold;
        color: #1E3A8A;
        text-align: center;
    }
    .result-box {
        background-color: #F3F4F6;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #3B82F6;
        margin-top: 20px;
    }
    .example-btn {
        width: 100%;
        margin-bottom: 5px;
    }
    .stats-card {
        background: white;
        padding: 10px;
        border-radius: 8px;
        border: 1px solid #E5E7EB;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_text' not in st.session_state:
    st.session_state.current_text = ""
if 'reversed_result' not in st.session_state:
    st.session_state.reversed_result = ""
if 'show_results' not in st.session_state:
    st.session_state.show_results = False
if 'use_random_example' not in st.session_state:
    st.session_state.use_random_example = False
if 'random_text' not in st.session_state:
    st.session_state.random_text = ""

# Function to generate random text
def generate_random_text():
    examples = [
        "Hello, World! Welcome to Python Development.",
        "Cognifyz Technologies offers amazing internship opportunities.",
        "Data Science and AI are transforming industries worldwide.",
        "Python is a powerful programming language for web development.",
        "The quick brown fox jumps over the lazy dog.",
        "Streamlit makes it easy to create beautiful web apps.",
        "Machine Learning algorithms can predict future trends.",
        "Artificial Intelligence is revolutionizing healthcare and education.",
        "Web development with Python and Django is highly efficient.",
        "Cloud computing provides scalable solutions for businesses."
    ]
    return random.choice(examples)

# Title and introduction
st.markdown('<p class="big-font">String Reversal Tool</p>', unsafe_allow_html=True)
st.write("**Python Development Internship - Level 1 Task 1**")
st.write("---")

# main layout
main_col, side_col = st.columns([3, 1])

with main_col:
    # Text input section
    st.subheader("Enter Your Text")
    
    # Generate random text if requested
    if st.session_state.use_random_example:
        random_text = generate_random_text()
        st.session_state.random_text = random_text
        st.session_state.use_random_example = False
    
    # Get current text value
    current_value = st.session_state.random_text if st.session_state.random_text else ""
    
    # Text input area
    user_input = st.text_area(
        "Type or paste your text below:",
        value=current_value,
        height=120,
        placeholder="Enter text to reverse...",
        key="text_input",
        help="You can type directly or use the example buttons"
    )
    
    # Reset random text after displaying
    if st.session_state.random_text:
        st.session_state.random_text = ""
    
    # Reversal options
    st.subheader("Reversal Options")
    opt_col1, opt_col2 = st.columns(2)
    
    with opt_col1:
        preserve_spaces = st.checkbox("Preserve spaces", value=True, 
                                     help="Maintain original spacing")
        case_sensitive = st.checkbox("Case sensitive", value=True,
                                    help="Keep original letter casing")
    
    with opt_col2:
        remove_punctuation = st.checkbox("Remove punctuation", value=False,
                                        help="Strip out punctuation marks")
        reverse_words = st.checkbox("Reverse words only", value=False,
                                   help="Reverse word order instead of characters")
    
    # Action buttons
    st.write("")  # Spacer
    
    btn_col1, btn_col2, btn_col3 = st.columns(3)
    
    with btn_col1:
        reverse_clicked = st.button("Reverse Text", 
                                   type="primary", 
                                   use_container_width=True,
                                   help="Click to reverse the entered text")
    
    with btn_col2:
        random_clicked = st.button("Random Example", 
                                  use_container_width=True,
                                  help="Generate a random text example")
    
    with btn_col3:
        clear_clicked = st.button("Clear All", 
                                 use_container_width=True,
                                 help="Clear all text and results")
    
    # Handle button clicks
    if random_clicked:
        st.session_state.use_random_example = True
        st.rerun()
    
    if clear_clicked:
        st.session_state.current_text = ""
        st.session_state.reversed_result = ""
        st.session_state.show_results = False
        st.session_state.use_random_example = False
        st.session_state.random_text = ""
        st.rerun()
    
    # Process reversal
    if reverse_clicked:
        if user_input:
            # Store original text
            st.session_state.current_text = user_input
            
            # Apply preprocessing
            text_to_process = user_input
            
            if remove_punctuation:
                text_to_process = text_to_process.translate(
                    str.maketrans('', '', string.punctuation)
                )
            
            # Perform reversal
            if reverse_words:
                # Reverse word order
                words = text_to_process.split()
                reversed_text = ' '.join(words[::-1])
            else:
                # Reverse character order
                if preserve_spaces:
                    reversed_text = text_to_process[::-1]
                else:
                    # Remove spaces then reverse
                    text_no_spaces = text_to_process.replace(' ', '')
                    reversed_text = text_no_spaces[::-1]
            
            # Store result
            st.session_state.reversed_result = reversed_text
            st.session_state.show_results = True
            
            # Show success message
            st.success("Text reversed successfully!")
            
            # Force display of results
            st.rerun()
        else:
            st.warning("Please enter some text first!")
    
    # Display results
    if st.session_state.show_results and st.session_state.reversed_result:
        st.markdown("---")
        st.subheader("Reversal Results")
        
        # Results container
        with st.container():
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            
            # Original and reversed text
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Original Text:**")
                st.info(st.session_state.current_text)
            
            with col2:
                st.markdown("**Reversed Text:**")
                st.success(st.session_state.reversed_result)
            
            # Statistics
            st.markdown("---")
            st.markdown("**Text Statistics**")
            
            # Calculate statistics
            original = st.session_state.current_text
            stats = {
                "Characters": len(original),
                "Words": len(original.split()),
                "Lines": original.count('\n') + 1,
                "Spaces": original.count(' '),
                "Digits": sum(c.isdigit() for c in original),
                "Letters": sum(c.isalpha() for c in original)
            }
            
            # Display stats in columns
            stat_cols = st.columns(6)
            for idx, (label, value) in enumerate(stats.items()):
                with stat_cols[idx % 6]:
                    st.metric(label, value)
            
            # Palindrome check
            st.markdown("---")
            st.markdown("**Palindrome Analysis**")
            
            # Clean text for palindrome check
            cleaned = ''.join(c.lower() for c in original if c.isalnum())
            
            if cleaned and cleaned == cleaned[::-1]:
                st.success("This text is a palindrome!")
                st.balloons()
            elif cleaned:
                st.info("This text is not a palindrome")
            else:
                st.warning("No alphanumeric characters to check")
            
            # Copy functionality
            st.markdown("---")
            copy_col1, copy_col2 = st.columns(2)
            
            with copy_col1:
                if st.button("Copy Reversed Text", use_container_width=True):
                    st.code(st.session_state.reversed_result)
                    st.success("Text ready to copy from above!")
            
            with copy_col2:
                if st.button("Reverse Again", use_container_width=True):
                    st.session_state.show_results = False
                    st.rerun()
            
            st.markdown('</div>', unsafe_allow_html=True)

with side_col:
    # Information panel
    st.subheader("About This Task")
    
    # Learning objectives
    st.markdown("""
    <div style="background-color:#F0F9FF; padding:15px; border-radius:8px; margin-bottom:15px;">
    <h5 style="color:#0369A1;">Learning Objectives</h5>
    <ul style="font-size:14px;">
    <li>Master string manipulation in Python</li>
    <li>Understand Python slicing syntax</li>
    <li>Learn text processing techniques</li>
    <li>Practice algorithm implementation</li>
    <li>Build interactive applications</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Code example
    st.subheader("Python Code")
    
    python_code = '''
# Method 1: Using slicing (Most efficient)
def reverse_string_slicing(text):
    return text[::-1]

# Method 2: Using reversed() function
def reverse_string_reversed(text):
    return ''.join(reversed(text))

# Method 3: Using loop
def reverse_string_loop(text):
    result = ""
    for char in text:
        result = char + result
    return result

# Example usage
text = "hello"
print(f"Original: {text}")
print(f"Reversed (slicing): {reverse_string_slicing(text)}")
'''
    
    st.code(python_code, language='python')
    
    # Quick examples
    st.subheader("Quick Examples")
    
    examples = [
        ("Hello", "olleH"),
        ("Python", "nohtyP"),
        ("12345", "54321"),
        ("racecar", "racecar (palindrome!)"),
        ("Cognifyz", "zyfingoC")
    ]
    
    for text, result in examples:
        if st.button(f"Try: {text}", key=f"ex_{text}", use_container_width=True):
            st.session_state.random_text = text
            st.rerun()
    
    # Additional info
    st.markdown("---")
    st.markdown("""
    **Company:** Cognifyz Technologies  
    **Program:** Python Development  
    **Level:** 1  
    **Task:** String Reversal  
    **Internship:** Data Science & AI  
    """)
    
    # Hashtags
    st.markdown("---")
    st.markdown("**Share with hashtags:**")
    st.code("#cognifyz #cognifyzTech #python #internship")

# Footer
st.markdown("---")
footer1, footer2, footer3= st.columns(3)

with footer1:
    st.markdown("**Developed By:** Om Pandurang Rewaskar")
    st.caption("Python Development Program")

with footer2:
    st.markdown("**Task Status:** Complete")
    st.caption("Ready for submission")

with footer3:
    st.markdown("**Built With:** Streamlit")
    st.caption("Interactive Python App")
    
# Instructions in expander
with st.expander("How to Run & Submit", expanded=False):
    st.markdown("""
    ### Running the Application
    
    1. **Install Streamlit:**
       ```bash
       pip install streamlit
       ```
    
    2. **Save the code** as `string_reversal.py`
    
    3. **Run the application:**
       ```bash
       streamlit run string_reversal.py
       ```
    
    4. **Open browser** to the shown URL (usually http://localhost:8501)
    
    ### Task Submission Requirements
    
    1. **Create a video** showcasing:
       - Application functionality
       - Different reversal options
       - Results analysis
    
    2. **Post on LinkedIn** with:
       - Working application demo
       - Code explanation
       - Hashtags: #cognifyz #cognifyzTech
    
    3. **Mention Cognifyz Technologies** in your post
    
    ### Features Demonstrated
    
    - String reversal implementation
    - Multiple reversal methods
    - Text statistics
    - Palindrome detection
    - User-friendly interface
    - Error handling
    """)

# Show welcome message on first load
if 'welcome_shown' not in st.session_state:
    st.balloons()
    st.toast("String Reversal Tool Loaded Successfully!", icon="✅")
    st.session_state.welcome_shown = True

# Application status
st.sidebar.markdown("### App Status")
if st.session_state.show_results:
    st.sidebar.success("Results Ready")
    st.sidebar.info(f"Text Length: {len(st.session_state.current_text)} chars")
else:
    st.sidebar.info("Ready for Input")