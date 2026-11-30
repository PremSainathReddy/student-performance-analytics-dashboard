# 🎓 Student Performance Analytics Platform

> Turn raw, scattered college results into clear insights, and download the data and charts for future use.

An end-to-end analytics dashboard built with **Python and Streamlit**. Faculty and management can **scrape results directly from the college results portal** (by roll-number range, including lateral-entry students) or **upload their own CSV**, explore performance through interactive tables and Plotly charts, and **download everything**: the scraped dataset, filtered tables and charts.

![Home Dashboard](screenshots/home.png)

---

## 📌 The Problem

When semester results are released, a college's result portal shows them **one roll number at a time**. A faculty member or HOD who wants simple answers, like *Who are the top 10 students? Which subject did the class struggle with? How many students have backlogs?*, has to open the portal hundreds of times, copy the data into Excel by hand, and clean it before any analysis can even begin.

It is slow and error-prone, and most of the effort goes into **collecting** data rather than **understanding** it.

## 💡 The Solution

This platform does the whole job in a few clicks:

> Enter a roll-number range → results are fetched automatically → data is cleaned and reshaped → insights appear instantly → download the data and charts for future use.

What used to be a manual, hours-long task becomes a one-click process, and the output is ready to present, share and archive.

---

## 🎯 Project Summary

This is a full data pipeline, not just a dashboard. It covers the entire analyst workflow:

1. **Collect:** an async, parallel web scraper (Playwright + BeautifulSoup) pulls results for any roll-number range, including lateral-entry students.
2. **Clean and transform:** Pandas reshapes raw data into one row per student with a column per subject.
3. **Analyse:** KPIs, rankings, SGPA distribution, subject-wise performance and pass/fail breakdowns.
4. **Communicate and export:** interactive Plotly charts and tables, downloadable as **PNG** and **CSV** for reports, meetings and later analysis.

### Why it matters
- Helps faculty **identify toppers** for recognition and **at-risk students** for early support
- Reveals **which subjects pull results down**, so teaching can be improved
- Saves hours of manual copy-paste work after every exam cycle
- Turns raw, messy data into **decisions**, the core of data analytics

### Technical highlights
- Parallel scraping with `asyncio` and multiple headless browser workers
- Input validation for normal and lateral-entry roll-number formats
- Dynamic pivoting that adapts to any number of subjects
- Modular, multi-page Streamlit architecture
- Built-in export of data (CSV) and visuals (PNG) on every analysis page

---

## ✨ Features

| Module | What it does |
|---|---|
| 🌐 **Web Scraper** | Scrapes results for a roll-number range using Playwright + BeautifulSoup. Supports normal and lateral-entry students, with parallel workers for speed |
| 📤 **Data Upload** | Alternatively upload an existing results CSV |
| 🏠 **Home / KPIs** | Total students, pass %, fail %, and max / average / min SGPA at a glance |
| 🏆 **Top Performers** | Top N students (Top 5, Top 10, etc.) ranked by SGPA |
| 📉 **Bottom Performers** | Bottom N students, to identify who needs support |
| 👨‍🎓 **Student Details** | Look up any student by roll number and view subject-wise grades |
| 📊 **SGPA Summary** | Min, max, average and SGPA distribution |
| 🥇 **Top Score by Subject** | Highest scorer in each subject |
| ⚖ **Average Score by Subject** | Class average per subject to spot difficult subjects |
| ✅❌ **Pass–Fail Overview** | Overall pass/fail split and all-clear vs. backlog percentages |

---

## ⬇️ Download and Save for Future Use

Nothing is locked inside the app. You can save your work at every stage:

| What | Format | Where |
|---|---|---|
| **Complete scraped dataset** | CSV | Right after scraping on the **Web Scraper** page (⬇ Download Data), with a custom file name |
| **Filtered or analysed table** | CSV | On every analysis page, for example Top 5/10 performers or a single student's details (⬇ Download Data) |
| **Interactive chart** | PNG image | On every analysis page (Generate PNG to Download) |

**Typical workflow:** scrape a batch once → download the full CSV → later, upload that CSV and run any analysis again without scraping the portal. Charts can go straight into reports, presentations or WhatsApp/email updates.

---

## 📸 Results

> Screenshots use anonymized or dummy data to protect student privacy.

### Web Scraper: Data Upload or Web Scraper
![Web scraper](screenshots/scrapper_page.png)
![Data Upload](screenshots/data_upload.png)

