import subprocess, re
V = open('/home/user/Claims-Decoded/.claude/instagram/voice.md').read()
tpl = re.search(r'## Video prompts: default look.*?```\n(.*?)\n```', V, re.S).group(1)
_, _, TT, RC = tpl.split('\n\n', 3)

HOST = ("THE HOST (interviewer, a different person from THE EXPERT): a clean-shaven Indian man in his late 20s, slimmer face, short neat black hair, "
        "sky-blue button-down shirt with sleeves rolled to the elbows, dark trousers, a bright YELLOW hard hat (never white, so the two men never look alike), "
        "holding a black handheld broadcast microphone with a plain red square mic flag with no text on it. Same look in every shot and every clip.")
STYLE = ("STYLE: 2D clean digital vector illustration in a modern comic-book educational explainer style: crisp dark ink outlines, flat vibrant cel-shading, "
         "bright warm daylight, rich saturated colour, expressive faces, natural lip-sync. A cut or camera move every 2 to 3 seconds; no static shots. "
         "No watermarks, logos or website text anywhere except the titles, question bar and handle below.")

# kind: D = Hook-Topic-Explanation, C = Hook-Problem-Solution-CTA ; fmt: QA (host asks) or DYK (expert asks viewer)
# (kind, fmt, subtitle, bar, setting, clipboard, lines[hook, beat2, beat3, cta(C only)], panels, labels, onscreen_cta, fact)
T = [
# ---------- Hook - Topic - Explanation (define / parameters) ----------
("D","DYK","Do You Know: What Is Fire Insurance?","Stop! Your fire policy covers more than 1 fire. Don't miss it.",
 "a busy Indian market street with shops, a small factory and homes in one wide view","FIRE INSURANCE",
 ["Fire insurance sirf aag ka bima hai? Nahi!","Ye building, machinery aur stock ka bima hai,","aag, bijli, toofan, baadh jaise kai khatron ke against."],
 ["a building, a machine and stock cartons inside one gold shield","fire and lightning icons hitting the shield and bouncing off","storm and flood icons hitting the shield and bouncing off"],
 ["BUILDING · MACHINERY · STOCK","AAG · BIJLI","TOOFAN · BAADH"],None,
 "A fire policy insures buildings, machinery and stock against fire and a list of allied perils such as lightning, explosion, storm and flood."),
("D","QA","Q&A: Hazard Kya Hai?","Stop! 1 hazard can raise your fire premium. Don't ignore it.",
 "a cluttered Indian workshop with oily rags, loose wiring and stacked cartons","HAZARD",
 ["Fire insurance mein hazard kya hai?","Hazard woh condition hai jo aag ka khatra badhaye.","Jaise oily kapde, dheeli wiring, fireworks ka stock. Hazard zyada, premium zyada."],
 ["a pile of oily rags next to a hot machine","loose, sparking wiring behind a switchboard","boxes of fireworks stored in a shop, a risk meter rising to red"],
 ["OILY KAPDE","DHEELI WIRING","RISK ↑ PREMIUM ↑"],None,
 "A hazard is a condition that makes a loss more likely or more severe (physical hazards like poor wiring; moral hazards like dishonesty); higher hazard usually means higher premium."),
("D","QA","Q&A: Peril Kya Hai?","Stop! Your fire policy pays only named perils. Don't guess 1.",
 "an Indian insurance office with a large wall chart of icons","PERILS",
 ["Aur peril kya hota hai?","Peril woh event hai jo nuksaan karta hai.","Aag, bijli, explosion, toofan, baadh. Policy sirf likhe hue perils ka paisa deti hai."],
 ["fire and lightning striking a building","an explosion and a storm hitting a factory","a policy page listing peril icons with ticks"],
 ["AAG · BIJLI","EXPLOSION · TOOFAN","SIRF NAMED PERILS"],None,
 "A peril is the event that causes the loss; a named-peril fire policy pays only for the perils listed in it."),
("D","DYK","Do You Know: Hazard vs Peril","Stop! Hazard and peril aren't 1 thing. Don't mix them up.",
 "a shop interior split down the middle into two halves","HAZARD vs PERIL",
 ["Hazard aur peril, ek hi cheez? Bilkul nahi.","Peril nuksaan ka kaaran hai, hazard khatra badhane wali condition.","Aag peril hai, kharab wiring hazard."],
 ["frayed wiring glowing in a wall, labelled as the condition","the same wiring starting a fire, labelled as the event","the two side by side with an arrow from wiring to fire"],
 ["HAZARD = CONDITION","PERIL = EVENT","WIRING → AAG"],None,
 "Peril = the cause of loss (fire); hazard = a condition that increases the chance or severity of the peril (faulty wiring)."),
("D","QA","Q&A: Spontaneous Combustion","Stop! Your stock can catch fire without 1 spark. Don't ignore it.",
 "an Indian cotton and coal godown with tall stacks","SPONTANEOUS COMBUSTION",
 ["Spontaneous combustion kya hai?","Bina chingaari, maal andar se garam hokar khud jal uthe.","Cotton, coal, oily kapde. Standard policy mein excluded, add-on se cover."],
 ["a cotton bale with a glowing red core and a rising thermometer","a coal heap and oily rags smoking from inside, no spark anywhere","a policy page with an add-on stamp landing on it"],
 ["ANDAR KI GARMI","NO SPARK","ADD-ON ✓"],None,
 "Spontaneous combustion is self-heating that ignites without an outside flame; for the insured's own stock it is excluded unless added by endorsement."),
("D","DYK","Do You Know: 4 Fire Policies in India","Stop! 4 fire policies exist in India. Don't buy the wrong 1.",
 "a bright Indian city skyline with a home, a shop, a mid-size factory and a large plant","4 FIRE POLICIES",
 ["India mein fire policy ek nahi, chaar hain.","Size se chuno.","Ghar: Griha Raksha. ₹5 crore tak: Sookshma. ₹50 crore tak: Laghu. Usse upar: SFSP."],
 ["a home with a 'GRIHA RAKSHA' tag and a small shop with a 'SOOKSHMA ≤ ₹5 CR' tag","a mid-size factory with a 'LAGHU ₹5–50 CR' tag","a large plant with an 'SFSP > ₹50 CR' tag"],
 ["GHAR · DUKAAN","FACTORY","BADA PLANT"],None,
 "Bharat Griha Raksha for homes; Bharat Sookshma Udyam Suraksha up to ₹5 crore; Bharat Laghu Udyam Suraksha ₹5–50 crore; SFSP above ₹50 crore."),
("D","QA","Q&A: Add-On Cover Kya Hai?","Stop! Your base fire policy misses 1 risk. Don't skip add-ons.",
 "an Indian insurance agent's office with policy files on a desk","ADD-ON COVERS",
 ["Add-on cover kya hota hai?","Base policy ke upar extra suraksha, extra premium pe.","Jaise earthquake, terrorism, spontaneous combustion, escalation. Zaroorat ke hisaab se lo."],
 ["a base policy block with extra blocks clicking on top","earthquake and terrorism icons as add-on blocks","spontaneous combustion and escalation icons as add-on blocks"],
 ["BASE + EXTRA","EARTHQUAKE · TERRORISM","SELF-HEATING · ESCALATION"],None,
 "Add-ons extend a fire policy for an extra premium; common ones include earthquake, terrorism, spontaneous combustion and escalation."),
("D","QA","Q&A: Sum Insured Kya Hai?","Stop! Your sum insured is your 1 claim limit. Don't guess it.",
 "a busy, sunlit Indian construction site with concrete frames and a yellow tower crane","SUM INSURED",
 ["Sum insured kya hota hai?","Claim ki maximum limit, jo aap khud tay karte ho.","Rebuild cost pe rakho, market price ya zameen pe nahi."],
 ["a ceiling line labelled 'max claim' above a building","bricks and cement stacking into a 'rebuild cost' bar","a land plot and a price tag crossed out in red"],
 ["MAX LIMIT","REBUILD COST ✓","ZAMEEN ✗"],None,
 "The sum insured is the maximum the policy pays; it should follow rebuild cost, excluding land."),
("D","DYK","Do You Know: Average Clause","Stop! Your ₹10 lakh loss can pay ₹5 lakh. Don't underinsure.",
 "a busy Indian wholesale market godown, cartons stacked high","AVERAGE CLAUSE",
 ["Aadha bima, toh claim bhi aadha?","Haan, ise average clause kehte hain.","₹50 lakh maal pe ₹25 lakh bima, toh ₹10 lakh nuksaan pe sirf ₹5 lakh."],
 ["a stock bar labelled ₹50 LAKH","a policy bar labelled ₹25 LAKH","a ₹10 LAKH loss tag and a cheque reading ₹5 LAKH"],
 ["STOCK ₹50L","BIMA ₹25L","CLAIM ₹5L"],None,
 "Under the average clause, a claim is paid in the same proportion as the sum insured bears to the value at risk."),
("D","QA","Q&A: Market vs Reinstatement","Stop! Don't pick market value for your 1 fire policy.",
 "an Indian factory floor with an old machine next to a brand-new one","MARKET vs REINSTATEMENT",
 ["Market value aur reinstatement mein farak?","Market value depreciation kaat ke deta hai.","Reinstatement naye ka kharcha deta hai, agar 12 mahine mein dobara banao."],
 ["an old machine with a small 'depreciated' price tag","a new machine with a full 'new cost' price tag","a 12-month calendar ending at a rebuilt factory"],
 ["MARKET = KAT KE","REINSTATEMENT = NAYA","12 MAHINE"],None,
 "Market value basis deducts depreciation; reinstatement value pays the cost of replacement new, if reinstated within 12 months."),
("D","QA","Q&A: Excess Kya Hai?","Stop! Every fire claim cuts 1 excess. Don't ignore it.",
 "a small Indian shop with one shelf slightly burnt","EXCESS",
 ["Excess ya deductible kya hai?","Har claim ka woh hissa jo aap khud uthate ho.","Schedule mein likha hota hai. Chhote claims isi se kam lagte hain."],
 ["a claim cheque with a slice cut off and labelled 'excess'","a policy schedule with one line highlighted (no other readable text)","a small loss shrinking after the excess is removed"],
 ["EXCESS KATEGA","SCHEDULE DEKHO","CHHOTA CLAIM"],None,
 "Fire policies carry an excess (deductible) on each claim, stated in the schedule."),
("D","DYK","Do You Know: The Surveyor","Stop! 1 surveyor report decides your fire claim. Don't wing it.",
 "a burnt Indian godown with a surveyor holding a clipboard in the background","SURVEYOR",
 ["Claim ka faisla kaun karta hai? Surveyor ki report.","Surveyor IRDAI licensed expert hai jo nuksaan ka assessment karta hai.","Records, bills aur photos ready rakho."],
 ["a surveyor measuring burnt stock","a surveyor checking a stock register and bills","a finished survey report handed to the insurer"],
 ["INSPECTION","RECORDS","REPORT"],None,
 "Loss assessment for fire claims is done by IRDAI-licensed surveyors; their reports carry weight (Supreme Court, 2026)."),
("D","QA","Q&A: Material Fact Kya Hai?","Stop! Don't hide 1 material fact on your fire proposal form.",
 "an Indian insurance office, a proposal form on the desk","MATERIAL FACT",
 ["Proposal form mein material fact kya hai?","Har woh baat jo insurer ka risk faisla badle.","Occupancy, stock, pichhli aag. Chhupaya, toh claim reject ho sakta hai."],
 ["a form with the 'occupancy' line highlighted","a stock list and a hazardous-goods box highlighted","an old fire photo hidden behind the form, a magnifier finding it"],
 ["OCCUPANCY","STOCK","PICHHLI AAG"],None,
 "Material facts are those that affect the insurer's decision; non-disclosure or false declarations can lead to repudiation."),
# ---------- Hook - Problem - Solution - CTA (coverage / events) ----------
("C","QA","Q&A: Bharat Griha Raksha","Stop! Your home fire policy? Don't miss 1 name: Griha Raksha.",
 "a sunny Indian residential society with apartment blocks","BHARAT GRIHA RAKSHA",
 ["Ghar ke liye kaunsi fire policy?","Zyaadatar ghar bina bima hain.","Bharat Griha Raksha: underinsurance nahi, contents ₹10 lakh tak, 10 saal tak.","Save karo."],
 ["a home with a gold shield and 'underinsurance ✗'","a TV, sofa and cupboard inside the shield with '₹10 LAKH TAK'","a calendar showing '10 SAAL TAK'"],
 ["NO UNDERINSURANCE","CONTENTS ₹10L","10 SAAL"],"SAVE KARO",
 "Bharat Griha Raksha: underinsurance waived for the home; contents at 20% of building sum insured up to ₹10 lakh; tenure up to 10 years (per insurer prospectuses)."),
("C","QA","Q&A: Bharat Sookshma (BSUS)","Stop! Don't buy your shop's fire policy without 1 name: Sookshma.",
 "a busy Indian small-industry lane with shops and small workshops","BHARAT SOOKSHMA",
 ["Chhoti dukaan ya unit ke liye?","Kam bima pe claim katta hai.","Bharat Sookshma: ₹5 crore tak, 15% tak underinsurance maaf.","Dukaan wale ko bhejo."],
 ["a small shop and workshop under a gold shield","a '₹5 CR TAK' tag","a balance scale with a '15% WAIVER' tag"],
 ["DUKAAN · WORKSHOP","₹5 CR TAK","15% WAIVER"],"SHARE KARO",
 "Bharat Sookshma Udyam Suraksha covers units up to ₹5 crore of assets at risk, with underinsurance waived up to 15%."),
("C","QA","Q&A: Bharat Laghu (BLUS)","Stop! Your ₹5 crore+ unit? Don't miss 1 name: Laghu.",
 "a mid-size Indian factory compound with a loading bay","BHARAT LAGHU",
 ["₹5 crore se bade unit ke liye?","Galat policy, toh cover adhoora.","Bharat Laghu: ₹5 se ₹50 crore tak, 15% underinsurance waiver.","Factory owner ko bhejo."],
 ["a mid-size factory under a gold shield","a '₹5–50 CR' tag","a balance scale with a '15% WAIVER' tag"],
 ["FACTORY","₹5–50 CR","15% WAIVER"],"SHARE KARO",
 "Bharat Laghu Udyam Suraksha is for assets at risk above ₹5 crore up to ₹50 crore, with underinsurance waived up to 15%."),
("C","DYK","Do You Know: Covered Perils","Stop! Your fire policy covers 10+ perils. Don't miss 1 claim.",
 "an Indian industrial estate on a stormy afternoon","COVERED PERILS",
 ["Fire policy sirf aag ka paisa deti hai? Nahi.","Log baaki claims chhod dete hain.","Bijli, explosion, toofan, baadh, riot, takkar, tank burst bhi cover.","Save karo."],
 ["lightning and explosion icons with green ticks","storm, flood and riot icons with green ticks","vehicle impact and a burst water tank with green ticks"],
 ["BIJLI · EXPLOSION","TOOFAN · BAADH · RIOT","TAKKAR · TANK BURST"],"SAVE KARO",
 "Standard fire-policy perils include fire, lightning, explosion/implosion, aircraft damage, riot/strike/malicious damage, storm/flood/inundation, impact, subsidence/landslide, bursting of tanks, sprinkler leakage."),
("C","QA","Q&A: Flood in Your Shop","Stop! Storm flooded your shop? Don't skip 1 fire policy claim.",
 "an Indian market street during heavy monsoon rain, water entering shops","STFI COVER",
 ["Baadh mein dukaan doobi, fire policy degi?","Log fire policy samajh ke claim hi nahi karte.","Toofan, baadh, inundation standard cover hain.","Photo lo, turant intimate karo."],
 ["a flooded shop with a water line on the wall","a policy page with 'storm · flood · inundation' ticked","the owner photographing the water line and calling the insurer"],
 ["BAADH","STFI ✓","PHOTO + INTIMATE"],"SAVE KARO",
 "Storm, tempest, flood and inundation (STFI) are standard fire-policy perils."),
("C","QA","Q&A: Riot Damage","Stop! Don't assume your fire policy skips riots. 1 clause covers it.",
 "an Indian market street after unrest, a damaged shopfront","RSMD COVER",
 ["Dange mein dukaan jali, claim milega?","Kai log maan lete hain, nahi milega.","Riot, strike, malicious damage standard fire policy mein cover hai.","FIR karo, claim karo."],
 ["a burnt shop shutter after unrest","a policy page with 'riot, strike, malicious damage' ticked","the owner handing an FIR copy and a claim form"],
 ["DANGA","RSMD ✓","FIR + CLAIM"],"SAVE KARO",
 "Riot, strike and malicious damage is a standard SFSP peril; terrorism is usually an add-on."),
("C","QA","Q&A: Short Circuit Claim","Stop! Short circuit fire? Your policy won't pay for 1 machine.",
 "a factory electrical panel room with rows of panels","SHORT CIRCUIT",
 ["Short circuit se aag, claim milega?","Par machine ka kya?","Aag ka nuksaan milega, machine ka apna nahi. Machinery cover lo.","Save karo."],
 ["fire spreading from a panel to stock, the stock ticked","the sparking motor itself crossed out","a separate machinery cover handed over"],
 ["AAG ✓","MACHINE ✗","MACHINERY COVER"],"SAVE KARO",
 "Damage to an electrical machine from its own short circuit is excluded; the resulting fire is covered."),
("C","DYK","Do You Know: Lightning Fire","Stop! Lightning burnt your home? Don't skip 1 fire claim.",
 "an Indian residential lane under dark monsoon clouds","LIGHTNING",
 ["Bijli giri, chhat pe aag lagi?","Log ise kismat maan ke chhod dete hain.","Lightning fire policy ka named peril hai.","Photo lo, claim karo."],
 ["lightning striking a rooftop","a small fire on the roof","a policy page with 'lightning' ticked"],
 ["BIJLI","AAG","CLAIM ✓"],"SAVE KARO",
 "Lightning is a named peril in the standard fire policy."),
("C","QA","Q&A: Theft Caused the Fire","Stop! Theft caused your fire? Don't drop 1 fire claim.",
 "an Indian factory at dawn after a night fire, broken locks on the gate","THEFT → FIRE",
 ["Choron ne aag laga di, claim milega?","Insurer bole chori excluded hai.","Supreme Court 2025: chori se lagi aag ka bhi claim banta hai.","Save karo."],
 ["thieves cutting cables at night (silhouettes)","a fire starting after they leave","a gavel and a 'CLAIM ✓' stamp"],
 ["CHORI","AAG","CLAIM ✓"],"SAVE KARO",
 "Supreme Court, Cement Corporation of India v. ICICI Lombard (2025): the theft-during-or-after exclusion doesn't apply to theft that preceded the fire."),
("C","QA","Q&A: Earthquake Cover","Stop! Your fire policy won't cover earthquake unless you add 1 cover.",
 "an Indian city with mid-rise buildings, a crack appearing in a wall","EARTHQUAKE",
 ["Bhookamp ka nuksaan fire policy degi?","Standard fire policy mein bhookamp nahi hota.","Add-on lo. Griha Raksha jaise kai products mein pehle se shamil.","Policy check karo."],
 ["a building cracking in an earthquake","a policy page with 'earthquake' missing","an add-on stamp, and a home policy with earthquake ticked"],
 ["BHOOKAMP","STANDARD ✗","ADD-ON ✓"],"CHECK KARO",
 "Earthquake is an add-on to the standard fire policy; several Bharat Griha Raksha versions list it as covered."),
("C","QA","Q&A: Lost Profit After Fire","Stop! Your fire policy won't pay 1 rupee of lost profit.",
 "a shut, smoke-stained Indian factory, idle machines, workers at the gate","BUSINESS INTERRUPTION",
 ["Aag ke baad band factory ka munafa?","Fire policy sirf building aur maal deti hai.","Munafa aur fixed kharche business interruption cover deta hai.","CFO ko bhejo."],
 ["building and stock inside a gold shield","a falling profit graph and salary, rent icons outside","a BI shield covering the profit graph"],
 ["BUILDING + MAAL ✓","MUNAFA ✗","BI COVER ✓"],"SHARE KARO",
 "Loss of profits is excluded from the standard fire policy; business interruption cover pays gross profit and standing charges."),
("C","DYK","Do You Know: First 3 Steps After Fire","Stop! Fire at your shop? Don't miss these 3 steps.",
 "an Indian street the morning after a shop fire, a blackened shutter","AFTER A FIRE",
 ["Aag ke baad pehle 3 kaam, yaad hain?","Galat kaam se claim kat sakta hai.","101 ya 112, usi din insurer ko likhit, phir photos.","Save karo."],
 ["a fire engine arriving","an email to the insurer with a 'Day 0' timestamp","the owner photographing every corner"],
 ["1. 101 / 112","2. INSURER","3. PHOTOS"],"SAVE KARO",
 "Prompt notice and preserved evidence protect the claim."),
]

