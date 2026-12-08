import streamlit as st
from agent import generate_documentation, create_doc

st.title("ADF Documentation Agent")

json_input = st.text_area(
    "Paste ADF Pipeline JSON"
)

if st.button("Generate Documentation"):

    result = generate_documentation(json_input)

    st.subheader("Generated Documentation")

    st.write(result)

    file_name = create_doc(result)

    with open(file_name, "rb") as file:

        st.download_button(
            label="📥 Download Documentation",
            data=file,
            file_name=file_name,
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )