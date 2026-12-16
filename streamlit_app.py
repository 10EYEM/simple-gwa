import streamlit as st
import pandas as pd

st.title("Simple GWA Calculator")

subject_data_frame_template= pd.DataFrame({"Course": ["COURSE"], "Units": [3], "Grade": [3.00]})

subject_data_frame_input = st.data_editor(data=subject_data_frame_template, hide_index=True, placeholder="-", num_rows="dynamic", 
column_config={
    "Course": st.column_config.TextColumn("Course", max_chars=11, required=True, default="COURSE"),
    "Units": st.column_config.NumberColumn("Units", min_value=1, max_value=6, required=True, alignment="left", default=3),
    "Grade": st.column_config.SelectboxColumn("Grade", options=[5.00, 3.00, 2.75, 2.50, 2.25, 2.00, 1.75, 1.50, 1.25, 1.00], 
            default=3.00, required=True, format_func=lambda x: f"{x:.2f}")
    })

calculate = st.button("Calculate", width="stretch")

if calculate:

    weighted_grade = []

    for i in range(len(subject_data_frame_input)):
        current_subject_data_frame = subject_data_frame_input.iloc[i]

        current_course_units = current_subject_data_frame["Units"]
        
        current_course_grade = current_subject_data_frame["Grade"]
        
        weighted_grade.append(current_course_units * current_course_grade)

    total_units = sum(subject_data_frame_input["Units"])
    gwa = sum(weighted_grade) / total_units

    st.write(f"### GWA: {round(gwa, 2)}")
