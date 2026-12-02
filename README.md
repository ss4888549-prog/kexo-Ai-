# KEXO AI — free-tier starter

A starter automation for KEXO (shoes + clothing). It creates a daily content plan and competitor-research checklist using Gemini's API, then saves the result as a GitHub Actions artifact.

## Important limits
- This starter does **not** publish Instagram posts yet. Instagram publishing requires a Meta app, an eligible Instagram Business account connected to a Facebook Page, permissions, and access tokens.
- Automatic Reels publishing also needs a publicly reachable video URL. This starter does not generate or host finished video files.
- Competitor research is limited to publicly available information; Instagram does not provide unrestricted competitor analytics through its official API.
- Free tiers have quotas and can change. No service can promise unlimited free AI video generation or sales.

## Set up from iPhone
1. Create a GitHub repository named `kexo-ai`.
2. Upload all files from this ZIP to the repository (keep the `.github/workflows` folder).
3. In GitHub, open **Settings → Secrets and variables → Actions → New repository secret**.
4. Add `GEMINI_API_KEY` (get a key from Google AI Studio; check its current free-tier limits).
5. Open **Actions → KEXO Daily Marketing Agent → Run workflow**.
6. Open the completed run and download the `kexo-daily-plan` artifact.

## What it does
- Generates a daily Instagram content plan for shoes and clothing.
- Creates Hinglish hooks, reel scripts, captions, CTAs and shot lists.
- Suggests competitor research tasks and positioning ideas.
- Keeps a simple editable competitor list in `data/competitors.json`.

## Brand defaults
KEXO is an Indian online + offline shoes and clothing brand. Keep copy natural, affordable-premium, trustworthy and conversational. Never invent product specs, stock, discounts, reviews or delivery promises.

## Next integration stage
After the starter runs successfully, connect Meta's official Instagram Graph API and a video hosting/provider workflow. Do not paste passwords or access tokens into source files; use GitHub Secrets only.
