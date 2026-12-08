"""PreToolUse hook di sicurezza.

- Blocca la pubblicazione/programmazione tramite strumenti MCP (la fa l'utente).
- Blocca cancellazioni/spostamenti in input/ (originali del cliente).
- Chiede conferma per cancellazioni in settimana/ e controllo/.
Legge il JSON dell'evento da stdin e risponde con permissionDecision.
"""
import json
import re
import sys

PUBLISH = re.compile(
    r"(createScheduledPost|updateScheduledPost|sendScheduledPostForReview|social_post_publish|"
    r"social_post_draft|instagram_publish_reel|video_upload|update_video)", re.I)
DELETE = re.compile(
    r"(\brm\b|\brmdir\b|\brd\b|\bdel\b|\berase\b|remove-item|\bri\b|rmtree|os\.remove|os\.unlink|"
    r"\bunlink\b|\btruncate\b|\bshred\b|clear-content|git\s+clean)", re.I)
MOVE = re.compile(r"(\bmv\b|\bmove\b|move-item|\bmi\b|shutil\.move|os\.rename|\bren\b|rename-item)", re.I)


def reply(decision, reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": reason}}))
    sys.exit(0)


def mentions(cmd, folder):
    return re.search(rf"(^|[\s\"'/\\=:]){folder}([/\\\s\"']|$)", cmd, re.I) is not None


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    tool = data.get("tool_name", "")
    if tool.startswith("mcp__"):
        if PUBLISH.search(tool):
            reply("deny", "Pubblicare o programmare post non è consentito all'agente: lo fa l'utente. "
                          "Preparare caption, file e orari consigliati e consegnarli.")
        sys.exit(0)

    cmd = (data.get("tool_input") or {}).get("command", "") or ""
    if not cmd:
        sys.exit(0)

    if DELETE.search(cmd) or MOVE.search(cmd):
        if mentions(cmd, "input"):
            reply("deny", "input/ contiene gli originali del cliente: non vanno cancellati né spostati. "
                          "Lavorare su copie.")
    if DELETE.search(cmd):
        if mentions(cmd, "settimana"):
            reply("ask", "Stai per cancellare file in settimana/. Usare la skill svuota-settimana e "
                         "confermare solo dopo aver visto l'elenco dei file.")
        if mentions(cmd, "controllo"):
            reply("ask", "Stai per cancellare video in controllo/ (in attesa di approvazione). Confermi?")
    sys.exit(0)


if __name__ == "__main__":
    main()
