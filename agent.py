import os, json, datetime
from pathlib import Path
import requests

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise SystemExit("Missing GEMINI_API_KEY. Add it in GitHub repository Secrets.")

today = datetime.date.today().isoformat()
competitors = json.loads(Path("data/competitors.json").read_text(encoding="utf-8"))

prompt = f'''
You are KEXO's practical Indian social-media marketing assistant.
Brand: KEXO, an online + offline Indian brand selling shoes and clothing.
Tone: natural Hinglish, confident, trustworthy, youthful; never fake or overhyped.
Date: {today}
Competitor watchlist (research prompts only; do not claim you checked live private analytics):
{json.dumps(competitors, ensure_ascii=False)}

Create a useful daily plan in Markdown with:
1. One 15-25 second Reel concept for shoes and one for clothing.
2. For each: opening hook, spoken Hinglish script, shot-by-shot visual plan,
   on-screen text, caption, CTA and 8-12 relevant hashtags.
3. One story idea and one WhatsApp sales message.
4. Three competitor observations to manually verify from their public profiles:
   what to inspect, why it matters, and how KEXO could differentiate.
5. One simple sales experiment that costs ₹0.
Do not invent prices, discounts, product features, customer reviews, stock or delivery promises.
If product-specific details are missing, use placeholders like [PRODUCT NAME] and [PRICE].
Keep the output actionable and avoid generic advice.
'''

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"
response = requests.post(
    url,
    params={"key": API_KEY},
    json={"contents": [{"parts": [{"text": prompt}]}]},
    timeout=60,
)
response.raise_for_status()
data = response.json()
text = data["candidates"][0]["content"]["parts"][0]["text"]

out = Path("output")
out.mkdir(exist_ok=True)
(out / f"kexo-plan-{today}.md").write_text(text, encoding="utf-8")
print("KEXO daily plan generated.")
