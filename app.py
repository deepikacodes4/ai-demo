import streamlit as st
import matplotlib.pyplot as plt

st.title("📊 Class 8 Data Literacy: Live Survey")
st.write("Let's see our class's favorite tech skill!")

coding = st.slider("Python Coding", 0, 10, 4)
ai = st.slider("Artificial Intelligence", 0, 10, 5)
robotics = st.slider("Robotics", 0, 10, 3)
design = st.slider("Graphic Design", 0, 10, 2)

labels = ['Coding', 'AI', 'Robotics', 'Design']
sizes = [coding, ai, robotics, design]
colors = ['#ff9999','#66b3ff','#99ff99','#ffcc99']

if sum(sizes) > 0:
    fig, ax = plt.subplots()
    ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
    ax.axis('equal')
    st.pyplot(fig)
else:
    st.warning("Move the sliders above to see the chart!")
