import streamlit as st
from PIL import Image
from api_calling import issue_generator

st.title("Code Debugger")
st.text("Upload The Images Of Your Code Here")

with st.sidebar:
    st.subheader("Controls")
    images=st.file_uploader("upload images of your code",type=("jpg","jpeg","png"),accept_multiple_files=True)
    if images:
        if len(images)<=3:
            cols=st.columns(len(images))
            for i,image in enumerate(images):
                with cols[i]:
                    st.image(image)
            
        else:
            st.error("Upload at most 3 photos")
    
    selected_op=st.selectbox("How do you want to solve the problem?",("Hints","Solution With Code"),index=None)
    pressed=st.button("Click to Initiate AI",type="primary")
if pressed:
      
    if not images:
        st.error("upload At Least one image")
    if not selected_op:
        st.error("You must select the answer option")
    if images and selected_op:
        with st.container(border=True):
            st.subheader("The Issue")
            pil_images=list(map(lambda image:Image.open(image),images))
            with st.spinner():
                text=issue_generator(pil_images,selected_op)
            st.markdown(text)
            
        
        
        
    
    