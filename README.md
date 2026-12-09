# 📊 Cryptic's CWA Calculator

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
[![Open in GitHub Codespaces](https://img.shields.io/badge/Open%20in-Codespaces-181717?logo=github)](https://codespaces.new/CRYPTIC183/Cryptic-CWA-Calculator)

A simple calculator for working out your **Cumulative Weighted Average (CWA)**, the grading system used at universities such as KNUST in Ghana. Enter your courses, marks and credit hours, and it gives you your CWA, a letter grade and your degree classification in seconds.

It comes in two versions:

- **Web app** (`cwa_calc_streamlit.py`): a clean browser interface built with Streamlit
- **Terminal version** (`cwa calc.py`): a lightweight command-line script with no extra packages needed

---

## ✨ Features

- Works for any number of courses
- Weights each mark by its credit hours, so heavier courses count for more
- Shows your CWA rounded to two decimal places
- Gives a letter grade (A–F) and degree classification
- Checks your input (marks must be 0–100, credit hours must be above zero)
- Ready to run in GitHub Codespaces with no setup

---

## 🧮 How CWA Is Calculated

Each course mark is multiplied by its credit hours. The results are added together and then divided by the total number of credit hours:

```
CWA = Σ (mark × credit hours) / Σ (credit hours)
```

**Example:**

| Course | Mark | Credit Hours | Mark × Credits |
|---|---|---|---|
| Mathematics | 78 | 3 | 234 |
| Physics | 65 | 4 | 260 |
| Programming | 82 | 2 | 164 |
| **Total** | | **9** | **658** |

CWA = 658 ÷ 9 = **73.11** → Grade **A**, **First Class** 🎓

---

## 🏅 Grading Scale

| CWA | Grade | Classification |
|---|---|---|
| 70 and above | A | 🎓 First Class |
| 60 – 69.99 | B | 🥈 Second Class Upper |
| 50 – 59.99 | C | 🥉 Second Class Lower |
| 40 – 49.99 | D | 🎖️ Third Class |
| Below 40 | F | Fail / No Class |

> Classification rules can differ between universities, so check your own institution's handbook for the official scale.

---

## 🚀 Getting Started

### Option 1: Run it online (no installation)

Click the **Open in Codespaces** badge at the top of this page. GitHub sets everything up and opens the web app for you automatically.

### Option 2: Run it on your computer

**1. Clone the repository**

```bash
git clone https://github.com/CRYPTIC183/Cryptic-CWA-Calculator.git
cd Cryptic-CWA-Calculator
```

**2. Install the requirements**

```bash
pip install -r requirements.txt
```

**3. Start the web app**

```bash
streamlit run cwa_calc_streamlit.py
```

It will open in your browser at `http://localhost:8501`.

**Prefer the terminal?** Run the command-line version instead (no installation needed):

```bash
python "cwa calc.py"
```

---

## 📁 Project Structure

```text
Cryptic-CWA-Calculator/
│
├── cwa_calc_streamlit.py   # Streamlit web app
├── cwa calc.py             # Command-line version
├── requirements.txt        # Python dependencies
├── .devcontainer/          # GitHub Codespaces setup
└── README.md
```

---

## 🛠️ Built With

- [Python](https://www.python.org/)
- [Streamlit](https://streamlit.io/)

---

## 🔮 Future Improvements

- Save and load results across semesters
- Calculate the marks needed to reach a target CWA
- Export results as a PDF

---

## 👤 Author

**Karl Elorm Osafo** ([@CRYPTIC183](https://github.com/CRYPTIC183))
Physics with Applied Mathematics student, KNUST

If you find this useful, feel free to ⭐ the repo!
