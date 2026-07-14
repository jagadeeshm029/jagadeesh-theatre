import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="Jagadeesh Theatre | Booking", layout="centered")

# 2. Inject Custom Jagadeesh Theatre CSS (With Specific Selectors for Shapes)
st.markdown("""
    <style>
        /* Base page styling */
        .stApp {
            background-color: #090B0F;
            color: #E2E8F0;
        }
        
        /* Glowing projection screen */
        .cinema-screen {
            height: 6px;
            width: 85%;
            margin: 20px auto 10px auto;
            background: linear-gradient(to right, rgba(239, 68, 68, 0), rgba(239, 68, 68, 1) 50%, rgba(239, 68, 68, 0));
            border-radius: 50%;
            box-shadow: 0px 4px 20px rgba(239, 68, 68, 0.8);
        }
        .screen-text {
            text-align: center;
            font-size: 11px;
            letter-spacing: 4px;
            color: #64748B;
            text-transform: uppercase;
            margin-bottom: 40px;
        }
        
        /* --- TARGETED SEAT SHAPES --- */
        
        /* 1. LUXURY RECLINER SHAPE (Rows A, B, C) */
        .recliner-container div[data-testid="stButton"] button {
            background-color: #1E293B !important;
            color: #94A3B8 !important;
            border: 2px solid #334155 !important;
            /* Curved padded top backrest */
            border-radius: 12px 12px 4px 4px !important; 
            padding-top: 14px !important;
            padding-bottom: 14px !important;
            font-weight: bold !important;
            font-size: 13px !important;
            box-shadow: inset 0px 4px 0px #475569, 0px 4px 8px rgba(0,0,0,0.6) !important;
            transition: all 0.2s ease !important;
        }
        
        /* 2. CLASSIC SEAT SHAPE (Rows D, E) */
        .classic-container div[data-testid="stButton"] button {
            background-color: #111827 !important;
            color: #475569 !important;
            border: 1px solid #1F2937 !important;
            /* Compact, square look */
            border-radius: 4px 4px 1px 1px !important;
            padding-top: 6px !important;
            padding-bottom: 6px !important;
            font-size: 11px !important;
            box-shadow: inset 0px 2px 0px #1F2937, 0px 2px 4px rgba(0,0,0,0.4) !important;
            transition: all 0.2s ease !important;
        }
        
        /* --- SEAT STATES (Selected / Hover) --- */
        
        /* Selected State (Turns Glowing Cinema Red!) */
        div[data-testid="stButton"] button[data-testid="baseButton-primary"] {
            background: linear-gradient(135deg, #EF4444, #991B1B) !important;
            color: #FFFFFF !important;
            border: 1px solid #EF4444 !important;
            box-shadow: 0px 0px 14px rgba(239, 68, 68, 0.8) !important;
        }
        
        /* Hover Actions */
        .recliner-container div[data-testid="stButton"] button:hover {
            border-color: #EF4444 !important;
            color: #EF4444 !important;
            transform: translateY(-2px);
        }
        .classic-container div[data-testid="stButton"] button:hover {
            border-color: #F87171 !important;
            color: #F87171 !important;
        }
        
        /* Clean default Streamlit margins & menus */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# 3. Header Branding
st.markdown("<h2 style='text-align: center; font-weight: 900; color: #FFFFFF; margin-top: 20px; letter-spacing: 2px;'>🎬 JAGADEESH THEATRE</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #64748B; font-size: 13px; text-transform: uppercase; letter-spacing: 1px;'>Experience Cinema in Ultimate Luxury</p>", unsafe_allow_html=True)

# 4. Grid Dimensions
ROWS = 5          
SEATS_PER_ROW = 8 
ROW_LETTERS = ["A", "B", "C", "D", "E"]

# 5. Initialize the Theater 2D Array
if "theater_grid" not in st.session_state:
    st.session_state.theater_grid = [[0] * SEATS_PER_ROW for _ in range(ROWS)]

def toggle_seat(r, c):
    st.session_state.theater_grid[r][c] = 1 if st.session_state.theater_grid[r][c] == 0 else 0

# 6. Render Glowing Red Screen
st.markdown("<div class='cinema-screen'></div>", unsafe_allow_html=True)
st.markdown("<p class='screen-text'>SCREEN THIS WAY</p>", unsafe_allow_html=True)

# 7. Render Seating Grid
for r in range(ROWS):
    # Determine the seat type container class based on rows
    is_recliner_row = r < 3  # Rows A, B, C
    row_class = "recliner-container" if is_recliner_row else "classic-container"
    
    cols = st.columns([1] + [1] * SEATS_PER_ROW)
    
    # Display Row Letter
    label_color = "#94A3B8" if is_recliner_row else "#475569"
    cols[0].markdown(f"<p style='text-align: center; line-height: 40px; font-weight: bold; color: {label_color};'>{ROW_LETTERS[r]}</p>", unsafe_allow_html=True)
    
    # Display Row Seats inside their targeted containers
    for c in range(SEATS_PER_ROW):
        is_booked = st.session_state.theater_grid[r][c] == 1
        seat_label = f"{c+1}"
        button_type = "primary" if is_booked else "secondary"
        
        # We wrap each single button directly inside its designated HTML div wrapper
        with cols[c + 1]:
            st.markdown(f'<div class="{row_class}">', unsafe_allow_html=True)
            st.button(
                seat_label, 
                key=f"{r}-{c}", 
                type=button_type, 
                on_click=toggle_seat, 
                args=(r, c)
            )
            st.markdown('</div>', unsafe_allow_html=True)

# 8. Legend & Checkout Setup
st.markdown("<hr style='border-color: #1E293B; margin-top: 40px; margin-bottom: 30px;'>", unsafe_allow_html=True)

# Visual Legend
leg_col1, leg_col2, leg_col3 = st.columns(3)
leg_col1.markdown("<p style='text-align: center; font-size: 13px; color: #64748B;'><span style='display:inline-block; width:12px; height:12px; background-color:#1E293B; border-radius:4px; border:1px solid #334155; margin-right:8px;'></span>Recliner (₹350)</p>", unsafe_allow_html=True)
leg_col2.markdown("<p style='text-align: center; font-size: 13px; color: #64748B;'><span style='display:inline-block; width:12px; height:12px; background-color:#111827; border-radius:2px; border:1px solid #1F2937; margin-right:8px;'></span>Normal Seat (₹200)</p>", unsafe_allow_html=True)
leg_col3.markdown("<p style='text-align: center; font-size: 13px; color: #64748B;'><span style='display:inline-block; width:12px; height:12px; background:linear-gradient(to right, #EF4444, #B91C1C); border-radius:2px; margin-right:8px;'></span>Selected (Red)</p>", unsafe_allow_html=True)

# Dynamic Pricing Calculation (3 rows of recliners @ 350, 2 rows of normal @ 200)
total_price = 0
booked_recliners = 0
booked_classics = 0

for r in range(ROWS):
    for c in range(SEATS_PER_ROW):
        if st.session_state.theater_grid[r][c] == 1:
            if r < 3:  # Rows A, B, C (index 0, 1, 2)
                total_price += 350
                booked_recliners += 1
            else:      # Rows D, E (index 3, 4)
                total_price += 200
                booked_classics += 1

total_booked = booked_recliners + booked_classics

# Safe-rendering checkout summary layout (reformatted to bypass Markdown compiler)
if total_booked > 0:
    summary_html = f"""
<div style="background-color: #0F172A; border: 1px solid #1E293B; padding: 20px; border-radius: 12px; margin-top: 20px; text-align: center;">
<h4 style="color: #FFFFFF; margin: 0 0 5px 0; font-family: sans-serif;">Jagadeesh Theatre Booking Summary</h4>
<p style="color: #94A3B8; font-size: 14px; margin: 0;">
{f"{booked_recliners} x Recliners" if booked_recliners else ""} 
{f" & " if booked_recliners and booked_classics else ""} 
{f"{booked_classics} x Normal Seats" if booked_classics else ""}
</p>
<h3 style="color: #EF4444; margin: 10px 0 0 0; font-weight: 800; font-family: sans-serif;">Total Amount: ₹{total_price}</h3>
</div>
"""
    st.markdown(summary_html, unsafe_allow_html=True)
    st.write("") 
    
    if st.button("Confirm Booking", type="primary", use_container_width=True):
        st.success("🎉 Your seats at Jagadeesh Theatre are locked in! Enjoy your show!")