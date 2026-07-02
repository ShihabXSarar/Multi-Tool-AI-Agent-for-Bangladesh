# 🇧🇩 Multi-Tool AI Agent for Bangladesh

An intelligent AI agent that answers questions about Bangladesh using **three specialized databases** and a **web search tool**. Built with **LangChain**, **LangGraph**, and **Google Gemini**.

---

## 🎯 Overview

This agent can:

- **Query 38,000+ hospitals** — Find hospitals by district, division, type, agency, etc.
- **Query 35,000+ educational institutions** — Search schools, colleges, universities, madrashas across Bangladesh.
- **Query 12,000+ restaurants** — Look up restaurants by location, rating, and name.
- **Search the web** — Answer general knowledge questions about Bangladesh policies, history, culture, etc.

The agent **automatically routes** each question to the correct tool using a ReAct (Reasoning + Acting) architecture.

---

## 🏗️ Architecture

```
User Query
    │
    ▼
┌─────────────────────────────┐
│   LangGraph ReAct Agent     │
│   (Google Gemini LLM)       │
│                             │
│   Routes query to the       │
│   appropriate tool ──────►  │
└──┬──────┬──────┬──────┬─────┘
   │      │      │      │
   ▼      ▼      ▼      ▼
┌──────┐┌──────┐┌──────┐┌──────┐
│ 🏥   ││ 🎓   ││ 🍽️   ││ 🌐   │
│Hospi-││Insti-││Rest- ││ Web  │
│tals  ││tuti- ││auran-││Search│
│ DB   ││ons DB││ts DB ││      │
└──────┘└──────┘└──────┘└──────┘
```

---

## 📁 Project Structure

```
Multi-Tool AI Agent for Bangladesh/
├── Datasets/                        # Raw CSV datasets
│   ├── All Bangladeshi Hospitals.csv
│   ├── Bangladeshi Restaurant Data.csv
│   └── Institutional Information of Bangladesh.csv
├── databases/                       # Generated SQLite databases
│   ├── hospitals.db
│   ├── institutions.db
│   └── restaurants.db
├── tools/                           # LangChain tools
│   ├── __init__.py
│   ├── db_tools.py                  # 3 database query tools
│   └── search_tool.py              # DuckDuckGo web search tool
├── agent.py                         # Agent setup & orchestration
├── main.py                          # CLI entry point
├── csv_to_sqlite.py                 # Dataset → SQLite converter
├── requirements.txt                 # Python dependencies
├── .env.example                     # Environment variable template
├── .gitignore
└── README.md
```

---

## 🛠️ Datasets

| Dataset | Source | Records | Description |
|---------|--------|---------|-------------|
| Hospitals | [HuggingFace](https://huggingface.co/datasets/Mahadih534/all-bangladeshi-hospitals) | 38,886 | All health facilities in Bangladesh |
| Institutions | [HuggingFace](https://huggingface.co/datasets/Mahadih534/Institutional-Information-of-Bangladesh) | 34,901 | Educational institutions (schools, colleges, madrashas) |
| Restaurants | [HuggingFace](https://huggingface.co/datasets/Mahadih534/Bangladeshi-Restaurant-Data) | 12,703 | Restaurant data with ratings & locations |

---

## 🚀 Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Multi-Tool-AI-Agent-for-Bangladesh.git
cd Multi-Tool-AI-Agent-for-Bangladesh
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up API Key

Get a **free** Google Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).

```bash
# Copy the template and add your key
cp .env.example .env
# Edit .env and replace 'your_google_api_key_here' with your actual key
```

### 4. Convert Datasets to SQLite

```bash
python csv_to_sqlite.py
```

This creates three SQLite databases in the `databases/` folder.

### 5. Run the Agent

```bash
python main.py
```

---

## 🔍 Example Queries

| Query | Tool Used | What It Does |
|-------|-----------|--------------|
| "List top 10 hospitals in Dhaka" | 🏥 HospitalsDBTool | Queries hospitals filtered by Dhaka division |
| "How many government institutions are in Rajshahi?" | 🎓 InstitutionsDBTool | Counts govt institutions in Rajshahi |
| "Which universities in Bangladesh offer medical degrees?" | 🎓 InstitutionsDBTool | Searches for medical education institutions |
| "Find top-rated restaurants in Chittagong" | 🍽️ RestaurantsDBTool | Queries restaurants by location and rating |
| "What is the healthcare policy of Bangladesh?" | 🌐 WebSearchTool | Searches the web for policy information |
| "What is the role of DGHS in Bangladesh?" | 🌐 WebSearchTool | Searches web for DGHS information |

---

## 🧰 Tools Description

### 1. `query_hospitals_db` — Hospitals Database Tool
- **Database**: `hospitals.db` (38,886 records)
- **Key Columns**: name, type, division, district, city_corporation, upazila, agency, is_private
- **Use Case**: Hospital counts, listings by location/type, health facility lookups

### 2. `query_institutions_db` — Institutions Database Tool
- **Database**: `institutions.db` (34,901 records)
- **Key Columns**: name, institute_type, division, district, management_type, education_level, student_type
- **Use Case**: School/college/university searches, education statistics, institution counts

### 3. `query_restaurants_db` — Restaurants Database Tool
- **Database**: `restaurants.db` (12,703 records)
- **Key Columns**: name, rating, number_of_reviews, address, latitude, longitude
- **Use Case**: Restaurant lookups, ratings, location-based searches

### 4. `web_search` — Web Search Tool
- **Engine**: DuckDuckGo (free, no API key needed)
- **Use Case**: General knowledge, policies, history, cultural context

---

## ⚙️ Technologies Used

- **LLM**: Google Gemini 2.5 Flash
- **Framework**: LangChain + LangGraph (ReAct Agent)
- **Database**: SQLite3
- **Web Search**: DuckDuckGo Search API
- **Language**: Python 3.10+

---

## 📝 License

This project is for educational purposes.
