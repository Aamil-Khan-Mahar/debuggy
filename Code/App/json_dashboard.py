import streamlit as st
import os
import json

class JSONCodeViewer:
    def __init__(self, json_folder, code_folder):
        self.json_folder = json_folder
        self.code_folder = code_folder

    def display(self):
        st.set_page_config(page_title="JSON & Code Viewer", layout="wide")
        st.title("📂 JSON & Code Viewer")
        st.markdown("View a JSON file and its corresponding Python code side by side.")

        # --- JSON folder ---
        if self.json_folder and os.path.exists(self.json_folder):
            json_files = [f for f in os.listdir(self.json_folder) if f.endswith('.json')]
            if json_files:
                # Choose the JSON file
                selected_json = st.selectbox("Select JSON File", json_files)

                json_path = os.path.join(self.json_folder, selected_json)
                code_file_name = os.path.splitext(selected_json)[0] + ".py"
                code_file_path = os.path.join(self.code_folder, code_file_name)

                col1, col2 = st.columns(2)

                # --- Left column: JSON ---
                with col1:
                    st.subheader(f"JSON: {selected_json}")
                    try:
                        with open(json_path, 'r') as f:
                            data = json.load(f)
                        st.code(json.dumps(data, indent=4), language='json')
                    except Exception as e:
                        st.error(f"Error reading JSON: {e}")

                # --- Right column: Code ---
                with col2:
                    st.subheader(f"Code: {code_file_name}")
                    if os.path.exists(code_file_path):
                        with open(code_file_path, 'r') as cf:
                            code_content = cf.read()
                        st.code(code_content, language='python')
                    else:
                        st.warning(f"Code file not found: {code_file_name}")
            else:
                st.warning("No JSON files found in the folder.")
        else:
            st.error("JSON folder path does not exist.")

# --- Usage ---
json_folder = r"C:\\Users\\Aamil\\Desktop\\Personal Projects\\DeBuggy-Startup\\Code\\Data\\Mappings"
code_folder = r"C:\\Users\\Aamil\\Desktop\\Personal Projects\\DeBuggy-Startup\\Code\\Data\\Codebase"

viewer = JSONCodeViewer(json_folder, code_folder)
viewer.display()
