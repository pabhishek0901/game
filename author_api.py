
import streamlit as st
import requests
res=requests.get("https://poetrydb.org/author")
res=res.json()
authors=res["authors"]
select=st.selectbox("Select Author",authors)
tit=requests.get(f"https://poetrydb.org/author/{select}/title")
tit=tit.json()
for i,j in enumerate(tit):
    st.write(f"{i+1}. {j["title"]}")