# WhatsApp Chat Analyzer

A Python-based data analysis and visualization web application built to extract insights from exported WhatsApp chat histories.

## 📋 Overview

This project processes raw WhatsApp chat export files (`.txt`) and provides statistical metrics, activity timelines, word clouds, and emoji usage breakdowns for both individual participants and overall group conversations.

## 📂 Repository Structure

* **`app.py`** – The main entry point for the application (likely built with Streamlit) handling the user interface, file uploads, and chart rendering.
* **`preprocesssor.py`** – Handles regex parsing, timestamp extraction, user separation, and data cleaning to convert raw text exports into a structured Pandas DataFrame.
* **`helper.py`** – Contains analytical functions for computing top statistics, monthly/daily timelines, busiest users, word frequencies, and emoji analysis.
* **`stop_hinglish.txt`** – A custom stop-words list used to filter out common English and Hindi/Hinglish filler words during text and word cloud generation.

## ✨ Key Features

* **Top-Level Statistics:** Total messages, total words, media shared, and links shared.
* **Activity Timelines:** Monthly and daily message frequency trends.
* **Activity Maps:** Most active days of the week, busiest months, and an hourly activity heatmap.
* **User Engagement:** Breakdown of the most active participants in group chats.
* **Text & Emoji Analysis:** Word clouds, most frequently used words (filtered via `stop_hinglish.txt`), and top emoji distributions.

## 🛠️ Tech Stack

* **Language:** Python 100%
* **Common Libraries:** `pandas`, `streamlit`, `matplotlib`, `seaborn`, `wordcloud`, `emoji`, `urlextract`
