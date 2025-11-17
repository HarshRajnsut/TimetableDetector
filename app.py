import streamlit as st
import pandas as pd

from solver import get_graph_and_classes, greedy_coloring



st.set_page_config(layout="wide")
st.title("👨‍🏫 Timetable Clash Detector using Graph Coloring")
st.write("This tool uses Graph Coloring (Greedy Algorithm) to create a clash-free timetable.")


st.header("1. Input class Data")
st.write("You can edit data in this table or add new rows as needed.")

# default example data
default_data = pd.DataFrame(
    [
        {"Class": "Maths", "Teacher": "Mr. A", "Room": "R1"},
        {"Class": "Physics", "Teacher": "Mr. A", "Room": "R2"},
        {"Class": "History", "Teacher": "Mr. A", "Room": "R1"}, # Clash with Maths
        {"Class": "Chemistry", "Teacher": "Mr. A", "Room": "R3"}, # Clash with Maths
        {"Class": "Biology", "Teacher": "Mr. A", "Room": "R4"}, # Clash with Physics
        {"Class": "Geography", "Teacher": "Mr. D", "Room": "R2"}, # Clash with Physics
    ]
)


data_input = st.data_editor(
    default_data, 
    
    use_container_width=True
)


st.header("2. Results")

if st.button("📅 Generate Timetable"):
    
    
    if len(data_input) == 0 or data_input['Class'].isnull().any() or len(data_input['Class'].unique()) != len(data_input['Class']):
        st.error("Error: Please check karein ki 'Class' column mein data hai aur koi duplicate class names nahi hain.")
    else:
        try:
            
            classes_list, adj_list = get_graph_and_classes(data_input)
            
            
            timetable_result = greedy_coloring(classes_list, adj_list)
            
           
            
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Clash Graph (Adjacency List)")
                st.write("It shows which classes are clashing with each other.")
                st.json(adj_list)
            
            with col2:
                st.subheader("Final Timetable (Clash-Free)")
                st.write("The same 'Time Slot' number means that the classes can be held at the same time.")
                
                
                result_df = pd.DataFrame(
                    list(timetable_result.items()), 
                    columns=['Class', 'Time Slot']
                ).sort_values(by='Time Slot')
                
                st.dataframe(result_df, use_container_width=True)
                
                total_slots = len(result_df['Time Slot'].unique())
                st.success(f"Success! Aapka timetable {total_slots} time slots mein ready hai.")

        except Exception as e:
            st.error(f"Ek error aa gaya: {e}")