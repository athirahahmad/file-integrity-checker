import streamlit as st
import hashlib
import json
from datetime import datetime

st.set_page_config(
    page_title="File Integrity Checker",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 File Integrity Checker")

st.write(
    "Check whether a file has been modified by comparing "
    "its SHA-256 hash with a previously registered hash."
)

st.info(
    "This tool uses SHA-256 hashing to demonstrate "
    "file integrity verification."
)


def calculate_hash(file):
    sha256 = hashlib.sha256()
    sha256.update(file.getvalue())
    return sha256.hexdigest()


# REGISTER FILE
st.header("1. Register File")

uploaded_file = st.file_uploader(
    "Choose a file to register",
    key="register_file"
)

if uploaded_file is not None:
    file_hash = calculate_hash(uploaded_file)

    st.write("File name:", uploaded_file.name)
    st.write("SHA-256 Hash:")
    st.code(file_hash)

    baseline = {
        "file_name": uploaded_file.name,
        "sha256": file_hash,
        "algorithm": "SHA-256",
        "registered_at": datetime.now().isoformat()
    }

    st.download_button(
        "Download Baseline Record",
        data=json.dumps(baseline, indent=4),
        file_name="file_baseline.json",
        mime="application/json"
    )

    st.success("File registered successfully!")


st.divider()


# VERIFY FILE
st.header("2. Verify File Integrity")

baseline_file = st.file_uploader(
    "Upload the original baseline JSON file",
    type=["json"],
    key="baseline_file"
)

file_to_verify = st.file_uploader(
    "Upload the file you want to verify",
    key="verify_file"
)

if st.button("Verify File Integrity"):

    if baseline_file is None or file_to_verify is None:
        st.warning("Please upload both required files.")

    else:
        try:
            baseline = json.load(baseline_file)

            original_hash = baseline["sha256"]
            current_hash = calculate_hash(file_to_verify)

            st.write("Original SHA-256 Hash:")
            st.code(original_hash)

            st.write("Current SHA-256 Hash:")
            st.code(current_hash)

            if original_hash == current_hash:
                st.success(
                    "FILE INTEGRITY VERIFIED! "
                    "The file content has not changed."
                )

            else:
                st.error(
                    "FILE INTEGRITY WARNING! "
                    "The file content has been modified."
                )

        except (json.JSONDecodeError, KeyError, TypeError):
            st.error("Invalid baseline JSON file.")


st.divider()

st.caption(
    "Cybersecurity Project | Python | Streamlit | SHA-256"
)
