# temperature_converter_app.py
# Level 1 - Task 2: Temperature Conversion
# Python Development Internship - Cognifyz Technologies

import streamlit as st
import random
import plotly.graph_objects as go
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Temperature Converter",
    page_icon="🌡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS styling
st.markdown("""
<style>
    .main-title {
        font-size: 2.5rem;
        font-weight: bold;
        color: #DC2626;
        text-align: center;
        margin-bottom: 0.5rem;
        background: linear-gradient(90deg, #DC2626, #EA580C);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .sub-title {
        color: #4B5563;
        text-align: center;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .temp-card {
        background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%);
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #FBBF24;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .result-card {
        background: linear-gradient(135deg, #DBEAFE 0%, #BFDBFE 100%);
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #3B82F6;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .unit-btn {
        width: 100%;
        margin-bottom: 5px;
    }
    .temp-display {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        padding: 10px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .cold-temp {
        background-color: #E0F2FE;
        color: #0369A1;
        border: 3px solid #0EA5E9;
    }
    .normal-temp {
        background-color: #F0FDF4;
        color: #166534;
        border: 3px solid #22C55E;
    }
    .hot-temp {
        background-color: #FEF2F2;
        color: #991B1B;
        border: 3px solid #EF4444;
    }
    .stButton > button {
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'temperature' not in st.session_state:
    st.session_state.temperature = 25.0
if 'from_unit' not in st.session_state:
    st.session_state.from_unit = "Celsius (°C)"
if 'to_units' not in st.session_state:
    st.session_state.to_units = ["Fahrenheit (°F)"]
if 'results' not in st.session_state:
    st.session_state.results = {}
if 'conversion_history' not in st.session_state:
    st.session_state.conversion_history = []
if 'use_random_temp' not in st.session_state:
    st.session_state.use_random_temp = False

# Conversion formulas
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

def celsius_to_kelvin(celsius):
    """Convert Celsius to Kelvin"""
    return celsius + 273.15

def kelvin_to_celsius(kelvin):
    """Convert Kelvin to Celsius"""
    return kelvin - 273.15

def fahrenheit_to_kelvin(fahrenheit):
    """Convert Fahrenheit to Kelvin"""
    return celsius_to_kelvin(fahrenheit_to_celsius(fahrenheit))

def kelvin_to_fahrenheit(kelvin):
    """Convert Kelvin to Fahrenheit"""
    return celsius_to_fahrenheit(kelvin_to_celsius(kelvin))

def rankine_to_celsius(rankine):
    """Convert Rankine to Celsius"""
    return (rankine - 491.67) * 5/9

def celsius_to_rankine(celsius):
    """Convert Celsius to Rankine"""
    return (celsius * 9/5) + 491.67

# Complete conversion function
def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between any two units"""
    # First convert to Celsius (common base)
    if "Celsius" in from_unit:
        celsius_val = value
    elif "Fahrenheit" in from_unit:
        celsius_val = fahrenheit_to_celsius(value)
    elif "Kelvin" in from_unit:
        celsius_val = kelvin_to_celsius(value)
    elif "Rankine" in from_unit:
        celsius_val = rankine_to_celsius(value)
    else:
        celsius_val = value
    
    # Convert from Celsius to target unit
    if "Celsius" in to_unit:
        return celsius_val
    elif "Fahrenheit" in to_unit:
        return celsius_to_fahrenheit(celsius_val)
    elif "Kelvin" in to_unit:
        return celsius_to_kelvin(celsius_val)
    elif "Rankine" in to_unit:
        return celsius_to_rankine(celsius_val)
    else:
        return celsius_val

# Get temperature description
def get_temperature_description(celsius_value):
    """Get human-readable description of temperature"""
    if celsius_value < -40:
        return "Extreme Arctic Cold", "dangerously cold"
    elif celsius_value < -10:
        return "Freezing Cold", "freezing"
    elif celsius_value < 0:
        return "Very Cold", "very cold"
    elif celsius_value < 10:
        return "Chilly", "chilly"
    elif celsius_value < 20:
        return "Cool", "cool and pleasant"
    elif celsius_value < 25:
        return "Comfortable", "comfortable"
    elif celsius_value < 30:
        return "Warm", "warm"
    elif celsius_value < 35:
        return "Hot", "hot"
    elif celsius_value < 40:
        return "Very Hot", "very hot"
    else:
        return "Extreme Heat", "dangerously hot"

# Generate random temperature
def generate_random_temperature():
    """Generate a random temperature with common ranges"""
    ranges = [
        (-40, -20, "Arctic Cold"),
        (-20, 0, "Winter Cold"),
        (0, 10, "Cold"),
        (10, 20, "Cool"),
        (20, 30, "Room Temperature"),
        (30, 40, "Hot"),
        (40, 50, "Desert Hot"),
        (100, 500, "Industrial"),
        (1000, 5000, "Extreme")
    ]
    
    temp_range = random.choice(ranges)
    return round(random.uniform(temp_range[0], temp_range[1]), 2), temp_range[2]

# Header section
st.markdown('<div class="main-title">Temperature Converter</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Level 1 - Task 2: Python Development Internship</div>', unsafe_allow_html=True)

# Main content columns
input_col, result_col = st.columns([1, 1], gap="large")

with input_col:
    # Input section
    st.subheader("Input Temperature")
    
    # Generate random temperature if requested
    if st.session_state.use_random_temp:
        random_temp, temp_label = generate_random_temperature()
        st.session_state.temperature = random_temp
        st.session_state.use_random_temp = False
        st.success(f"Generated {temp_label} temperature: {random_temp}°C")
    
    # Temperature input
    temperature_value = st.number_input(
        "Enter temperature value:",
        min_value=-273.15,
        max_value=10000.0,
        value=float(st.session_state.temperature),
        step=0.1,
        format="%.2f",
        key="temp_input",
        help="Enter any temperature value (-273.15°C to 10000°C)"
    )
    
    # Source unit selection
    st.markdown("**Select source temperature unit:**")
    from_unit_options = ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)", "Rankine (°R)"]
    from_unit = st.radio(
        "From unit:",
        from_unit_options,
        index=from_unit_options.index(st.session_state.from_unit),
        horizontal=True,
        key="from_unit_radio",
        label_visibility="collapsed"
    )
    
    # Target units selection
    st.markdown("**Select target unit(s) to convert to:**")
    to_units = st.multiselect(
        "Convert to:",
        ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)", "Rankine (°R)"],
        default=st.session_state.to_units,
        key="to_units_select",
        label_visibility="collapsed"
    )
    
    # Action buttons
    st.write("")  # Spacer
    
    btn_col1, btn_col2, btn_col3 = st.columns(3)
    
    with btn_col1:
        convert_clicked = st.button(
            "Convert Temperature", 
            type="primary", 
            use_container_width=True,
            help="Convert temperature to selected units"
        )
    
    with btn_col2:
        if st.button("Random Temp", use_container_width=True, help="Generate random temperature"):
            st.session_state.use_random_temp = True
            st.rerun()
    
    with btn_col3:
        if st.button("Clear All", use_container_width=True, help="Reset all inputs"):
            st.session_state.temperature = 25.0
            st.session_state.from_unit = "Celsius (°C)"
            st.session_state.to_units = ["Fahrenheit (°F)"]
            st.session_state.results = {}
            st.rerun()
    
    # Quick conversion buttons
    st.markdown("### Quick Conversions")
    quick_cols = st.columns(4)
    
    quick_conversions = [
        ("0°C → °F", 0, "Celsius (°C)", ["Fahrenheit (°F)"]),
        ("100°C → °F", 100, "Celsius (°C)", ["Fahrenheit (°F)"]),
        ("32°F → °C", 32, "Fahrenheit (°F)", ["Celsius (°C)"]),
        ("212°F → °C", 212, "Fahrenheit (°F)", ["Celsius (°C)"])
    ]
    
    for idx, (label, temp, unit, targets) in enumerate(quick_conversions):
        with quick_cols[idx]:
            if st.button(label, key=f"quick_{idx}", use_container_width=True):
                st.session_state.temperature = temp
                st.session_state.from_unit = unit
                st.session_state.to_units = targets
                st.rerun()
    
    # Common temperature references
    with st.expander("Common Temperature References", expanded=True):
        ref_cols = st.columns(2)
        
        with ref_cols[0]:
            st.markdown("**Human Comfort**")
            st.write("- Absolute Zero: -273.15°C")
            st.write("- Freezing Point: 0°C / 32°F")
            st.write("- Room Temp: 20-25°C / 68-77°F")
            st.write("- Body Temp: 37°C / 98.6°F")
        
        with ref_cols[1]:
            st.markdown("**Extreme Temperatures**")
            st.write("- Boiling Point: 100°C / 212°F")
            st.write("- Oven Baking: 180°C / 356°F")
            st.write("- Sun Surface: 5500°C / 9932°F")
            st.write("- Lightning: 30000°C / 54032°F")

