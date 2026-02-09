# email_validator_app.py
# Level 1 - Task 3: Email Validator
# Python Development Internship - Cognifyz Technologies

import streamlit as st
import re
import random
import pandas as pd
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Email Validator",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS styling
st.markdown("""
<style>
    .main-title {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E40AF;
        text-align: center;
        margin-bottom: 0.5rem;
        background: linear-gradient(90deg, #1E40AF, #3B82F6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .sub-title {
        color: #4B5563;
        text-align: center;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .task-card {
        background: linear-gradient(135deg, #E0F2FE 0%, #BAE6FD 100%);
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #0EA5E9;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .valid-card {
        background: linear-gradient(135deg, #DCFCE7 0%, #BBF7D0 100%);
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #22C55E;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .invalid-card {
        background: linear-gradient(135deg, #FEE2E2 0%, #FECACA 100%);
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #EF4444;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .analysis-card {
        background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%);
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #F59E0B;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .email-display {
        font-family: 'Courier New', monospace;
        font-size: 1.2rem;
        padding: 10px;
        border-radius: 8px;
        margin: 10px 0;
        text-align: center;
    }
    .valid-email {
        background-color: #DCFCE7;
        color: #166534;
        border: 2px solid #22C55E;
    }
    .invalid-email {
        background-color: #FEE2E2;
        color: #991B1B;
        border: 2px solid #EF4444;
    }
    .checkmark {
        color: #22C55E;
        font-size: 1.5rem;
    }
    .crossmark {
        color: #EF4444;
        font-size: 1.5rem;
    }
    .stButton > button {
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    .requirement-list li {
        margin-bottom: 8px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'email_input' not in st.session_state:
    st.session_state.email_input = ""
if 'validation_result' not in st.session_state:
    st.session_state.validation_result = None
if 'validation_details' not in st.session_state:
    st.session_state.validation_details = {}
if 'validation_history' not in st.session_state:
    st.session_state.validation_history = []
if 'use_random_email' not in st.session_state:
    st.session_state.use_random_email = False
if 'bulk_emails' not in st.session_state:
    st.session_state.bulk_emails = ""

# Email validation function
def validate_email(email):
    """Comprehensive email validation function"""
    results = {
        'is_valid': False,
        'checks': {},
        'errors': [],
        'suggestions': []
    }
    
    # Check 1: Email is not empty
    if not email or email.strip() == "":
        results['checks']['not_empty'] = False
        results['errors'].append("Email cannot be empty")
        return results
    
    email = email.strip()
    results['checks']['not_empty'] = True
    
    # Check 2: Basic email regex pattern
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        results['checks']['basic_format'] = False
        results['errors'].append("Invalid email format")
        return results
    results['checks']['basic_format'] = True
    
    # Split email into local and domain parts
    try:
        local_part, domain_part = email.split('@')
    except ValueError:
        results['checks']['has_at_symbol'] = False
        results['errors'].append("Missing @ symbol")
        return results
    
    results['checks']['has_at_symbol'] = True
    
    # Check 3: Local part validation
    if len(local_part) == 0:
        results['checks']['local_not_empty'] = False
        results['errors'].append("Local part (before @) cannot be empty")
    elif len(local_part) > 64:
        results['checks']['local_length'] = False
        results['errors'].append("Local part is too long (max 64 characters)")
    else:
        results['checks']['local_not_empty'] = True
        results['checks']['local_length'] = True
    
    # Check 4: Domain part validation
    if len(domain_part) == 0:
        results['checks']['domain_not_empty'] = False
        results['errors'].append("Domain part (after @) cannot be empty")
    elif len(domain_part) > 255:
        results['checks']['domain_length'] = False
        results['errors'].append("Domain is too long (max 255 characters)")
    elif domain_part.count('.') == 0:
        results['checks']['has_dot'] = False
        results['errors'].append("Domain must contain at least one dot (.)")
    else:
        results['checks']['domain_not_empty'] = True
        results['checks']['domain_length'] = True
        results['checks']['has_dot'] = True
    
    # Check 5: Domain extension validation
    domain_parts = domain_part.split('.')
    tld = domain_parts[-1]
    
    if len(tld) < 2:
        results['checks']['tld_length'] = False
        results['errors'].append("Top-level domain must be at least 2 characters")
    else:
        results['checks']['tld_length'] = True
    
    # Check 6: No consecutive dots
    if '..' in email:
        results['checks']['no_consecutive_dots'] = False
        results['errors'].append("Email cannot contain consecutive dots")
    else:
        results['checks']['no_consecutive_dots'] = True
    
    # Check 7: No spaces in email
    if ' ' in email:
        results['checks']['no_spaces'] = False
        results['errors'].append("Email cannot contain spaces")
    else:
        results['checks']['no_spaces'] = True
    
    # Check 8: Valid characters only
    invalid_chars_pattern = r'[^a-zA-Z0-9._%+-@]'
    if re.search(invalid_chars_pattern, email.replace('@', '').replace('.', '')):
        results['checks']['valid_chars'] = False
        results['errors'].append("Email contains invalid characters")
    else:
        results['checks']['valid_chars'] = True
    
    # Determine overall validity
    all_checks_passed = all(results['checks'].values())
    results['is_valid'] = all_checks_passed
    
    # Add suggestions if valid
    if results['is_valid']:
        results['suggestions'].append("✓ Email is properly formatted")
        results['suggestions'].append(f"✓ Local part: {local_part}")
        results['suggestions'].append(f"✓ Domain: {domain_part}")
        results['suggestions'].append(f"✓ TLD: .{tld}")
    
    return results

# Generate random email examples
def generate_random_email(valid=True):
    """Generate random email addresses for testing"""
    domains = ['gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com', 
               'company.co', 'university.edu', 'organization.org']
    
    first_names = ['john', 'jane', 'alex', 'sarah', 'mike', 'lisa', 'david', 'emily']
    last_names = ['smith', 'johnson', 'williams', 'brown', 'jones', 'garcia', 'miller']
    separators = ['.', '_', '']
    
    if valid:
        first = random.choice(first_names)
        last = random.choice(last_names)
        sep = random.choice(separators)
        domain = random.choice(domains)
        
        local_part = f"{first}{sep}{last}"
        # Add random numbers sometimes
        if random.random() > 0.5:
            local_part += str(random.randint(1, 99))
        
        return f"{local_part}@{domain}"
    else:
        # Generate invalid emails
        invalid_patterns = [
            f"user@{random.choice(domains).split('.')[0]}",  # No TLD
            f"user{random.choice(['', ' '])}@domain.com",  # Space in email
            f"user@.com",  # No domain name
            f"@domain.com",  # No local part
            f"user@domain",  # No TLD
            f"user@domain..com",  # Double dots
            f"user<@domain.com",  # Invalid character
            f"user@domain.c",  # TLD too short
            "justastring",  # No @ symbol
            f"user@{'a'*300}.com"  # Domain too long
        ]
        return random.choice(invalid_patterns)

# Get email type/category
def get_email_category(email):
    """Categorize email by domain type"""
    if not email or '@' not in email:
        return "Invalid"
    
    domain = email.split('@')[1].lower()
    
    if any(x in domain for x in ['.edu', '.ac.', 'university']):
        return "Educational"
    elif any(x in domain for x in ['.gov', '.mil']):
        return "Government"
    elif any(x in domain for x in ['.org', 'nonprofit']):
        return "Organization"
    elif any(x in domain for x in ['.com', '.biz', '.shop']):
        return "Commercial"
    elif any(x in domain for x in ['.net', '.tech', '.io']):
        return "Technology"
    elif any(x in domain for x in ['.co', '.inc', 'corp']):
        return "Corporate"
    else:
        return "Personal"

# Header section
st.markdown('<div class="main-title">Email Validator</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Level 1 - Task 3: Python Development Internship</div>', unsafe_allow_html=True)

# Task description
with st.container():
    st.markdown("""
    <div class="task-card">
        <h3 style="color: #0369A1; margin-top: 0;">Task Description</h3>
        <p style="font-size: 1.1rem;">
            <strong>Objective:</strong> Develop a Python function that validates whether a given string is a valid email address.<br>
            <strong>Requirements:</strong> Implement checks for format, including presence of "@" symbol and domain name.<br>
            <strong>Extended:</strong> Added comprehensive validation with detailed analysis and bulk validation.
        </p>
    </div>
    """, unsafe_allow_html=True)

# Create main layout tabs
tab1, tab2, tab3 = st.tabs(["Single Email Validation", "Bulk Email Validation", "Learning Resources"])

with tab1:
    # Single email validation
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        # Input section
        st.subheader("Enter Email Address")
        
        # Generate random email if requested
        if st.session_state.use_random_email:
            is_valid_example = random.choice([True, False])
            random_email = generate_random_email(is_valid_example)
            st.session_state.email_input = random_email
            st.session_state.use_random_email = False
            
            if is_valid_example:
                st.success(f"Generated valid email example")
            else:
                st.warning(f"Generated invalid email example")
        
        # Email input
        email_input = st.text_input(
            "Email Address:",
            value=st.session_state.email_input,
            placeholder="Enter email address to validate...",
            key="single_email_input",
            help="Enter a single email address for validation"
        )
        
        # Action buttons
        st.write("")  # Spacer
        
        btn_col1, btn_col2, btn_col3 = st.columns(3)
        
        with btn_col1:
            validate_clicked = st.button(
                "Validate Email", 
                type="primary", 
                use_container_width=True,
                help="Validate the entered email address"
            )
        
        with btn_col2:
            if st.button("Random Email", use_container_width=True, help="Generate random email example"):
                st.session_state.use_random_email = True
                st.rerun()
        
        with btn_col3:
            if st.button("Clear", use_container_width=True, help="Clear input and results"):
                st.session_state.email_input = ""
                st.session_state.validation_result = None
                st.rerun()
        
        # Quick test emails
        st.markdown("### Quick Test Emails")
        
        test_cols = st.columns(4)
        test_emails = [
            ("Valid", "john.doe@gmail.com"),
            ("Invalid", "invalid@email"),
            ("No @", "justastring"),
            ("Double dots", "user@domain..com")
        ]
        
        for idx, (label, email) in enumerate(test_emails):
            with test_cols[idx]:
                if st.button(label, key=f"test_{idx}", use_container_width=True):
                    st.session_state.email_input = email
                    st.rerun()
        
        # Email validation rules
        with st.expander("Email Validation Rules", expanded=True):
            st.markdown("""
            <div class="requirement-list">
            <h4>A valid email must have:</h4>
            <ul>
            <li>One @ symbol separating local and domain parts</li>
            <li>Local part (before @): 1-64 characters</li>
            <li>Domain part (after @): 1-255 characters</li>
            <li>At least one dot (.) in domain part</li>
            <li>Top-level domain: 2+ characters</li>
            <li>No spaces in the email</li>
            <li>No consecutive dots</li>
            <li>Valid characters only: letters, numbers, . _ % + -</li>
            </ul>
            
            <h4>Common invalid patterns:</h4>
            <ul>
            <li>Missing @ symbol</li>
            <li>No domain extension (.com, .org, etc.)</li>
            <li>Spaces in email address</li>
            <li>Double dots (..)</li>
            <li>Special characters like <, >, (, )</li>
            <li>Domain starting or ending with dot</li>
            </ul>
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        # Process validation if button clicked
        if validate_clicked and email_input:
            st.session_state.email_input = email_input
            validation_results = validate_email(email_input)
            st.session_state.validation_result = validation_results['is_valid']
            st.session_state.validation_details = validation_results
            
            # Add to history
            history_entry = {
                "timestamp": datetime.now().strftime("%H:%M:%S"),
                "email": email_input,
                "valid": validation_results['is_valid'],
                "category": get_email_category(email_input)
            }
            st.session_state.validation_history.insert(0, history_entry)
            
            # Keep only last 20 entries
            if len(st.session_state.validation_history) > 20:
                st.session_state.validation_history = st.session_state.validation_history[:20]
        
        # Display validation results
        if st.session_state.validation_result is not None:
            validation_details = st.session_state.validation_details
            
            if validation_details['is_valid']:
                st.subheader("Valid Email Address")
                
                with st.container():
                    st.markdown('<div class="valid-card">', unsafe_allow_html=True)
                    
                    # Display email
                    st.markdown(f'<div class="email-display valid-email">{st.session_state.email_input}</div>', unsafe_allow_html=True)
                    
                    # Success message
                    st.markdown("### Validation Successful!")
                    st.success("All email validation checks passed successfully.")
                    
                    # Detailed analysis
                    st.markdown("---")
                    st.markdown("### Detailed Analysis")
                    
                    # Split email parts
                    local_part, domain_part = st.session_state.email_input.split('@')
                    domain_parts = domain_part.split('.')
                    tld = domain_parts[-1]
                    
                    analysis_cols = st.columns(3)
                    
                    with analysis_cols[0]:
                        st.metric("Local Part", local_part)
                        st.caption(f"Length: {len(local_part)} chars")
                    
                    with analysis_cols[1]:
                        st.metric("Domain", domain_part)
                        st.caption(f"Length: {len(domain_part)} chars")
                    
                    with analysis_cols[2]:
                        st.metric("TLD", f".{tld}")
                        st.caption(f"Length: {len(tld)} chars")
                    
                    # Email category
                    category = get_email_category(st.session_state.email_input)
                    st.markdown(f"**Email Category:** {category}")
                    
                    # All passed checks
                    st.markdown("---")
                    st.markdown("### All Validation Checks Passed")
                    
                    for check_name, passed in validation_details['checks'].items():
                        if passed:
                            check_display = check_name.replace('_', ' ').title()
                            st.markdown(f"✓ {check_display}")
                    
                    # Suggestions
                    if validation_details['suggestions']:
                        st.markdown("---")
                        st.markdown("### Suggestions")
                        for suggestion in validation_details['suggestions']:
                            st.info(suggestion)
                    
                    st.markdown('</div>', unsafe_allow_html=True)
            
            else:
                st.subheader("Invalid Email Address")
                
                with st.container():
                    st.markdown('<div class="invalid-card">', unsafe_allow_html=True)
                    
                    # Display email
                    st.markdown(f'<div class="email-display invalid-email">{st.session_state.email_input}</div>', unsafe_allow_html=True)
                    
                    # Error message
                    st.markdown("### Validation Failed!")
                    st.error("The email address failed one or more validation checks.")
                    
                    # Error details
                    st.markdown("---")
                    st.markdown("### Error Details")
                    
                    for error in validation_details['errors']:
                        st.markdown(f"{error}")
                    
                    # Failed checks
                    st.markdown("---")
                    st.markdown("### Failed Validation Checks")
                    
                    for check_name, passed in validation_details['checks'].items():
                        if not passed:
                            check_display = check_name.replace('_', ' ').title()
                            st.markdown(f"✗ {check_display}")
                    
                    # Suggestions for correction
                    st.markdown("---")
                    st.markdown("### How to Fix")
                    
                    if "Invalid email format" in validation_details['errors']:
                        st.info("Use format: localpart@domain.tld")
                    
                    if "Missing @ symbol" in validation_details['errors']:
                        st.info("Add @ symbol between local and domain parts")
                    
                    if "Domain must contain at least one dot" in validation_details['errors']:
                        st.info("Domain should have format: domainname.tld (like gmail.com)")
                    
                    if "Email cannot contain spaces" in validation_details['errors']:
                        st.info("Remove any spaces from the email address")
                    
                    if "Email contains invalid characters" in validation_details['errors']:
                        st.info("Use only letters, numbers, and these special characters: . _ % + -")
                    
                    st.markdown('</div>', unsafe_allow_html=True)
        
        elif validate_clicked and not email_input:
            st.warning("Please enter an email address to validate")
        
        else:
            # Placeholder for results
            with st.container():
                st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
                st.markdown("### Results Will Appear Here")
                st.info("Enter an email address and click 'Validate Email' to see the validation results.")
                st.markdown("""
                **What to expect:**
                - Validation status
                - Detailed analysis
                - Specific checks performed
                - Suggestions for improvement
                """)
                st.markdown('</div>', unsafe_allow_html=True)

with tab2:
    # Bulk email validation
    st.subheader("Bulk Email Validation")
    
    with st.container():
        st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
        
        st.markdown("""
        **Upload or paste multiple email addresses for batch validation**
        - Separate emails with commas, spaces, or new lines
        - Get statistics on valid vs invalid emails
        - Export results for further analysis
        """)
        
        # Bulk email input
        bulk_input = st.text_area(
            "Enter multiple email addresses:",
            value=st.session_state.bulk_emails,
            height=150,
            placeholder="Enter emails separated by commas, spaces, or new lines...\nExample: john@email.com, jane@test.org, invalid@email",
            key="bulk_email_input"
        )
        
        # Process bulk validation
        if st.button("Validate All Emails", type="primary", use_container_width=True):
            if bulk_input:
                # Parse emails
                emails = []
                for line in bulk_input.split('\n'):
                    for part in line.split(','):
                        for email in part.split():
                            if email.strip():
                                emails.append(email.strip())
                
                if emails:
                    # Validate each email
                    results = []
                    for email in emails:
                        validation = validate_email(email)
                        results.append({
                            'Email': email,
                            'Valid': validation['is_valid'],
                            'Category': get_email_category(email),
                            'Local Part': email.split('@')[0] if '@' in email else 'N/A',
                            'Domain': email.split('@')[1] if '@' in email else 'N/A'
                        })
                    
                    # Create DataFrame
                    df = pd.DataFrame(results)
                    
                    # Display statistics
                    st.markdown("---")
                    st.markdown("### Validation Statistics")
                    
                    valid_count = df['Valid'].sum()
                    invalid_count = len(df) - valid_count
                    
                    stat_cols = st.columns(4)
                    
                    with stat_cols[0]:
                        st.metric("Total Emails", len(df))
                    
                    with stat_cols[1]:
                        st.metric("Valid", valid_count)
                    
                    with stat_cols[2]:
                        st.metric("Invalid", invalid_count)
                    
                    with stat_cols[3]:
                        percentage = (valid_count / len(df) * 100) if len(df) > 0 else 0
                        st.metric("Success Rate", f"{percentage:.1f}%")
                    
                    # Visualization
                    fig = go.Figure(data=[
                        go.Pie(
                            labels=['Valid', 'Invalid'],
                            values=[valid_count, invalid_count],
                            hole=.4,
                            marker_colors=['#22C55E', '#EF4444']
                        )
                    ])
                    
                    fig.update_layout(
                        title="Email Validation Distribution",
                        height=300
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Display results table
                    st.markdown("---")
                    st.markdown("### Detailed Results")
                    
                    # Add color coding
                    def color_validity(val):
                        color = 'green' if val else 'red'
                        return f'color: {color}; font-weight: bold'
                    
                    styled_df = df.style.applymap(color_validity, subset=['Valid'])
                    st.dataframe(styled_df, use_container_width=True)
                    
                    # Category distribution
                    st.markdown("---")
                    st.markdown("### Email Categories")
                    
                    if 'Category' in df.columns:
                        category_counts = df['Category'].value_counts()
                        
                        fig2 = px.bar(
                            x=category_counts.index,
                            y=category_counts.values,
                            labels={'x': 'Category', 'y': 'Count'},
                            title="Email Categories Distribution",
                            color=category_counts.index,
                            color_discrete_sequence=px.colors.qualitative.Set3
                        )
                        
                        st.plotly_chart(fig2, use_container_width=True)
                    
                    # Export options
                    st.markdown("---")
                    st.markdown("### Export Results")
                    
                    export_cols = st.columns(3)
                    
                    with export_cols[0]:
                        if st.button("Copy Results", use_container_width=True):
                            st.code(df.to_string())
                            st.success("Results copied to display above!")
                    
                    with export_cols[1]:
                        csv = df.to_csv(index=False)
                        st.download_button(
                            label="Download CSV",
                            data=csv,
                            file_name="email_validation_results.csv",
                            mime="text/csv",
                            use_container_width=True
                        )
                    
                    with export_cols[2]:
                        if st.button("Clear Results", use_container_width=True):
                            st.session_state.bulk_emails = ""
                            st.rerun()
                
                else:
                    st.warning("No valid email addresses found in the input")
            else:
                st.warning("Please enter some email addresses for bulk validation")
        
        st.markdown('</div>', unsafe_allow_html=True)

with tab3:
    # Learning resources
    col1, col2 = st.columns([2, 1], gap="large")
    
    with col1:
        st.subheader("Learning Resources")
        
        with st.container():
            st.markdown('<div class="valid-card">', unsafe_allow_html=True)
            
            # Email anatomy
            st.markdown("### Email Address Anatomy")
            st.markdown("""
            **Format:** `localpart@domain.tld`
            
            **1. Local Part** (before @):
            - Can contain: letters (a-z, A-Z), numbers (0-9), and special characters (. _ % + -)
            - Maximum length: 64 characters
            - Examples: john.doe, jane_doe123, info+news
            
            **2. @ Symbol**:
            - Separates local part from domain
            - Only one @ symbol allowed
            
            **3. Domain Part** (after @):
            - Contains domain name and top-level domain (TLD)
            - Maximum length: 255 characters
            - Must contain at least one dot (.)
            - Examples: gmail.com, university.edu, company.co.uk
            
            **4. Top-Level Domain (TLD)**:
            - Last part after the final dot
            - Minimum length: 2 characters
            - Examples: .com, .org, .edu, .gov, .uk
            """)
            
            st.markdown("---")
            
            # Python code examples
            st.markdown("### Python Implementation")
            
            code_example = '''
import re

def validate_email(email):
    """Validate email address using regex"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    # Basic regex check
    if not re.match(pattern, email):
        return False
    
    # Additional checks
    if ' ' in email:
        return False
    
    if email.count('@') != 1:
        return False
    
    local_part, domain_part = email.split('@')
    
    # Check lengths
    if len(local_part) == 0 or len(local_part) > 64:
        return False
    
    if len(domain_part) == 0 or len(domain_part) > 255:
        return False
    
    # Check for at least one dot in domain
    if '.' not in domain_part:
        return False
    
    # Check TLD length
    tld = domain_part.split('.')[-1]
    if len(tld) < 2:
        return False
    
    return True

# Usage examples
emails = ["test@example.com", "invalid@email", "user@domain..com"]
for email in emails:
    result = validate_email(email)
    print(f"{email}: {'Valid' if result else 'Invalid'}")
            '''
            
            st.code(code_example, language='python')
            
            st.markdown("---")
            
            # Real-world applications
            st.markdown("### Real-World Applications")
            st.markdown("""
            1. **User Registration Forms** - Validate email during signup
            2. **Contact Forms** - Ensure valid contact information
            3. **Email Marketing** - Clean email lists before campaigns
            4. **Data Processing** - Validate emails in databases
            5. **Security** - Prevent injection attacks through email fields
            6. **Compliance** - Meet data validation requirements
            """)
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.subheader("Validation History")
        
        if st.session_state.validation_history:
            with st.container():
                st.markdown('<div class="task-card">', unsafe_allow_html=True)
                
                # Show recent validations
                st.markdown("### Recent Validations")
                
                for i, entry in enumerate(st.session_state.validation_history[:10]):
                    status = "✅" if entry['valid'] else "❌"
                    st.markdown(f"**{status} {entry['email']}**")
                    st.caption(f"{entry['timestamp']} • {entry['category']}")
                    
                    if i < len(st.session_state.validation_history[:10]) - 1:
                        st.markdown("---")
                
                # Clear history button
                if st.button("Clear History", use_container_width=True):
                    st.session_state.validation_history = []
                    st.rerun()
                
                st.markdown('</div>', unsafe_allow_html=True)
        else:
            with st.container():
                st.markdown('<div class="task-card">', unsafe_allow_html=True)
                st.info("No validation history yet. Start validating emails to see history here.")
                st.markdown('</div>', unsafe_allow_html=True)

# Sidebar with additional information
with st.sidebar:
    # Email icon
    st.markdown("""
    <div style="text-align: center;">
        <img src="https://cdn-icons-png.flaticon.com/512/732/732200.png" width="80" style="margin-bottom: 10px;">
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### Email Validator")
    st.markdown("**Level 1 - Task 3**")
    st.markdown("Python Development Internship")
    
    st.markdown("---")
    
    # Quick stats if available
    if st.session_state.validation_history:
        valid_count = sum(1 for entry in st.session_state.validation_history if entry['valid'])
        invalid_count = len(st.session_state.validation_history) - valid_count
        
        st.metric("Valid Emails", valid_count)
        st.metric("Invalid Emails", invalid_count)
    
    st.markdown("---")
    
    # Email standards
    st.markdown("### Email Standards")
    
    standards_info = {
        "RFC 5321": "SMTP protocol specification",
        "RFC 5322": "Internet Message Format",
        "RFC 3696": "Application Techniques",
        "RFC 6531": "Internationalized Email"
    }
    
    for standard, description in standards_info.items():
        with st.expander(standard):
            st.write(description)
    
    st.markdown("---")
    
    # Common TLDs
    st.markdown("### Common TLDs")
    
    tlds = {
        ".com": "Commercial",
        ".org": "Organizations",
        ".net": "Network",
        ".edu": "Education",
        ".gov": "Government",
        ".io": "Tech/Startups",
        ".co": "Company",
        ".in": "India"
    }
    
    for tld, description in tlds.items():
        st.write(f"**{tld}** - {description}")
    
    st.markdown("---")
    
    # Hashtags for sharing
    st.markdown("### Cognifyz")
    st.code("#cognifyz #cognifyzTech #EmailValidator #Python #Internship")
    
    st.markdown("---")
    
    # Run instructions
    st.markdown("### Run This App")
    st.code("""
pip install streamlit plotly pandas
streamlit run email_validator.py
    """)

# Footer
st.markdown("---")
footer_col1, footer_col2, footer_col3 = st.columns(3)

with footer_col1:
    st.markdown("**Cognifyz Technologies**")
    st.caption("Data Science & AI Solutions")

with footer_col2:
    st.markdown("**Python Development**")
    st.caption("Internship Program - Level 1")

with footer_col3:
    st.markdown("**Task 3 Complete**")
    st.caption("Email Validator")

# Add success animation on first load
if 'email_app_loaded' not in st.session_state:
    st.balloons()
    st.toast("Email Validator Ready!", icon="✅")
    st.session_state.email_app_loaded = True