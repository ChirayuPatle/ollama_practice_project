import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="TMKOC Fan Page",
    layout="wide",
    page_icon="🎭"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
    <style>
    .main {
        background-color: #fff8e1;
    }
    h1 {
        color: #ff6f00;
        text-align: center;
    }
    .center-text {
        text-align: center;
        font-size: 18px;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", 
                        ["Home", "Gallery", "Watch Episode", "Contact"])

# ---------------- HOME PAGE ----------------
if page == "Home":
    st.title("Taarak Mehta Ka Ooltah Chashmah 🎭")
    st.markdown(
        "<p class='center-text'>India’s Most Loved Comedy Show</p>",
        unsafe_allow_html=True
    )

    st.write("""
    Taarak Mehta Ka Ooltah Chashmah is one of India's longest-running
    sitcoms. It revolves around the residents of Gokuldham Society and
    promotes unity, comedy, and social awareness.
    """)

    st.image(
        "https://upload.wikimedia.org/wikipedia/en/5/5c/Taarak_Mehta_Ka_Ooltah_Chashmah.jpg",
        use_column_width=True
    )

# ---------------- GALLERY PAGE ----------------
elif page == "Gallery":
    st.title("Gallery 📸")

    images = [
        {
            "url": "https://in.pinterest.com/pin/739364463864910213/",
            "caption": "Jethalal bhaiya"
        },
        {
            "url": "https://in.pinterest.com/pin/901775525356734119/",
            "caption": "Hamari Didiji"
        },
        {
            "url": "https://in.pinterest.com/pin/904238431408248831/",
            "caption": "Mota Bhai"
        }
    ]

    # Slider to choose image
    image_index = st.slider(
        "Slide to view images ➡️",
        0,
        len(images) - 1,
        0
    )

    # Display selected image
    st.image(
        images[image_index]["url"],
        caption=images[image_index]["caption"],
        use_column_width=True
    )

# ---------------- VIDEO PAGE ----------------
elif page == "Watch Episode":
    st.title("Watch TMKOC Episode 🎬")

    st.video("https://in.pinterest.com/pin/985655068467271292/")
    st.video("https://in.pinterest.com/pin/1094867359405042173/")
    st.video("https://in.pinterest.com/pin/1121748219679240873/")
    st.video("https://in.pinterest.com/pin/982629212439170811/")
   
    st.video("https://www.youtube.com/watch?v=Rl0vNophXOg")
    st.video("https://www.youtube.com/watch?v=HyIgjd1aaCo")

# ---------------- CONTACT PAGE ----------------
elif page == "Contact":
    st.title("Contact Us 📩")

    st.write("Have feedback or love TMKOC? Send us a message!")

    with st.form("contact_form"):
        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        message = st.text_area("Your Message")

        submit_button = st.form_submit_button("Send Message")

        if submit_button:
            if name and email and message:
                st.success("✅ Thank you! Your message has been received.")
            else:
                st.error("⚠️ Please fill all fields.")

    st.markdown("---")

    st.subheader("Follow TMKOC 🎭")

    st.markdown("""
    📺 YouTube: https://www.youtube.com/@sonysab  
    📸 Instagram: https://www.instagram.com/sonysab  
    📘 Facebook: https://www.facebook.com/SonySAB  
    """)

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown(
    "<center>© 2026 TMKOC Fan Website | Made with ❤️ using Streamlit</center>",
    unsafe_allow_html=True
)
