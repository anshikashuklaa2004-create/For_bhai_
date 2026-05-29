import streamlit as st

# Set up page configurations
st.set_page_config(page_title="Verification", page_icon="💖", layout="centered")

# Initialize a tracking variable to remember if they clicked "Yes"
if "access_granted" not in st.session_state:
    st.session_state.access_granted = False

# Screen 1: The Verification Question
if not st.session_state.access_granted:
    st.markdown("<h2 style='text-align: center; color: #333333;'>Are you Anshika's brother?</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Yes", use_container_width=True):
            st.session_state.access_granted = True
            st.rerun()
            
    with col2:
        if st.button("No", use_container_width=True):
            st.error("ERROR 403: Only Anshika's brother can access this message 😤")

# Screen 2: The Beautiful Pink Apology Letter
else:
    # Creating a soft rose-pink card style background layout
    st.markdown(
        """
        <div style="background-color: #ffe4e1; padding: 30px; border-radius: 15px; border: 1px solid #ffb6c1;">
            <h1 style="text-align: center; color: #2c3e50; font-size: 24px;">ACCESS GRANTED 💖</h1>
            <hr style="border-top: 1px solid #ffb6c1;">
            <p style="color: #2c3e50; font-size: 16px; font-style: italic; line-height: 1.6;">
                Dear Favourite Idiot,<br><br>
                I know you're angry right now,<br>
                and honestly... maybe I deserve it 🥲<br><br>
                But our friendship is too important<br>
                to let one fight become permanent.<br><br>
                Thank you for always being there,<br>
                even when you act annoying 24/7.<br><br>
                Thank you bhai for being the best brother.<br>
                I swear bhai maine tujhe hamesha apne sage bhai se badh ke mana hai. 
                Ha thodi si pagal hu main galti bhi krti hu but itna manti bhi to hu na. 
                Ab apni pyari si, cute si, chhoti si behen ko maaf kr de.<br><br>
                Dekh tu ekdam sahi hai main hi galat hu lekin jaisi bhi hu, hu to teri hi behen na 
                ab behen se koi aise thodi naraz hote hai. Behen se to ladai krte hai daat te hai 
                lekin aise naraz nhi hote hai.<br><br>
                <b>So here is my official apology:</b><br><br>
                <code style="color: #c7254e; background-color: #f9f2f4; padding: 2px 4px; border-radius: 4px;">
                if (you == upset):<br>
                &nbsp;&nbsp;&nbsp;&nbsp;me = "really sorry"<br>
                &nbsp;&nbsp;&nbsp;&nbsp;friendship_status = "still priceless"
                </code><br><br>
                Please forgive me 😭<br><br>
                <b>- From your cute little sister</b>
            </p>
        </div>
        """, 
        unsafe_allow_html=True
    )
  
