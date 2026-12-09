# MPrompting 0.0.3

MPrompting now starts from how a model, chatbot or agent misbehaves, not only from a request to write or fix a prompt. Say that the bot invents answers, that the same input gets a different result on every run, that an agent loses track, picks the wrong tool or skips a step, or that someone got the hidden instructions out of it, and the prompt, context or risk work that repairs it starts.

What a source prescribes is unchanged: no rule, number, condition or pinned commit moved. The words that select a capability changed, in the package description, the entries and the intents, and the trigger and routing cases gained first-person complaints and near misses. Built with Muro 0.0.5 at commit 93749f0 from the inputs this file already carried.

Verified: the package validates and builds, and the file passes `muro project verify`. A fresh model session that saw only the skill descriptions answered the whole trigger suite: 18 of 18 cases as expected (11 to invoke, 7 to leave alone). Another answered the 5 new routing cases from the catalog: 5 of 5 as expected. One run per case; the routing cases from earlier versions were checked for validity, not answered again.

Not executed: no session on a real host (Claude Code, Codex and the others), and no capability was run.

- The catalog is 5 capabilities from 2 inputs.

Released from `mprompting.mp` (SHA-256 `8293917b741212dacdc9538a6c70b12d97cc0819d2aeedd20bbbf2374625f27d`) as pushed to acaprino/mprompting at commit `e0f9356f92ac040a108628e8a952b4aa538785fc`; the store was written by Muro at commit `93749f03924b33f0bbd8bbeafdc24909cbae4066`.
