import streamlit as st
import pandas as pd
import os

os.makedirs("uploads/resumes", exist_ok=True)
os.makedirs("uploads/photos",exist_ok=True)
os.makedirs("uploads/videos",exist_ok=True)


st.title("10k coders registration_form")

with st.form("registration_form"):
    name = st.text_input("full name")
    email = st.text_input("email")
    age = st.number_input("age",min_value=1, max_value=100)


    password =st.text_input("password",type="password")
    confirm_password = st.text_input("confirm password",type="password")

    resume=st.file_uploader("upload resume (pdf)",type=["pdf"])
    photo =st.file_uploader("upload photo",type=["jpg","png","jpeg"])
    video =st.file_uploader("uploade delf video",type=["mp4","mov","Avi"])
    submit =st.form_submit_button("submit")

if submit:
    if not name or not email or not password or not confirm_password:
        st.error("please fill all required fields")
    elif password != confirm_password:
        st.error("password do not match")
    elif not resume or not photo or not video:
        st.error("please upload all files")
    else:
        resume_path = f"upload/resume/{resume.name}"
        with open(resume_path,"wb") as f:
            f.write(resume.getbuffer())
        photo_path =f"uploads/phtos/{photo,name}"
        with open(photo_path,"wb") as f:
            f.write(photo.getbuffer())
        video_path = f"upload/video/{video.name}"
        with open(video_path,"web")as f:
            f.write(photo.getbuffer())


                    
        

        data = {
            "NAME":name,
            "EMAIL":email,
            "AGE":age,
            "RESUME":resume,
            "PHOTO":photo,
            "video":video_path
        }

        df =pd.dataframe([data])

        if os.path.exists("users.csv"):
            df.to_csv("users.csv", mode='a',header=False,index=False)
        else:
            df.to_csv("user.csv",index=False)



        st.success("registration successful!")


        st.image(photo,caption="uploaded photo")
        st.video(video)