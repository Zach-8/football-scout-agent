# Football Scout Agent

> *"I stopped arguing with strangers on the internet and built an AI analyst instead."*

An agentic AI system that answers natural language football questions using real, live data built in Python using tool use architecture. Ask it anything about the Premier League and it decides what data to fetch, goes and gets it, and writes you a proper answer.

---

## Demo

```
⚽  FOOTBALL SCOUT AGENT
==================================================
Ask me anything about the Premier League!

Your question: who is the top scorer ?

Using tool: get_top_scorers

✅ Answer:
The top scorer is Erling Haland with 27 goals.
```

---

## How It Works

This is not a regular chatbot. It's an **agent** — an AI that can take actions.

```
You ask a question
       ↓
Agent decides which tool to use
       ↓
Tool fetches real data (live API or CSV)
       ↓
Agent reads the data and writes your answer
```

The agent has 4 tools it can choose from:

| Tool | Data Source | Updates |
|---|---|---|
| `get_pl_standings` | football-data.org API | Live |
| `get_top_scorers` | football-data.org API | Live |
| `get_recent_matches` | football-data.org API | Live |
| `get_xg_overperformers` | FBref 2025-26 CSV | Season data |

The AI decides which tool fits your question — you never have to specify.

---

## Example Questions

```
"Who is top of the Premier League?"
"What are Arsenal's last 5 results?"
"Who are the top scorers this season?"
"Which players have the most goals and assists?"
"How is Manchester City doing this season?"
```

---

## Tech Stack

| Tool | Purpose |
|---|---|
| **Python** | Core language |
| **Groq API** (llama-3.3-70b) | LLM brain of the agent |
| **football-data.org API** | Live standings, results, scorers |
| **FBref 2025-26 data** | Player performance stats |
| **pandas** | Data processing |
| **python-dotenv** | Secure API key management |

---

## How To Run

**1. Clone the repo**
```bash
git clone https://github.com/Zach-8/football-scout-agent
cd football-scout-agent
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Set up your API keys**

Create a `.env` file in the project folder:
```
GROQ_API_KEY=your_groq_key_here
FOOTBALL_API_KEY=your_football_data_key_here
```

Get your free keys at:
- Groq: console.groq.com
- Football data: football-data.org

**4. Run the agent**
```bash
python agent.py
```

---

## Repository Structure

```
football-scout-agent/
│
├── agent.py                  # Main agent with tool-use architecture
├── scrape_fbref.py           # Data collection script (FBref)
├── fbref_PL_2025-26.csv      # Player stats dataset
├── requirements.txt          # Python dependencies
└── README.md                 # You are here
```

---

## Key Technical Concepts Demonstrated

- **Agentic AI architecture** — AI that decides which tools to use autonomously
- **Tool use / function calling** — connecting LLMs to real data sources
- **API integration** — live football data via REST API
- **Data pipeline** — web scraping → CSV → agent tool
- **Secure credential management** — .env pattern for API keys
- **Prompt engineering** — system prompts that shape agent behaviour

---

## What's Next

- [ ] Add Champions League data tool
- [ ] Add player comparison tool ("compare Haaland vs Messi")
- [ ] Add injury and transfer news tool
- [ ] Build a web interface so anyone can use it
- [ ] Connect to World Cup 2026 data ahead of the tournament

---

## About

I grew up loving stories — then spent years in engineering and networking chasing a living instead. A random seminar on AI and ML reignited everything. Turns out data is just storytelling with better evidence.

I'm Zubair Khan — a football obsessive turned data analyst, using AI and visualisation tools to tell the stories the scoreline doesn't show.

🔗 [linkedin.com/in/zubair-khan-22080753](https://www.linkedin.com/in/zubair-khan-22080753)
📧 [Defensive Mid Newsletter](https://defensivemid-newsletter.beehiiv.com)
📊 [Premier League xG Analysis](https://github.com/Zach-8/premier-league-2425-analysis)
🏆 [UCL Finals Style Analysis](https://github.com/Zach-8/ucl-finals-style-analysis)

---

*Built as part of an ongoing football analytics project ahead of the 2026 FIFA World Cup.*
