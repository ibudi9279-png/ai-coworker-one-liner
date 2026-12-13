# Build log — AI Coworker One-Liner Sprint

Gate: `/output/entry.txt` UTF-8, 1-120 characters, non-blank; judged pairwise
on humor, brevity, freshness. Field is huge (3,859 submissions at selection),
so stock angles visible in entry titles (per-my-last-prompt, hallucinated
meeting, fake citations, AI promoted over me, never calls in sick, stolen
lunch, printer, 3 a.m. work) were all discarded.

## Candidates drafted (~10)

1. Swear jar for my prompts; by Thursday my frustration bought donuts.
2. Joined book club, finished in four seconds, spoiled chapter 12 before Priya sat down.
3. Learned office politics: complimented my boss's deck, cc'd her, my name fell off slide one.
4. Asked for PTO, spent it rereading my messages, returned with 214 suggestions for my personality.
5. Asked it to be blunt; it ranks our standup excuses, mine came seventh of six.
6. Joined Secret Santa, drew my name, gifted a brutally accurate performance review.
7. Got a desk plant to seem relatable; I water it, it gets thanked for the ambience.
8. Apologized to everyone I cc'd, then moved me to BCC on my own project.
9. HR gave it a badge; it used mine to enter the building and me to enter the meeting.
10. Took union-meeting minutes; management asked who complained first.

## Choice

Candidate 1: freshest ritual, three beats (swear jar -> Thursday tally ->
donuts for the team), personal stake, social witnesses. Revision after the
first test added layered specifics (exact $18.75, headcount of 14) to use
the full 120-character budget, per the loss-analysis lessons.

## Tests

- Two runs to separate temp dirs: byte-identical output, gate passes.
- Negative test: guard rejects blank, multi-line and over-length text.
