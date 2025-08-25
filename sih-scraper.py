import streamlit as st
import requests
from bs4 import BeautifulSoup

st.set_page_config(page_title="SIH 2025 Problem Scraper", layout="wide")

st.title("💡 SIH 2025 Problem Statement Scraper")

# Input box for problem numbers
problem_numbers_input = st.text_input(
    "Enter problem numbers (comma separated):",
    value="10, 16, 17, 34, 44, 48, 91, 92"
)

if st.button("Scrape Problems"):
    try:
        # Fetch HTML
        url = "https://sih.gov.in/sih2025PS"
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(response.text, "html.parser")

        # Convert input string -> list of numbers
        selected_problems_numbers = [
            int(x.strip()) for x in problem_numbers_input.split(",") if x.strip().isdigit()
        ]

        results = []
        for i in selected_problems_numbers:
            problem = soup.find('a', {"data-target": f"#ViewProblemStatement250{i}"})
            problem_description = soup.find('div', {"id": f"ViewProblemStatement250{i}"})
            problem_description = problem_description.find('div', class_="modal-body")
            problem_description = problem_description.find_all('div', {"style": "overflow-y: auto; min-height:20px; max-height: 200px; width:100%;"}, class_="style-2")
            problem_description = problem_description[-1].decode_contents()

            results.append((i, problem.text.strip(), problem_description))

        # Display results in Streamlit
        if results:
            for number, title, desc in results:
                with st.expander(f"📌 Problem {number}: {title}"):
                    st.write(desc, unsafe_allow_html=True)
        else:
            st.warning("No matching problems found.")

    except Exception as e:
        st.error(f"Error: {str(e)}")
