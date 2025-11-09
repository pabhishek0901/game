import streamlit as st
if "plane" not in st.session_state:
    st.session_state.plane = {
        "101": {"location": "Delhi - Hyderabad", "seats": 2, "price": 4500},
        "102": {"location": "Mumbai - Chennai", "seats": 5, "price": 5000},
        "103": {"location": "Hyderabad - Goa", "seats": 5, "price": 3500},
    }

# Initialize booking data
if "book" not in st.session_state:
    st.session_state.book = {}

def booking(flight):
    plane = st.session_state.plane
    book = st.session_state.book
def booking(flight):
    sea=plane.get(flight)
    if not sea:
        st.toast("Invalid flight number")
        return
    
    if sea['seats']>0:
        sea["seats"]=sea["seats"]-1
        book[flight]={"location":sea["location"],"seat":1}
        st.toast(f"Booking is completed for {flight}")

    else:
        st.toast("no flight")


st.title("Aeroplane bookings")
tab=st.tabs(["show bookings","book flight","view booking"])

with tab[0]:
        for i, current in st.session_state.plane.items():
         with st.container(border=True):
            msg=f"{i} - {current["location"]} - ({current["seats"]}) - Rs.{current["price"]}/-"
            st.header(msg)
with tab[1]:
    flight_no=st.text_input("flight")
    button=st.button("click me",type="primary")
    if button:
        booking(flight_no)
    for i in plane:
        with st.container(border=True):
            current=plane[i]
            msg=f"{i} - {current["location"]} - ({current["seats"]}) - Rs.{current["price"]}/-"
            st.header(msg)
with tab[2]:
    st.write(book)