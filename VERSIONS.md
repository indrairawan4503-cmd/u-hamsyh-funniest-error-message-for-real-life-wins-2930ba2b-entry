# Variant A — Wi-Fi dies at the worst moment (iteration log)

Concept: home Wi-Fi dying mid video call / mid upload. One concrete everyday
scene + one surprising turn. Judged against the brief's criteria in order:
everyday problem first, joke lands on first read, realistic deadpan code,
tight sentence with funniest words late, good-natured.

| Ver | Words | Chars | Text | Why it changed |
|-----|-------|-------|------|----------------|
| v1 | 18 | 115 | Error 503: Your Wi-Fi dropped mid-sentence, so your boss now thinks you quit dramatically instead of just freezing. | First draft. Code is wrong: 503 is a server error, not a Wi-Fi drop. |
| v2 | 17 | 128 | ERR_INTERNET_DISCONNECTED: Your Wi-Fi died mid-sentence, so your boss now thinks you quit dramatically instead of just freezing. | Real Chrome code. But "quit dramatically instead of just freezing" is wordy and the punchline arrives early. |
| v3 | 18 | 107 | ERR_UPLOAD_FAILED: Your Wi-Fi died at 99%, so your 2-hour upload is now a screensaver of your own patience. | Tried the upload angle. "Screensaver of your own patience" needs explaining — fails criterion 2. |
| v4 | 18 | 112 | ERR_INTERNET_DISCONNECTED: Your Wi-Fi died at 99% of the upload, so the file survived but your deadline did not. | Upload angle, tighter, but "deadline did not" is flat; the joke is a shrug, not a laugh. |
| v5 | 17 | 128 | ERR_INTERNET_DISCONNECTED: Your Wi-Fi died mid-call, so your boss watched you freeze mid-sentence and assumed you were thinking. | Back to the call. "Assumed you were thinking" is funny, but "watched you freeze" slows the read. |
| v6 | 17 | 126 | ERR_INTERNET_DISCONNECTED: Your Wi-Fi died mid-sentence, so your colleagues now believe you quit your job in dramatic silence. | "Dramatic silence" is a good late punchline, but "colleagues now believe" is weaker than a boss thinking it. |
| v7 | 18 | 118 | ERR_INTERNET_DISCONNECTED: Your Wi-Fi died mid-sentence, so your boss now thinks you resigned in the middle of a word. | "Resigned in the middle of a word" lands hard and late; "in the middle of a" is filler, though. |
| v8 | 13 | 103 | ERR_INTERNET_DISCONNECTED: Your Wi-Fi died mid-sentence, so your boss now thinks you resigned mid-word. | **PICKED.** Same punchline as v7 minus 5 filler words; "resigned mid-word" is the last word, parallel to "mid-sentence", instant recognition, good-natured. |

## Picked

**v8** — `ERR_INTERNET_DISCONNECTED: Your Wi-Fi died mid-sentence, so your boss now thinks you resigned mid-word.`
13 words, 103 chars, 1 sentence. Criterion check: (1) everyday problem, on-subject;
(2) joke lands instantly — everyone has frozen on a call; (3) real Chrome error
code, deadpan, feeds the joke; (4) tightest version, funniest words last;
(5) pokes at the situation, not a person.