### Home dashboard: KPIs and navigation
Key metrics for the batch (67 students, 92.5% pass, SGPA max 9.0 / avg 7.9 / min 3.0) with one-click access to every analysis page.

![Home](screenshots/home.png)

### Top Performers: interactive Plotly chart
Choose any N and instantly see the top N students ranked by SGPA.

![Top Performers Plot](screenshots/top_performers_plot.png)

### Top Performers: data table with download options
The matching table with subject-wise grades, plus buttons to download the chart as PNG and the data as CSV.

![Top Performers Data](screenshots/top_performers_data.png)

---

## 🛠️ Tech Stack

- **Language:** Python
- **App framework:** Streamlit, streamlit-option-menu
- **Data processing:** Pandas, NumPy
- **Visualisation:** Plotly
- **Web scraping:** Playwright (async), BeautifulSoup
- **Concepts:** ETL pipeline, data cleaning, pivoting, EDA, KPI tracking, data export

---

## 🧱 Project Structure

```
├── app.py                  # Entry point: page config, navigation, routing
├── scrapper.py             # Async parallel web scraper + Streamlit scraper page
├── utils.py                # Data reading, pivoting, clear-status calc, CSV download
├── views/
│   ├── home_page.py
│   ├── data_web_page.py
│   ├── top_performers_page.py
│   ├── bottom_performers_page.py
│   ├── student_details_page.py
│   ├── sgpa_summary_page.py
│   ├── subject_wise_top_page.py
│   ├── subject_wise_average_page.py
│   ├── pass_fail_overview_page.py
│   └── contact_page.py
├── sample_data/
│   └── sample_results.csv  # Dummy data to try the app without scraping
├── screenshots/            # Images used in this README
└── requirements.txt
```

---

## ⚙️ How It Works

1. **Input:** Enter a start and end roll number (optionally a lateral-entry range), or upload a CSV.
2. **Scrape:** The roll-number range is split across 3 parallel Playwright browser workers. Each fetches the name, SGPA and subject-wise grade table for every roll number.
3. **Transform:** Pandas pivots the long data into one row per student with a column per subject, then sorts and cleans it.
4. **Analyse:** Each page computes its own metrics (rankings, averages, pass/fail, distributions).
5. **Visualise and export:** Plotly charts and tables are displayed and can be downloaded as PNG or CSV.

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/PremSainathReddy/student-performance-analytics-dashboard.git
cd student-performance-analytics-dashboard
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
playwright install chromium
```

### 4. Run the app
```bash
streamlit run app.py
```

---

## 📦 requirements.txt

```
streamlit
streamlit-option-menu
pandas
numpy
plotly
kaleido
playwright
beautifulsoup4
```

---

## 📖 Usage

1. Open the **Web Scraper** tab.
2. Enter the start and end roll numbers (for example `23ATA05201` to `23ATA05260`). Toggle **Include Lateral Students** to add a lateral-entry range.
3. Click **🚀 Start Web Scraping** and wait for the data to load. Alternatively, upload a CSV (or try `sample_data/sample_results.csv`).
4. Click **⬇ Download Data**, enter a file name and save the full dataset as CSV for future use.
5. Go to **Home** and use the buttons (or the sidebar) to open any analysis page.
6. On each page, adjust the filter (for example Top 5 or Top 10), then download the table as CSV and the chart as PNG.

---

## 🔒 Data Privacy

Student results are personal academic data. This repository contains **no real student names, roll numbers or marks**. Screenshots and sample data are anonymized. If you use the scraper on real data, keep the exported files private and do not commit them to a public repository.

---

## 🔮 Future Improvements

- Store scraped data in a database (SQLite/MySQL) for historical, semester-over-semester comparison
- Add semester-wise trend and batch-vs-batch comparison
- Export a complete PDF/Excel report with all charts in one click
- Add authentication for faculty-only access
- Deploy on Streamlit Community Cloud

---

## ⚠️ Disclaimer

This project is for educational and academic-analytics purposes. Use the scraper responsibly, respect the results portal's terms of use, and avoid sending excessive requests.

---

## 👤 Author

**Mallavalla Prem Sainath Reddy**
B.Tech CSE, G. Pullaiah College of Engineering and Technology

- GitHub: [@PremSainathReddy](https://github.com/PremSainathReddy)
- LinkedIn: [thisdataguy](https://linkedin.com/in/thisdataguy)

⭐ If you found this project useful, consider giving it a star!
