import streamlit as st

def generate_fibonacci(n_terms):
    # Handle edge cases
    if n_terms <= 0:
        return []
    elif n_terms == 1:
        return [0]
    elif n_terms == 2:
        return [0, 1]
    
    # Generate sequence for n_terms > 2
    sequence = [0, 1]
    for i in range(2, n_terms):
        next_term = sequence[i-1] + sequence[i-2]
        sequence.append(next_term)
    
    return sequence

def main():
    st.set_page_config(page_title="Fibonacci Generator", layout="centered")
    
    st.title("Fibonacci Sequence Generator")
    st.markdown("### Level 2 Task 4")
    st.markdown("---")
    
    # User input
    st.subheader("Input")
    n_terms = st.number_input(
        "Enter number of terms:",
        min_value=1,
        max_value=100,
        value=10,
        step=1
    )
    
    # Generate button
    if st.button("Generate Sequence", type="primary"):
        if n_terms:
            # Generate sequence
            fibonacci_seq = generate_fibonacci(n_terms)
            
            # Display results
            st.subheader("Results")
            st.write(f"**Fibonacci sequence ({n_terms} terms):**")
            st.code(f"{', '.join(map(str, fibonacci_seq))}")
            
            # Term-by-term table
            with st.expander("View term details"):
                data = []
                for i, term in enumerate(fibonacci_seq, 1):
                    data.append({"Term #": i, "Value": term})
                st.table(data)
            
            # Statistics
            st.write("**Statistics:**")
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Number of Terms", n_terms)
                st.metric("Last Term", fibonacci_seq[-1])
            with col2:
                if n_terms > 2:
                    ratio = fibonacci_seq[-1] / fibonacci_seq[-2] if fibonacci_seq[-2] != 0 else 0
                    st.metric("Ratio (Last/Previous)", f"{ratio:.4f}")
            
            # Visualization (optional - requires matplotlib)
            try:
                import matplotlib.pyplot as plt
                
                st.subheader("Visualization")
                fig, ax = plt.subplots(figsize=(10, 4))
                
                terms = list(range(1, n_terms + 1))
                ax.plot(terms, fibonacci_seq, marker='o', linewidth=2)
                ax.set_xlabel('Term Number')
                ax.set_ylabel('Fibonacci Value')
                ax.set_title('Fibonacci Sequence Growth')
                ax.grid(True, alpha=0.3)
                
                st.pyplot(fig)
            except ImportError:
                st.info("Install matplotlib for visualization: pip install matplotlib")
    
    # Footer
    st.markdown("---")
    st.caption("Python Development Internship | Level 2 Task 4")

if __name__ == "__main__":
    main()