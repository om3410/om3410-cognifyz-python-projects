import streamlit as st
from collections import Counter
import re

def process_text(text):
    # Clean and count words
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    word_counts = Counter(words)
    sorted_words = sorted(word_counts.items())
    return sorted_words

def main():
    st.set_page_config(page_title="Word Counter", layout="centered")
    
    st.title("Word Frequency Counter")
    st.markdown("### Level 2 Task 5")
    
    # Text input area
    st.subheader("Enter your text")
    user_text = st.text_area("Paste your text here:", height=200)
    
    if st.button("Count Words", type="primary") and user_text:
        # Process text
        word_counts = process_text(user_text)
        
        if word_counts:
            # Calculate statistics
            total_words = sum(count for _, count in word_counts)
            unique_words = len(word_counts)
            
            # Display statistics
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Total Words", total_words)
            with col2:
                st.metric("Unique Words", unique_words)
            
            # Display word frequencies
            st.subheader("Word Frequencies (Alphabetical Order)")
            
            # Create table
            table_data = []
            for word, count in word_counts:
                percentage = (count / total_words) * 100
                table_data.append({
                    "Word": word,
                    "Count": count,
                    "Percentage": f"{percentage:.2f}%"
                })
            
            st.table(table_data)
            
            # Show most common words
            st.subheader("Most Frequent Words")
            most_common = Counter(dict(word_counts)).most_common(5)
            
            for word, count in most_common:
                st.write(f"**{word}**: {count} occurrences")
        else:
            st.warning("No valid words found in the text.")
    
    # Example section
    with st.expander("Example"):
        example_text = "The quick brown fox jumps over the lazy dog. The dog was lazy."
        st.write("Try this example text:")
        st.code(example_text)

if __name__ == "__main__":
    main()