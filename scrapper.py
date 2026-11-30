import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
import pandas as pd
import re
import time
import streamlit as st
import sys
import utils


def parse_roll_number(roll):

    #Normal Students
    roll=roll.upper()
    match1 = re.match(r'^(\d{2}ATA\d{1})(\d{4,})$', roll)
    if match1:
        return match1.group(1), int(match1.group(2))

    #Lateral Entery Students
    match2 = re.match(r'^(\d{2}ATA\d{2}[a-zA-Z])(\d{2,})$', roll)
    if match2:
        return match2.group(1), int(match2.group(2))

    return None, None

def is_normal_roll(roll):
    return bool(re.match(r'^\d{2}ATA\d{1}\d{4,}$', roll.upper()))

def is_lateral_roll(roll):
    return bool(re.match(r'^\d{2}ATA\d{2}[A-Z]\d{2,}$', roll.upper()))


async def scrape_batch(prefix, numbers):
    results = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        link = "link_to_your_page"  # Replace with the actual link if needed
        await page.goto(link, timeout=60000)

        for num in numbers:
            roll = f"{prefix}{num}"

            try:
                await page.fill(
                    "//input[@placeholder='Enter Roll Number (e.g., 21R81A0501)']",
                    roll
                )
                await page.click("//button[normalize-space()='Get Results']")

                await page.wait_for_selector("table", timeout=8000)
                time.sleep(0.5)

                html = await page.content()
                soup = BeautifulSoup(html, "html.parser")

                name = await page.locator(
                    "//span[text()='NAME :']/following-sibling::span"
                ).inner_text()

                sgpa = await page.locator(
                    "//span[text()='SGPA:']/following-sibling::span"
                ).inner_text()

                for row in soup.find_all("tr"):
                    cols = row.find_all("td")
                    if len(cols) >= 7:
                        results.append({
                            "Roll No": roll,
                            "student_name": name,
                            "subject_code": cols[1].text.strip(),
                            "subject_name": cols[2].text.strip(),
                            "credits": cols[3].text.strip(),
                            "grade": cols[4].text.strip(),
                            "grade_points": cols[5].text.strip(),
                            "result": cols[6].text.strip(),
                            "sgpa": sgpa
                        })

            except Exception as e:
                print(f"❌ Failed for {roll}: {e}")
                continue

        await browser.close()

    return results

async def web_scrapper_parallel(start_roll, end_roll):
    
    start_prefix, start_num = parse_roll_number(start_roll.upper())
    end_prefix, end_num = parse_roll_number(end_roll.upper())
        
    numbers = list(range(start_num, end_num + 1))

    # Split into batches
    workers=3
    workers = min(workers, len(numbers))
    batches = [numbers[i::workers] for i in range(workers)]
    batches = [batch for batch in batches if batch]

    all_data = []

    tasks = [
        scrape_batch(start_prefix,batch) for batch in batches
    ]
    results = await asyncio.gather(*tasks)

  
    all_data = [row for batch in results for row in batch]

    df = pd.DataFrame(all_data)

    if df.empty or "Roll No" not in df.columns:
        return pd.DataFrame()
    
    df["roll_num"] = (
    df["Roll No"]
    .astype(str)
    .str.extract(r'(\d+)$')[0]
    .astype(int)
    )

    df = df.sort_values(by="roll_num").drop(columns="roll_num")

    return df



def web_scrapper():

    if sys.platform.startswith("win"): asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

    st.title("🎓 Student Result Web Scraper")

    include_lateral = st.toggle("Include Lateral Students")

    col1, col2 = st.columns(2)

    with col1:
        start_roll = st.text_input("Start Roll Number",key="text_normal_start")

    with col2:
        end_roll = st.text_input("End Roll Number",key="text_normal_end")

    if include_lateral:
        col3, col4 = st.columns(2)

        with col3:
            lateral_start_roll = st.text_input("Start Roll Number",key="text_lateral_start")

        with col4:
            lateral_end_roll = st.text_input("End Roll Number",key="text_lateral_end")


    if "scraped_df" not in st.session_state:
        st.session_state.scraped_df = None


    if st.button("🚀 Start Web Scraping"):

        if not start_roll or not end_roll:
            st.warning("⚠️ Please enter Start and End roll numbers for normal students.")
            return

        if include_lateral and (not lateral_start_roll or not lateral_end_roll):
            st.warning("⚠️ Please enter Start and End roll numbers for lateral students.")
            return

        if not is_normal_roll(start_roll) or not is_normal_roll(end_roll):
            st.error("❌ Please enter valid NORMAL student roll numbers.")
            return
        
        normal_start_prefix, _ = parse_roll_number(start_roll.upper()) 
        normal_end_prefix, _ = parse_roll_number(end_roll.upper())

            
        if normal_start_prefix != normal_end_prefix:
            st.error("❌ Normal student roll number prefixes must be the same.")
            return
        
        

        if include_lateral:

            if not is_lateral_roll(lateral_start_roll) or not is_lateral_roll(lateral_end_roll):
                st.error("❌ Please enter valid LATERAL student roll numbers.")
                return
            
            lateral_start_prefix, _ = parse_roll_number(lateral_start_roll.upper())
            lateral_end_prefix, _ = parse_roll_number(lateral_end_roll.upper())


            if lateral_start_prefix != lateral_end_prefix:
                st.error("❌ Lateral student roll number prefixes must be the same.")
                return

            
        dfs = []

        with st.spinner("Scraping student results..."):

            # 🔹 NORMAL STUDENTS
            df_normal = asyncio.run(
                        web_scrapper_parallel(
                            start_roll,
                            end_roll
                        )
            )
            if not df_normal.empty:
                dfs.append(df_normal)

            # 🔹 LATERAL STUDENTS (ONLY IF TOGGLE ON)
            if include_lateral:
                df_lateral = asyncio.run(
                            web_scrapper_parallel(
                                lateral_start_roll,
                                lateral_end_roll
                            )
                )
                if not df_lateral.empty:
                    dfs.append(df_lateral)

                # 🔹 MERGE INTO SINGLE DATAFRAME
        
        if not dfs:
            st.error("❌ No valid student data scraped.")
            return
        st.session_state.scraped_df = pd.concat(dfs, ignore_index=True)
        st.session_state.uploaded = True
        st.success("✅ Scraping Completed Successfully")


    if st.session_state.scraped_df is not None:

        st.subheader("📊 Scraped Student Data")
        st.session_state.df = utils.pivot_sem_df(st.session_state.scraped_df)
        st.dataframe(st.session_state.df, use_container_width=True)

        utils.download_button()


