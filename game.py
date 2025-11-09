import streamlit as st
import requests

res=requests.get("https://www.freetogame.com/api/games?platform=pc")
if res.status_code==200:
    games=res.json()
    col=st.columns([0.5,3,0.5])
    with col[1]:
            st.sidebar.header("Settings")
            st.sidebar.markdown("### 💬 Feedback")
            feedback = st.sidebar.text_area("Share your thoughts:")
            if st.sidebar.button("Submit Feedback"):
                if feedback =="":
                    st.sidebar.error("Not entered feedback")
                else:
                    st.sidebar.success("Thanks for your feedback!")
            st.header("Gaming World🎮")
            serach=st.text_input("Search",placeholder="🔍 Search a game...",label_visibility="collapsed")
            for game in games:
             if serach in game["title"].lower():
              with st.container(border=True):
                col1=st.columns([2,1])
                with col1[0]:
                    st.subheader(game["title"])
                    st.write("Developer: ",game["developer"])
                    st.write(game["short_description"])
                    st.divider()
                    st.link_button("play now",game["game_url"],type="primary")
                with col1[1]:
                 st.image(game["thumbnail"])