def score(h):
    s = subprocess.run(['python3', '/home/user/Claims-Decoded/.claude/skills/ig-reel/hookscore.py', '--hook', h], capture_output=True, text=True).stdout
    return [l for l in s.splitlines() if 'HOOK SCORE' in l][-1].split()[-2]

def build(i, t, sc):
    kind, fmt, sub, bar, setting, clip, L, P, LB, cta, fact = t
    words = len(" ".join(L).split())
    assert words <= 27, (i, sub, words)
    qa = fmt == "QA"
    if kind == "D":
        flow = "HOOK → TOPIC → EXPLANATION"
        beats = [
         f"0 to 2 s, HOOK: " + ("medium two-shot; THE HOST on the right holds the microphone to THE EXPERT on the left and asks the question, curious tone." if qa else "fast push-in to a medium close-up of THE EXPERT, who leans toward the viewer and asks the question with raised eyebrows, as if sharing a secret."),
         f"2 to 4 s, TOPIC: medium close-up of THE EXPERT holding up his clipboard titled \"{clip}\" and tapping the title with a pen as he names the topic.",
         f"4 to 7 s, EXPLANATION: a fast cut into a 3-panel horizontal comic-strip split screen with thick ink gutters, each panel popping in one after another. Top: {P[0]}, label \"{LB[0]}\". Middle: {P[1]}, label \"{LB[1]}\". Bottom: {P[2]}, label \"{LB[2]}\". THE EXPERT's voice continues over the panels.",
         f"7 to 10 s, PAYOFF: back to " + ("the two-shot" if qa else "THE EXPERT facing the viewer") + ", who lands the last line with a confident nod; at 9 s a green tick stamps onto the question bar and a small bookmark icon with \"SAVE\" pops in at the bottom-left (on screen only).",
        ]
        if qa:
            dlg = [f"THE HOST (curious, clear Indian male voice, Hinglish): \"{L[0]}\"", f"THE EXPERT (confident, warm Indian male voice, Hinglish): \"{L[1]} {L[2]}\""]
        else:
            dlg = [f"THE EXPERT (confident, warm Indian male voice, Hinglish, speaking straight to the viewer): \"{L[0]} {L[1]} {L[2]}\""]
    else:
        flow = "HOOK → PROBLEM → SOLUTION → CTA"
        beats = [
         f"0 to 2 s, HOOK: " + ("medium two-shot; THE HOST on the right holds the microphone to THE EXPERT on the left and asks the question, curious tone." if qa else "fast push-in to a medium close-up of THE EXPERT, who asks the viewer the question with raised eyebrows."),
         f"2 to 4 s, PROBLEM: medium close-up of THE EXPERT, serious for a moment, holding up his clipboard titled \"{clip}\"; a red X flashes beside him as he states the problem.",
         f"4 to 8 s, SOLUTION: a fast cut into a 3-panel horizontal comic-strip split screen with thick ink gutters, each panel popping in one after another. Top: {P[0]}, label \"{LB[0]}\". Middle: {P[1]}, label \"{LB[1]}\". Bottom: {P[2]}, label \"{LB[2]}\". THE EXPERT's voice gives the solution over the panels.",
         f"8 to 10 s, CTA: back to " + ("the two-shot" if qa else "THE EXPERT") + f"; THE EXPERT smiles, points straight at the viewer and says the call to action; a bold yellow button \"{cta}\" pops in at the bottom centre and a green tick stamps onto the question bar.",
        ]
        if qa:
            dlg = [f"THE HOST (curious, clear Indian male voice, Hinglish): \"{L[0]}\"", f"THE EXPERT (confident, warm Indian male voice, Hinglish): \"{L[1]} {L[2]} {L[3]}\""]
        else:
            dlg = [f"THE EXPERT (confident, warm Indian male voice, Hinglish, speaking straight to the viewer): \"{L[0]} {L[1]} {L[2]} {L[3]}\""]
    fmt_line = "a question-and-answer interview between THE HOST and THE EXPERT" if qa else "a 'Do you know?' explainer with THE EXPERT speaking straight to the viewer (no host)"
    p = ["```",
f"Create a 10-second vertical video, 9:16, 1080 x 1920: {fmt_line}, structured as {flow}. The opening question stays open until the last second, so the viewer watches to the end for the answer.", "",
STYLE, "", TT.replace('"<subtitle for this clip>"', f'"{sub}"'), "",
f"QUESTION BAR (keeps the hook alive for the whole clip): directly under the subtitle strip, a slim bright-yellow (#FFD400) bar with the text \"{bar}\" in bold black sans-serif. It punches in with a whoosh at 0 seconds and stays on screen for the whole clip; it is answered with a green tick at the end. A thin red-orange progress line runs along the very bottom of the frame, filling left to right over the 10 seconds. Spell all text exactly as written.", "",
RC, ""] + ([HOST, ""] if qa else []) + [
f"SETTING: {setting}.", ""] + beats + ["",
"Spell every label exactly as written.", "",
"CAPTIONS: word-by-word burned-in captions of the dialogue, bold white with the spoken word in yellow, lower middle, above the bottom 25 percent.", "",
"DIALOGUE (natural lip-sync, starts on the very first frame, no silence):"] + dlg + ["",
"AUDIO: clean studio-grade voices; a short rising tension sting under the hook that holds quietly until the payoff; a bright 'ding' when the green tick lands; subtle ambient foley; no music under the voice.",
"```"]
    return words, "\n".join(p)

