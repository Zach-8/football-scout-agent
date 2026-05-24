import os
import json
import requests
import pandas as pd
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
FOOTBALL_API_KEY = os.getenv("FOOTBALL_API_KEY")

# ── TOOL 1 ──────────────────────────────────────────
def get_pl_standings():
    """Fetch live Premier League standings"""
    url = "https://api.football-data.org/v4/competitions/PL/standings"
    headers = {"X-Auth-Token": FOOTBALL_API_KEY}
    response = requests.get(url, headers=headers)
    data = response.json()
    table = data["standings"][0]["table"]
    result = []
    for team in table[:10]:
        result.append({
            "position": team["position"],
            "team": team["team"]["name"],
            "played": team["playedGames"],
            "won": team["won"],
            "points": team["points"],
            "goals_for": team["goalsFor"],
            "goals_against": team["goalsAgainst"]
        })
    return json.dumps(result)

# ── TOOL 2 ──────────────────────────────────────────
def get_xg_overperformers():
    """Find PL players with most goals this season"""
    try:
        df = pd.read_csv("fbref_PL_2025-26.csv")
        df = df[pd.to_numeric(df["Gls"], errors="coerce").notna()]
        df["Gls"] = pd.to_numeric(df["Gls"])
        df = df[df["Gls"] >= 3]
        top = df.nlargest(10, "Gls")[["Player", "Squad", "Gls", "Ast"]]
        return top.to_json(orient="records")
    except Exception as e:
        return json.dumps({"error": str(e)})

# ── TOOL 3 ──────────────────────────────────────────
def get_recent_matches(team_name):
    """Get recent match results for a team"""
    team_ids = {
        "arsenal": 57, "chelsea": 61, "manchester city": 65,
        "manchester united": 66, "liverpool": 64, "tottenham": 73,
        "newcastle": 67, "aston villa": 58
    }
    team_id = team_ids.get(team_name.lower())
    if not team_id:
        return json.dumps({"error": f"Team {team_name} not found. Try: Arsenal, Chelsea, Liverpool etc."})
    url = f"https://api.football-data.org/v4/teams/{team_id}/matches?status=FINISHED&limit=5"
    headers = {"X-Auth-Token": FOOTBALL_API_KEY}
    response = requests.get(url, headers=headers)
    data = response.json()
    results = []
    for match in data.get("matches", [])[-5:]:
        results.append({
            "date": match["utcDate"][:10],
            "home": match["homeTeam"]["name"],
            "away": match["awayTeam"]["name"],
            "score": f"{match['score']['fullTime']['home']} - {match['score']['fullTime']['away']}"
        })
    return json.dumps(results)

# ── TOOL DEFINITIONS FOR THE AI ─────────────────────
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_pl_standings",
            "description": "Get the current Premier League top 10 standings with points, wins and goals",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_xg_overperformers",
            "description": "Find the top scoring Premier League players this season with goals and assists",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_recent_matches",
            "description": "Get the last 5 match results for a Premier League team",
            "parameters": {
                "type": "object",
                "properties": {
                    "team_name": {
                        "type": "string",
                        "description": "The team name e.g. Arsenal, Liverpool, Chelsea"
                    }
                },
                "required": ["team_name"]
            }
        }
    }
]

# ── THE AGENT LOOP ───────────────────────────────────
def run_agent(question):
    print(f"\n🤖 Question: {question}")
    print("─" * 50)

    messages = [
        {
            "role": "system",
            "content": "You are an expert football analyst assistant. Use the tools available to fetch real data and give sharp, insightful analysis. Always cite specific numbers. Keep answers concise and punchy."
        },
        {"role": "user", "content": question}
    ]

    # Agent loop — keeps going until it has an answer
    while True:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )

        message = response.choices[0].message

        # If no tool call — agent has final answer
        if not message.tool_calls:
            print(f"\n✅ Answer:\n{message.content}")
            return message.content

        # Agent decided to use a tool
        tool_call = message.tool_calls[0]
        tool_name = tool_call.function.name
        tool_args = json.loads(tool_call.function.arguments)

        print(f"🔧 Using tool: {tool_name}")

        # Run the right tool
        if tool_name == "get_pl_standings":
            tool_result = get_pl_standings()
        elif tool_name == "get_xg_overperformers":
            tool_result = get_xg_overperformers()
        elif tool_name == "get_recent_matches":
            tool_result = get_recent_matches(tool_args.get("team_name", ""))
        else:
            tool_result = json.dumps({"error": "Unknown tool"})

        # Add tool result back to conversation
        messages.append({"role": "assistant", "tool_calls": message.tool_calls, "content": ""})
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": tool_result
        })

# ── RUN IT ───────────────────────────────────────────
if __name__ == "__main__":
    print("⚽ Football Scout Agent — Ready!")
    print("=" * 50)
if __name__ == "__main__":
    print("=" * 50)
    print("⚽  FOOTBALL SCOUT AGENT")
    print("=" * 50)
    print("Ask me anything about the Premier League!")
    print("Examples:")
    print("  - Who is top of the Premier League?")
    print("  - Which players are outperforming their xG?")
    print("  - What are Arsenal's last 5 results?")
    print("\nType 'quit' to exit")
    print("=" * 50)

    while True:
        question = input("\n🎙️  Your question: ").strip()
        
        if question.lower() in ["quit", "exit", "q"]:
            print("\n⚽ Thanks for using Football Scout Agent!")
            break
            
        if not question:
            print("Please ask a question!")
            continue
            
        run_agent(question)