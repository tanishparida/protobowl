#!/usr/bin/env python3
"""Convert DD Trainer's questions into ProtoBowl's question format."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRAINER = ROOT.parent / "Questionably-Ethical-Astronomy-Tool" / "dd_trainer"
QUESTIONS = json.loads((TRAINER / "data/questions.json").read_text())
BANK = json.loads((TRAINER / "data/bank.js").read_text().removeprefix("window.BANK = ").rstrip(";\n"))
TOPICS = BANK["topics"]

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

out = []
for q in QUESTIONS:
    if not has_short_answers(q):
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

data_dir = ROOT / "data"
data_dir.mkdir(exist_ok=True)
(data_dir / "dd-questions.jsonl").write_text("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in out))
static_dir = ROOT / "client/static"
script = "var QUESTION_DB = {dd: [" + ",".join(json.dumps(q, ensure_ascii=False) for q in out) + "]};\n"
(static_dir / "dd-questions.js").write_text(script)
print(f"Prepared {len(out)} DD questions (removed {len(QUESTIONS) - len(out)} with answers over four words) with {len({q['category'] for q in out})} category/subcategory choices.")
