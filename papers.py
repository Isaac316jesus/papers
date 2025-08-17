import streamlit as st
from PIL import Image
import requests
from io import BytesIO


st.title("PAST PAPER ACCESS🤯🧠")

st.markdown(
    """
    <style> 
    .stApp {
        background-color: grey;
    }
    </style>

    """, unsafe_allow_html= True
)


web1 = "https://tse4.mm.bing.net/th/id/OIP.-HT8mT91LB_CsdhyVWkIXwHaKw?rs=1&pid=ImgDetMain&o=7&rm=3"
response = requests.get(web1)
img = Image.open(BytesIO(response.content))
st.image(img, caption = "Word of God")

st.header("NOTE: Click desired subject and it will direct you to the past paper resources then you download them!!! 📜📃")

q1 = st.selectbox("Choose one of these options: ", ["Maths lit", "Geography", "History", "LO", "Tourism", "IsiZulu", "Business studies", "English FAL"])

if q1 == "Maths lit":
    url = "https://www.sapapers.co.za/grade-11/mathematics-literacy"
    st.markdown(f'<a href="{url}" target="_blank" style = "color: black" >Click here to visit Math lit past paper access</a>', unsafe_allow_html=True)

elif q1 == "Geography":
    url = "https://www.sapapers.co.za/grade-11-geography"
    st.markdown(f'<a href="{url}" target="_blank" style = "color: black" >Click here to visit Geography past paper access</a>', unsafe_allow_html=True)
elif q1 == "History":
    url = "https://www.sapapers.co.za/grade-11/history"
    st.markdown(f'<a href="{url}" target="_blank" style = "color: black" >Click here to visit History past paper access</a>', unsafe_allow_html=True)

elif q1 == "LO":
    url = "https://www.sapapers.co.za/grade-11/life-orientation"
    st.markdown(f'<a href="{url}" target="_blank" style = "color: black" >Click here to visit LO past paper access</a>', unsafe_allow_html=True)

elif q1 == "Business studies":
    url = "https://www.sapapers.co.za/grade-11-business-studies"
    st.markdown(f'<a href="{url}" target="_blank" style = "color: black" >Click here to visit Business studies past paper access</a>', unsafe_allow_html=True)

elif q1 == "Tourism":
    url = "https://www.sapapers.co.za/grade-11/tourism"
    st.markdown(f'<a href="{url}" target="_blank" style = "color: black" >Click here to visit Tourism past paper access</a>', unsafe_allow_html=True)

elif q1 == "English FAL":
    url = "https://jobjack.org/english-fal-grade-11-past-exam-paper/"
    st.markdown(f'<a href="{url}" target="_blank" style = "color: black" >Click here to visit English FAL past paper access</a>', unsafe_allow_html=True)
    url1 = "https://drive.google.com/file/d/1LYkgbPMy0ZS7d7_s9Y5j4JEJPCWaFS_x/view"
    st.markdown(f'<a href="{url1}" target="_blank" style = "color: black" >Click here to visit English FAL paper 3 memo access</a>', unsafe_allow_html=True)

elif q1 == "IsiZulu":
    st.subheader("NBNB: The isiZulu past paper access is grade 12 work BUT do what you did in class to help improve your understanding")
    url = "https://www.sapapers.co.za/grade-12/zulu-hl"
    st.markdown(f'<a href="{url}" target="_blank" style = "color: black" >Click here to visit grade 12 IsiZulu past paper access</a>', unsafe_allow_html=True)
    url1 = "https://stanmorephysics.com/wp-content/uploads/2021/04/Isizulu-Grade-11-Nov-2020-P3.pdf"
    st.markdown(f'<a href="{url1}" target="_blank" style = "color: black" >Click here to visit grade 11 IsiZulu paper 3 </a>', unsafe_allow_html=True)



