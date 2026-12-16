import os

ENTRY = """FILL ONCE (60s): [Trigger]=dated change true only for them (hiring 12 reps/new market/launch); [Leak]=its cost; [Proof]=peer+number+time; [Asset]=1-page fix list.
LOCK: subject <=4 words; 1 trigger, 1 number, 1 ask; no link/calendar first; opener fits a rival = rewrite.
SUBJECTS: [Company]'s [Trigger noun] | [Leak] at [Company]? | [Peer] cut [Leak] [x]%
EMAIL: Saw [Trigger] on [date] — [Leak] spikes before [team] reacts. [Peer] cut it [x]% in [days] days by [mechanism]. I mapped the same 3 fixes for [Company] in a 1-page [Asset]. Reply "send" and I'll send it. No call.
FOLLOW-UP (day 3, new datum): [Name], added [new datum] to the [Asset] after [Trigger] — still want it? Reply "send".
BREAKUP (day 7): Close the loop? Reply 1=send, 2=later, 3=no.
EXAMPLE: Saw you opened Austin May 6 — no-show demos spike before reps settle. Northwind cut them 31% in 40 days with reminder timing. I mapped the same 3 fixes for Acme in a 1-page checklist. Reply "send" and I'll send it. No call."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