with result_col:
    # Process conversion if button clicked
    if convert_clicked and to_units:
        st.session_state.temperature = temperature_value
        st.session_state.from_unit = from_unit
        st.session_state.to_units = to_units
        
        results = {}
        celsius_base = convert_temperature(temperature_value, from_unit, "Celsius (°C)")
        
        for target_unit in to_units:
            if target_unit != from_unit:
                converted_value = convert_temperature(temperature_value, from_unit, target_unit)
                results[target_unit] = round(converted_value, 2)
        
        st.session_state.results = results
        
        # Add to history
        history_entry = {
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "value": temperature_value,
            "from": from_unit,
            "to": ", ".join(to_units),
            "results": results.copy()
        }
        st.session_state.conversion_history.insert(0, history_entry)
        
        # Keep only last 20 entries
        if len(st.session_state.conversion_history) > 20:
            st.session_state.conversion_history = st.session_state.conversion_history[:20]
    
    # Display results if available
    if st.session_state.results:
        st.subheader("Conversion Results")
        
        with st.container():
            st.markdown('<div class="result-card">', unsafe_allow_html=True)
            
            # Display original temperature
            st.markdown(f"**Original:** {st.session_state.temperature} {st.session_state.from_unit}")
            
            # Get temperature description
            celsius_value = convert_temperature(st.session_state.temperature, st.session_state.from_unit, "Celsius (°C)")
            description, condition = get_temperature_description(celsius_value)
            
            # Style based on temperature
            if celsius_value < 10:
                temp_class = "cold-temp"
            elif celsius_value < 30:
                temp_class = "normal-temp"
            else:
                temp_class = "hot-temp"
            
            # Display converted temperatures
            st.markdown("### Converted Values")
            
            for target_unit, value in st.session_state.results.items():
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.metric(target_unit, f"{value}")
                with col2:
                    # Add unit symbols
                    unit_symbol = "°C" if "Celsius" in target_unit else \
                                "°F" if "Fahrenheit" in target_unit else \
                                "K" if "Kelvin" in target_unit else "°R"
                    st.write(f"= {value}{unit_symbol}")
            
            # Temperature description
            st.markdown("---")
            st.markdown(f"**Temperature Feel:** {description}")
            st.write(f"This temperature is **{condition}** ({celsius_value:.1f}°C)")
            
            # Temperature visualization
            with st.expander("Temperature Scale Visualization", expanded=True):
                # Create a temperature scale
                fig = go.Figure()
                
                # Add markers for different temperatures
                temps = [celsius_value]
                labels = [f"{celsius_value:.1f}°C"]
                
                # Add reference points
                ref_temps = [-273.15, -40, 0, 20, 37, 100, 1000]
                ref_labels = ["Absolute Zero", "-40°C", "Freezing", "Room Temp", "Body Temp", "Boiling", "Extreme"]
                
                # Add trace for current temperature
                fig.add_trace(go.Scatter(
                    x=[celsius_value],
                    y=[0],
                    mode='markers+text',
                    marker=dict(size=20, color='red'),
                    text=[f"Your Temp: {celsius_value:.1f}°C"],
                    textposition="top center",
                    name="Current Temperature"
                ))
                
                # Add reference points
                fig.add_trace(go.Scatter(
                    x=ref_temps,
                    y=[0]*len(ref_temps),
                    mode='markers+text',
                    marker=dict(size=10, color='blue'),
                    text=ref_labels,
                    textposition="bottom center",
                    name="Reference Points"
                ))
                
                fig.update_layout(
                    title="Temperature Scale Comparison",
                    xaxis_title="Temperature (°C)",
                    yaxis=dict(showticklabels=False),
                    height=300,
                    showlegend=True
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            # Conversion formulas
            with st.expander("Conversion Formulas", expanded=False):
                st.markdown("""
                **Celsius to Fahrenheit:**  
                `°F = (°C × 9/5) + 32`
                
                **Fahrenheit to Celsius:**  
                `°C = (°F - 32) × 5/9`
                
                **Celsius to Kelvin:**  
                `K = °C + 273.15`
                
                **Kelvin to Celsius:**  
                `°C = K - 273.15`
                
                **Fahrenheit to Kelvin:**  
                `K = (°F - 32) × 5/9 + 273.15`
                
                **Kelvin to Fahrenheit:**  
                `°F = (K - 273.15) × 9/5 + 32`
                """)
            
            # Copy results
            st.markdown("---")
            if st.button("Copy All Results", use_container_width=True):
                result_text = f"Temperature Conversion Results:\n"
                result_text += f"Original: {st.session_state.temperature} {st.session_state.from_unit}\n"
                for unit, value in st.session_state.results.items():
                    result_text += f"{unit}: {value}\n"
                st.code(result_text)
                st.success("Results copied to display above!")
            
            st.markdown('</div>', unsafe_allow_html=True)

# History section
if st.session_state.conversion_history:
    st.markdown("---")
    st.subheader("Conversion History")
    
    history_cols = st.columns(5)
    headers = ["Time", "Value", "From", "To", "Results"]
    
    for idx, header in enumerate(headers):
        with history_cols[idx]:
            st.markdown(f"**{header}**")
    
    for entry in st.session_state.conversion_history[:5]:  # Show last 5
        cols = st.columns(5)
        with cols[0]:
            st.write(entry["timestamp"])
        with cols[1]:
            st.write(f"{entry['value']}")
        with cols[2]:
            st.write(entry["from"].split(" ")[0])
        with cols[3]:
            st.write(entry["to"])
        with cols[4]:
            results_str = ", ".join([f"{v}" for v in entry["results"].values()])
            st.write(results_str[:30] + "..." if len(results_str) > 30 else results_str)

# Sidebar with additional information
with st.sidebar:
    st.markdown("### Temperature Converter")
    st.markdown("**Level 1 - Task 2**")
    st.markdown("Python Development Internship")
    
    st.markdown("---")
    
    # Unit information
    st.markdown("### Temperature Scales")
    
    scale_info = {
        "Celsius (°C)": {
            "description": "Metric system standard",
            "freezing": "0°C",
            "boiling": "100°C",
            "common_use": "Worldwide (except USA)"
        },
        "Fahrenheit (°F)": {
            "description": "Imperial system",
            "freezing": "32°F",
            "boiling": "212°F",
            "common_use": "USA, Bahamas, Cayman Islands"
        },
        "Kelvin (K)": {
            "description": "Absolute temperature scale",
            "freezing": "273.15K",
            "boiling": "373.15K",
            "common_use": "Scientific research"
        },
        "Rankine (°R)": {
            "description": "Fahrenheit-based absolute scale",
            "freezing": "491.67°R",
            "boiling": "671.67°R",
            "common_use": "Engineering (US)"
        }
    }
    
    for scale, info in scale_info.items():
        with st.expander(f"{scale}"):
            st.write(f"**Description:** {info['description']}")
            st.write(f"**Water Freezes:** {info['freezing']}")
            st.write(f"**Water Boils:** {info['boiling']}")
            st.write(f"**Common Use:** {info['common_use']}")
    
    st.markdown("---")
    
    # Fun facts
    st.markdown("### Temperature Fun Facts")
    facts = [
        "Absolute zero is -273.15°C, where molecular motion stops",
        "Human body temperature is about 37°C (98.6°F)",
        "The coldest temperature ever recorded on Earth is -89.2°C",
        "The surface of the Sun is about 5,500°C",
        "Lightning can reach 30,000°C - 5 times hotter than the Sun's surface!"
    ]
    
    for fact in facts:
        st.info(f"{fact}")
    
    st.markdown("---")
    
    # Hashtags for sharing
    st.markdown("### Cognifyz")
    st.code("#cognifyz #cognifyzTech #Python #TemperatureConverter #Internship")
    
    st.markdown("---")
    
    # Run instructions
    st.markdown("### Run This App")
    st.code("""
pip install streamlit plotly
streamlit run main.py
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
    st.markdown("**Task 2 Complete**")
    st.caption("Temperature Converter")

# Add success animation on first load
if 'temp_app_loaded' not in st.session_state:
    st.balloons()
    st.toast("Temperature Converter Ready!", icon="✅")
    st.session_state.temp_app_loaded = True