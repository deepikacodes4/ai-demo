import streamlit as st
import matplotlib.pyplot as plt

st.title("📊 Class 8 Data Literacy: Live Survey")
st.write("Enter any 4 categories and adjust values!")

col1, col2 = st.columns(2)

with col1:
    item1 = st.text_input("Category 1", "Python Coding")
    val1 = st.slider(f"{item1} Count", 0, 20, 5)
    
    item2 = st.text_input("Category 2", "Artificial Intelligence")
    val2 = st.slider(f"{item2} Count", 0, 20, 8)

with col2:
    item3 = st.text_input("Category 3", "Robotics")
    val3 = st.slider(f"{item3} Count", 0, 20, 4)
    
    item4 = st.text_input("Category 4", "Graphic Design")
    val4 = st.slider(f"{item4} Count", 0, 20, 3)

labels = [item1, item2, item3, item4]
sizes = [val1, val2, val3, val4]
colors = ['#ff9999','#66b3ff','#99ff99','#ffcc99']

if sum(sizes) > 0:
    fig, ax = plt.subplots()
    ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
    ax.axis('equal')
    st.pyplot(fig)
else:
    st.warning("Adjust the sliders to generate the chart!")
