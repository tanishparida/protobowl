#!/usr/bin/env python3
"""Convert DD Trainer's questions into ProtoBowl's question format."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRAINER = ROOT.parent / "Questionably-Ethical-Astronomy-Tool" / "dd_trainer"
QUESTIONS = json.loads((TRAINER / "data/questions.json").read_text())
BANK = json.loads((TRAINER / "data/bank.js").read_text().removeprefix("window.BANK = ").rstrip(";\n"))
CURATED_QUESTIONS = json.loads((ROOT / "data/curated-dd-questions.json").read_text())
CURATED_QUESTIONS += json.loads((ROOT / "data/expanded-dd-questions.json").read_text())
CURATED_QUESTIONS += json.loads((ROOT / "data/focused-dd-questions.json").read_text())
TOPICS = BANK["topics"]

# Rewrite multiple-choice stems that depend on choices which ProtoBowl does
# not display. Keep these edits in the generator so rebuilding the bank does
# not reintroduce incomplete prompts.
QUESTION_EDITS = {
    "qd5516f58e2": {
        "question": "Which GRADE upgrade factor describes an effect estimate too large to be plausibly explained by bias or confounding?",
        "answer": "Large magnitude of effect",
    },
    "q860106be3a": {
        "question": "What area of epidemiology gained prominence after the 2001 anthrax attacks?",
        "answer": "Bioterrorism",
    },
    "qd52562a227": {
        "question": "CDC's original Winnable Battles included tobacco, obesity, HIV, teen pregnancy, food safety, healthcare-associated infections, and motor vehicle injuries. Which major chronic disease was not among those named priorities?",
        "answer": "Cancer",
    },
    "q83b3a0ec32": {
        "question": "Using evidence that lead exposure causes similar effects in animal models to support a causal link in humans illustrates which Bradford Hill criterion?",
        "answer": "Analogy",
    },
    "qf317bdbbac": {
        "question": "Reported cases suddenly spike. What finding would support a true outbreak rather than a reporting or testing artifact?",
        "answer": "Common-source exposure",
    },
    "q7fc0959561": {
        "question": "Which invasive group A strep infection rapidly destroys fascia and deeper soft tissue?",
        "answer": "Necrotizing fasciitis",
    },
    "q9bfbd2a072": {
        "question": "Is the prodromal period part of the subclinical stage or the clinical stage?",
        "answer": "Clinical stage",
    },
    "qa4ded177f3": {
        "question": "Is simply grouping participants, without a defined method such as stratification or matching, a standard way to control confounding?",
        "answer": "No",
    },
    "q02937d6007": {
        "question": "Toxoid vaccines target bacterial toxins, such as tetanus toxin. Are toxoid vaccines used to prevent influenza?",
        "answer": "No",
    },
    "q52e8c9f8ad": {
        "question": "Which limitation makes Koch's postulates difficult to apply to viruses and other pathogens that cannot grow in pure culture?",
        "answer": "Unculturable pathogens",
    },
    "q2423a0e140": {
        "question": "Which WHO priority disease, named for a German city, is caused by a filovirus?",
        "answer": "Marburg virus disease",
    },
    "q97035114c8": {
        "question": "What outbreak timing interval can an epidemic curve help investigators estimate?",
        "answer": "Likely exposure period",
    },
    "qff99b7fa63": {
        "question": "Airborne particles can remain suspended and travel beyond close range. Is airborne spread classified as direct or indirect transmission?",
        "answer": "Indirect transmission",
    },
    "qd0b024285b": {
        "question": "Are insects classified as living vectors or inanimate vehicles of transmission?",
        "answer": "Living vectors",
    },
    "q749bb1bee9": {
        "question": "Routine mammography detects disease before symptoms appear. Which level of prevention does this screening represent?",
        "answer": "Secondary",
    },
    "qe9fbbff955": {
        "question": "Sensitivity is the proportion of people with disease who test positive. Is sensitivity one of the Bradford Hill criteria for causation?",
        "answer": "No",
    },
    "q6b5838bb62": {
        "question": "The incubation period is the time between infection and symptoms. Is it one of the six links in the chain of infection?",
        "answer": "No",
    },
    "q9128fe47b1": {
        "question": "Name two study methods that reduce bias: one that hides group information during assessment and one that assigns exposure randomly.",
        "answer": "Blinding and randomization",
    },
    "q8874fc9370": {
        "question": "Cancer, hypertension, and COPD are examples of which broad disease category?",
        "answer": "Non-communicable diseases",
    },
    "qa433f3544d": {
        "question": "What is the time-course classification of influenza, which usually has sudden onset and short duration?",
        "answer": "Acute disease",
    },
    "q298d5edb04": {
        "question": "Public regulation restricts tobacco advertising to prevent the social conditions that lead people to start smoking. Which prevention level aims to stop risk factors from developing in the first place?",
        "answer": "Primordial",
    },
    "q55d8465090": {
        "question": "Antiviral treatment for a patient who already has influenza aims to limit complications of established disease. Which prevention level does this represent?",
        "answer": "Tertiary",
    },
    "q9fe31ee25c": {
        "question": "Which Gram-negative bacterium is an oxidase-positive, non-fermenting rod associated with hospital-acquired infections?",
        "answer": "Pseudomonas aeruginosa",
    },
    "qebccf9f8a2": {
        "question": "Which mosquito-borne virus was first identified in Uganda's Zika Forest?",
        "answer": "Zika virus",
    },
    "q6abd5312f9": {
        "question": "Bordetella pertussis is a bacterium. What disease does it cause?",
        "answer": "Whooping cough",
    },
    "qf3ebf49d64": {
        "question": "What experimental study design randomly assigns participants to intervention and control groups?",
        "answer": "Randomized controlled trial",
    },
    "q6331660f6d": {
        "question": "Which epidemiologist is often called the father of modern epidemiology for his cholera investigations?",
        "answer": "John Snow",
    },
    "qa01de8d4e9": {
        "question": "Unlike bacteria, viruses, parasites, and fungi, which domain has no recognized human foodborne pathogens?",
        "answer": "Archaea",
    },
    "q4cadef9077": {
        "question": "Is a 'cyclical bimodal source' one of the standard epidemic curve patterns?",
        "answer": "No",
    },
    "qf3c813066c": {
        "question": "Does storing perishable food at room temperature help prevent foodborne illness?",
        "answer": "No",
    },
    "qe8044d2eef": {
        "question": "Is retrospective data collection typical of a clinical trial, which assigns an intervention and follows outcomes forward?",
        "answer": "No",
    },
    "q16b38586d0": {
        "question": "Is immediately declaring a national emergency a standard step of an outbreak investigation?",
        "answer": "No",
    },
    "qbdbfcd7dca": {
        "question": "Kissing can spread mononucleosis through direct contact. Is that direct or indirect transmission?",
        "answer": "Direct transmission",
    },
    "q02b3977657": {
        "question": "Does showing that vaccination prevents infection in an inoculated animal count as one of Koch's postulates?",
        "answer": "No",
    },
    "q0fcde27b27": {
        "question": "In hypothesis testing, failing to reject a false null hypothesis is which type of error?",
        "answer": "Type II error",
    },
    "q5a006f3f5e": {
        "question": "Vaccination before exposure is an example of which level of prevention?",
        "answer": "Primary",
    },
}

# These source items depend on an unstated case-definition scheme, a missing
# outbreak time series, or an answer-key-specific interpretation. Since the
# game does not show the original choices or source material, there is no
# reliable way to make one answer uniquely correct from the prompt alone.
UNANSWERABLE_QUESTION_IDS = {
    "q22a953e572",  # nonstandard "procedure bias" label; not enough to identify it uniquely
    "q70d4013f61",  # case classification depends on an unstated outbreak definition
    "q590af6678a",  # similar studies could support consistency as well as analogy
    "qc5d2ebd818",  # no case-onset curve or exposure interval is provided
    "q951da9258a",  # trails to promote activity may be primary or primordial prevention
    "q9b59309bbd",  # overlapping study groups do not uniquely identify a bias category
    "qed7f78d10c",  # case status cannot be determined without the study's case definition
    "q70bd8996ea",  # suspected/probable status depends on an unstated case definition
    "qab158e7623",  # probable-case criteria vary and are not supplied in the prompt
    "q067106efd9",  # symptom criteria alone do not establish a probable-case classification
    "q874b8df9fd",  # the required variant/location answer choices are not shown
    "q2202756072",  # asks which match is incorrect but gives no disease-agent pairs
    "q7a76c30687",  # answer key says "all of these reasons" without showing choices
    "q62afcd6dc9",  # asks for an incorrect vaccine/platform pairing without options
}

# Keep the clearest prompt in repetitive definition clusters. Applied examples
# and questions that test a genuinely different distinction remain available.
DUPLICATE_QUESTION_IDS = {
    "q540f46c2e7", "q276b5492e4", "q9f685b4fed",  # specificity
    "qd950e20073",  # healthcare-associated infection
    "qb8f3248c67", "qa780ece3cb", "q151ef1be6d", "q1453ff420c",  # quarantine
    "q32b968949c",  # virulence
    "q76bdb18ee1",  # necessary cause
    "qa167364a0c", "q57bf17742c", "qe1011a0537",  # line listing
    "q2e08a848b4", "q4665e0df46",  # etiology
    "q79205fd69f", "q06a77a963e", "q8df9aeff14", "qd10f851e64",  # pathogenicity
    "q0dfae9e144",  # fulminant
    "qe97bb6bc1d",  # Mary Mallon
    "q2021b56941", "q8a41f1c214", "q6fa6296faa", "q8a41f1c214",  # choropleth maps
    "q74371aca24",  # SNP abbreviation
    "q4879bc742b",  # R0
    "qc6e2901adb",  # Bradford Hill
    "q62ac4443ef",  # isolation
    "qc7d3f6ff0f",  # Hawthorne effect
    "qd115872ba3",  # rinderpest
    "qd65370e815", "q0bb1ed6901", "qed5574b57a",  # sensitivity
    "q088f3d309a",  # propagated epidemic curve
    "q9eab89a9fd",  # herd-immunity threshold
    "q013fb13735",  # iatrogenic illness
    "q7fe4f9f781",  # convalescent carrier
    "q9a5b2f9923",  # Type I error
    "q1483773170",  # James Lind
    "q81c1cfa4f1",  # fomite
    "qd237f0cd1c", "q5fd95b8c48",  # cross-sectional study definition
    "qff6775b602",  # zoonosis
}

# These source items require arithmetic or recalling a numeric formula rather
# than identifying an epidemiology concept, so they are omitted from the typed-answer bank.
MATH_QUESTION_IDS = {
    "q88f0787af3",  # calculate person-time from a follow-up diagram
    "qb4fa38b19e",  # DALY formula calculation
    "qfb3b38a2d0",  # numeric area-under-the-curve value
    "qffd3891e02",  # relative-risk formula component
    "q647bfb4b25",  # herd-immunity-threshold formula
    "qe15a893904",  # calculate threshold from R0
    "qdb65ea2035",  # threshold definition includes its formula
    "q75788668c3",  # numeric relative-risk interpretation
    "q7844aed27b",  # numeric significance-level comparison
    "q72482b3fef",  # statistical-power formula
}

# These labels make the existing topic groups browsable at a useful subcategory level.
SUBTOPICS = {
    "epi-basics": [("Rates & measures", r"rate|risk|incidence|prevalence|morbidity|mortality|attack rate|case fatality|relative risk|odds ratio"), ("Frequency & patterns", r"endemic|epidemic|pandemic|sporadic|hyperendemic|holoendemic|outbreak")],
    "history-people": [("Pioneers", r"snow|nightingale|koch|semmelweis|jenner|omran|hippocrates|physician|scientist|who was|who developed|who proposed"), ("Discoveries & milestones", r"discover|history|first|introduced|developed|proposed|cholera|vaccine")],
    "famous-outbreaks": [("Outbreak investigations", r"outbreak|epidemic|restaurant|cruise|contaminat|investigat|illness|disease|cases")],
    "study-design": [("Observational designs", r"cohort|case.control|cross.sectional|ecological|observational|retrospective|prospective"), ("Trials & interventions", r"random|clinical trial|placebo|intervention|experimental|control group|treatment"), ("Sampling & study quality", r"sample|sampling|blinding|randomization|validity|reliability|power|bias")],
    "bias-confounding": [("Selection & information bias", r"selection bias|recall bias|misclassification|measurement bias|observer bias|response bias|information bias|nonresponse"), ("Confounding & effect modification", r"confound|effect modification|interaction|strat|adjust|third variable")],
    "causation": [("Bradford Hill criteria", r"bradford hill|temporality|consistency|strength of association|biological gradient|dose.response|plausibility|coherence|specificity|analogy|experiment"), ("Koch & Evans postulates", r"koch|evans|postulate|microorganism|pathogen"), ("Causal reasoning", r"caus|sufficient cause|component cause|causal pie|necessary cause")],
    "surveillance": [("Surveillance methods", r"active surveillance|passive surveillance|sentinel|syndromic|medical surveillance|surveillance system"), ("Reporting & monitoring", r"report|notifiable|notification|monitor|case finding|data collection|health department")],
    "outbreak-investigation": [("Case definitions & steps", r"case definition|verify|hypothesis|investigation|line list|control measure|identify cases|steps"), ("Epidemic curves", r"epidemic curve|epi curve|incubation period|propagated|point.source|continuous common.source|wave"), ("Exposure & source finding", r"exposure|food|meal|attack rate|relative risk|odds ratio|vehicle|source|case.control")],
    "transmission": [("Chain of infection", r"chain of infection|reservoir|portal of entry|portal of exit|susceptible host|infectious agent|mode of transmission"), ("Transmission routes", r"airborne|droplet|contact|fecal.oral|vehicle|vector|vertical|transmission|spread")],
    "prevention-natural-history": [("Prevention levels", r"primordial|primary prevention|secondary prevention|tertiary|quaternary|screening"), ("Natural history", r"incubation|latent|clinical|subclinical|stage|natural history|prodromal|recovery"), ("Control & eradication", r"control|eliminat|eradication|quarantine|isolation|mitigation|intervention|prevention")],
    "immunity-vaccines": [("Immune response", r"antibod|antigen|immune|immunity|immunization|immunoglobulin|cell.mediated|herd immunity"), ("Vaccines & trials", r"vaccin|efficacy|effectiveness|attenuat|toxoid|adjuvant|coverage|herd")],
    "pathogens-diseases": [("Pathogens & transmission", r"bacter|virus|fung|parasite|protozo|helminth|pathogen|microorganism|infectious"), ("Disease characteristics", r"disease|symptom|clinical|infection|incubation|illness|syndrome")],
    "foodborne-waterborne": [("Food safety & prevention", r"cook|temperature|pasteur|food safety|food handling|refrigerat|contaminat|water treatment"), ("Foodborne & waterborne outbreaks", r"foodborne|waterborne|restaurant|meal|food|water|salmonella|e. coli|norovirus|campylobacter|listeria")],
    "lab-methods": [("Diagnostic tests", r"sensitiv|specificity|predictive value|false positive|false negative|diagnos|screen|test"), ("Laboratory methods & genetics", r"pcr|rt.pcr|culture|sequenc|genom|antigen|antibody|pfge|gel|laboratory|lab method")],
    "organizations-policy": [("Public health organizations", r"cdc|who|world health|health department|agency|organization|fda|usda|nih|epa"), ("Policy & reporting", r"policy|law|regulat|report|notifiable|mandat|guideline|jurisdiction")],
    "data-display": [("Graphs & epidemic curves", r"graph|chart|histogram|bar|line graph|scatter|epidemic curve|epi curve|axis|plot"), ("Maps & spatial data", r"map|choropleth|spatial|geographic|location|region|cluster")],
    "stats-concepts": [("Hypothesis tests & p-values", r"p.value|hypothesis|null|chi.square|t.test|test statistic|significant|alpha|type i|type ii"), ("Probability & distributions", r"probability|distribution|normal|binomial|variance|standard deviation|z.score|percentile"), ("Confidence intervals & estimates", r"confidence interval|margin of error|estimate|precision|interval")],
    "chronic-environmental-injury": [("Chronic & environmental disease", r"chronic|environment|exposure|toxic|pollut|cancer|lead|asbestos|smoke"), ("Injury & safety", r"injur|accident|safety|violence|trauma|poison")],
}

def subtopic(q):
    haystack = " ".join(str(q.get(key, "")) for key in ("question", "answer", "explanation"))
    for label, pattern in SUBTOPICS.get(q["topic"], []):
        if re.search(pattern, haystack, re.I):
            return label
    return "Other concepts"

def answer_word_count(answer):
    """Count words in one accepted answer, treating hyphenated terms as one."""
    return len(re.findall(r"\b[\w]+(?:['’\-][\w]+)*\b", answer, re.UNICODE))

def has_short_answers(q):
    # ProtoBowl's typed-answer format works best with short, buzzable responses.
    # Answers separated by | are accepted alternatives; every alternative must
    # fit the four-word limit.
    alternatives = [part.strip() for part in str(q.get("answer", "")).split("|")]
    return bool(alternatives) and all(part and answer_word_count(part) <= 4 for part in alternatives)

def has_missing_choices(question, answer):
    """Catch answer keys or stems that only make sense with hidden options."""
    question = str(question)
    answer = str(answer)
    return bool(
        re.search(r"\b(?:all|none) of (?:these|the above|the following)\b", answer, re.I)
        or re.search(
            r"\b(which|what)\b.*\b(?:correctly|incorrectly)\s+(?:matched|paired)\b",
            question,
            re.I,
        )
    )

out = []
unanswerable_count = 0
long_answer_count = 0
duplicate_count = 0
binary_count = 0
missing_choices_count = 0
for q in QUESTIONS:
    if q["id"] in MATH_QUESTION_IDS:
        continue
    if q["id"] in UNANSWERABLE_QUESTION_IDS:
        unanswerable_count += 1
        continue
    if q["id"] in DUPLICATE_QUESTION_IDS:
        duplicate_count += 1
        continue
    q = {**q, **QUESTION_EDITS.get(q["id"], {})}
    if q.get("type") == "tf" or str(q.get("answer", "")).strip().lower() in {"true", "false", "yes", "no"}:
        binary_count += 1
        continue
    if has_missing_choices(q["question"], q["answer"]):
        missing_choices_count += 1
        continue
    if not has_short_answers(q):
        long_answer_count += 1
        continue
    topic = q["topic"]
    category = TOPICS.get(topic, topic)
    child = subtopic(q)
    out.append({
        "qid": q["id"], "type": "qb", "category": f"{category} / {child}",
        "difficulty": str(q.get("difficulty", 1)), "question": q["question"],
        "answer": q["answer"], "tournament": q.get("source", "Disease Detectives question bank"),
        "year": "2026", "round": category, "num": q["id"],
        "source_type": q.get("type", "short")
    })

curated_count = 0
for item in CURATED_QUESTIONS:
    qid, category, question, answer = item[:4]
    difficulty = str(item[4]) if len(item) > 4 else "2"
    if has_missing_choices(question, answer):
        missing_choices_count += 1
        continue
    q = {"answer": answer}
    if not has_short_answers(q):
        continue
    out.append({
        "qid": qid, "type": "qb", "category": category,
        "difficulty": difficulty, "question": question, "answer": answer,
        "tournament": "Original DD practice question", "year": "2026",
        "round": category.split(" / ", 1)[0], "num": qid,
        "source_type": "custom"
    })
    curated_count += 1

data_dir = ROOT / "data"
data_dir.mkdir(exist_ok=True)
(data_dir / "dd-questions.jsonl").write_text("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in out))
static_dir = ROOT / "client/static"
script = "var QUESTION_DB = {dd: [" + ",".join(json.dumps(q, ensure_ascii=False) for q in out) + "]};\n"
(static_dir / "dd-questions.js").write_text(script)
print(f"Prepared {len(out)} DD questions, including {curated_count} original prompts; excluded {unanswerable_count} unanswerable prompts, {missing_choices_count} prompts that depend on hidden choices, {duplicate_count} repetitive prompts, {binary_count} true/false or yes/no prompts, and {long_answer_count} with answers over four words, across {len({q['category'] for q in out})} category/subcategory choices.")