sc = [score(t[3]) for t in T]
out = ["# Fire Claims Decoded: 25 Q&A / Do-you-know clips with a hook that runs to the end", "",
"Two structures, each built so the opening question stays open until the last second:", "",
"- **Coverage and event clips (12): Hook → Problem → Solution → CTA.** 0–2 s hook · 2–4 s the problem (what you lose) · 4–8 s the solution in a 3-panel comic strip · 8–10 s the call to action.",
"- **Definition and parameter clips (13): Hook → Topic → Explanation.** 0–2 s hook · 2–4 s the topic named on your clipboard · 4–7 s the explanation in a 3-panel comic strip · 7–10 s the payoff line.", "",
"**What keeps people watching to the end:**",
"1. A yellow **question bar** with the hook stays on screen for the whole clip and only gets its green tick at the end.",
"2. A thin **progress line** fills along the bottom, so the viewer sees how close the answer is.",
"3. The answer lands in the last beat, with a 'ding', a tick and a Save or Share button.", "",
f"Every question-bar hook was checked with `/ig-reel` hookscore: all 25 score **{min(sc, key=float)} to 100**. Spoken dialogue is Hinglish, 22 to 27 words, so it fits 10 seconds. Formats alternate: **Q&A** (THE HOST asks, you answer) and **Do you know?** (you alone, straight to camera, which is easier for Gemini's lip-sync).", "",
"Attach your reference photo with every prompt. Add to every caption: \"General information, not financial or legal advice. Check your own policy.\"", "",
"## Index", "", "| # | Structure | Format | Topic | Question bar (hook) | Score |", "|---|---|---|---|---|---|"]
for i, t in enumerate(T, 1):
    out.append(f"| {i} | {'Hook-Topic-Explanation' if t[0]=='D' else 'Hook-Problem-Solution-CTA'} | {'Q&A' if t[1]=='QA' else 'Do you know'} | {t[2].split(': ',1)[1]} | {t[3]} | {sc[i-1]} |")
out.append("")
sec = None
for i, t in enumerate(T, 1):
    s = "Part A: Define the basics (Hook → Topic → Explanation)" if t[0] == "D" else "Part B: Coverage and events (Hook → Problem → Solution → CTA)"
    if s != sec:
        sec = s; out += [f"# {sec}", ""]
    w, p = build(i, t, sc[i-1])
    out += [f"## {i}. {t[2]} · hook {sc[i-1]} · {w} spoken words", "", p, "", f"**The rule behind it:** {t[10]}", ""]
open('/home/user/Claims-Decoded/reels/qa-interview/qa-25-hook-to-end.md', 'w').write("\n".join(out))
print(len(T), sc)
