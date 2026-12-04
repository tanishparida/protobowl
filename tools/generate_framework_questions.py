#!/usr/bin/env python3
"""Create focused, typed-answer prompts for recurring DD vocabulary and frameworks."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "focused-dd-questions.json"
questions = []


def add(group, stem, answer, level=2):
    """Append a short-answer question to a category/subcategory."""
    questions.append([f"focus-{len(questions)+1:04d}", group, stem, answer, str(level)])


BIAS = "Bias & confounding / Selection & information bias"
BIAS_ITEMS = [
    ("Actor-observer bias", "Attributing another person's behavior to personality while explaining one's own behavior by circumstances", "An evaluator calls a participant careless but explains their own identical mistake as a result of confusing instructions"),
    ("Agreement bias", "A tendency to agree with survey statements regardless of their content", "A yes-or-no survey respondent marks yes for nearly every statement, including contradictory ones"),
    ("Allocation bias", "Systematic differences in assigning participants to intervention groups", "Clinicians who know prognosis steer healthier patients into the new-treatment arm before assignment"),
    ("Anchoring bias", "Giving too much weight to the first information received", "An investigator keeps interpreting later evidence around the first suspected food source"),
    ("Attrition bias", "Distortion caused when loss to follow-up differs between study groups", "Participants with severe side effects leave the treatment group more often than the comparison group"),
    ("Availability bias", "Judging likelihood by how easily examples come to mind", "After seeing a dramatic news story, a clinician overestimates how common that rare infection is"),
    ("Cognitive bias", "A systematic shortcut in thinking that can distort judgment", "An investigator relies on an intuitive first impression instead of weighing all available evidence"),
    ("Baader-Meinhof illusion", "The sense that a recently learned concept suddenly appears everywhere", "After learning a new disease name, a student feels that every news story now mentions it"),
    ("Base-rate fallacy", "Ignoring how common a condition is when interpreting a test result", "A student treats a positive screening result as proof of disease even though the disease is very rare"),
    ("Berkson's bias", "Selection distortion from using hospital patients as controls when admission relates to exposure and disease", "A hospital case-control study uses controls admitted for illnesses associated with the suspected exposure"),
    ("Channeling bias", "Treatment groups differ because clinicians direct patients by prognosis or severity", "Sicker patients are preferentially given the newer drug, making the drug group appear to fare worse"),
    ("Chronology bias", "A comparison is distorted because historical controls come from a different time period", "A new program is compared with last decade's patients despite major changes in diagnosis and care"),
    ("Collider bias", "Bias created by conditioning on a factor caused by both exposure and outcome", "Researchers restrict analysis to hospitalized people when both the exposure and disease can cause admission"),
    ("Confirmation bias", "Seeking evidence that supports a belief while discounting conflicting evidence", "An outbreak investigator interviews only people who ate at the restaurant already suspected"),
    ("Courtesy bias", "Withholding criticism or negative feedback to avoid offending the interviewer", "Patients tell a familiar clinician that the clinic was helpful despite serious problems"),
    ("Demand-characteristics bias", "Participants change answers or behavior after guessing the study's purpose", "Volunteers report fewer snacks after realizing the study is testing a healthy-eating message"),
    ("Detection bias", "Outcome ascertainment differs between comparison groups", "One exposure group receives frequent scans, so more small tumors are found there"),
    ("Differential misclassification", "Classification errors occur at different rates across comparison groups", "Cases receive detailed exposure interviews while controls receive a brief questionnaire"),
    ("Dredging", "Repeatedly searching data for a significant result and selectively highlighting it", "A researcher tests dozens of outcomes and publishes only the one with a small p-value"),
    ("Ecological fallacy", "Applying a group-level association to individual people", "A county with high soda sales has high diabetes rates, so an analyst assumes soda drinkers are the affected individuals"),
    ("Exclusion bias", "Systematic error from leaving eligible members of a population out of a study", "A workplace health survey omits night-shift workers, whose exposures differ from day workers"),
    ("Extreme-response bias", "A tendency to choose the most extreme response options", "A survey participant repeatedly selects the strongest agreement or disagreement choice"),
    ("Framing effect", "A decision changes because equivalent information is worded or presented differently", "Vaccine uptake differs when the same outcome is described as lives saved versus deaths prevented"),
    ("Golem effect", "Lower expectations contribute to poorer performance", "A supervisor expects a trainee to struggle and gives them less challenging practice, after which their performance declines"),
    ("Halo effect", "One positive impression influences judgments about unrelated traits", "A reviewer rates every part of a clinician's work highly because the clinician is charismatic"),
    ("Hawthorne effect", "People alter behavior because they know they are being observed", "Workers wash their hands more often during a visible observation week than usual"),
    ("Healthy-user bias", "Health-conscious volunteers differ from people who do not enroll", "People who choose a nutrition study exercise more and smoke less than nonparticipants"),
    ("Healthy-worker effect", "Employed people are healthier on average than the general population", "A factory workforce has lower overall mortality than the public, partly because seriously ill people are less likely to be employed"),
    ("Immortal-time bias", "A period during which an outcome cannot occur is incorrectly credited to a treatment", "To enter the treated group, patients must survive until a later prescription date, inflating apparent survival"),
    ("Information bias", "Systematic error in measuring exposure, outcome, or other study information", "Cases and controls provide inaccurate exposure histories because interviews are conducted inconsistently"),
    ("Interviewer bias", "An interviewer probes one group more thoroughly than another", "An interviewer asks disease cases many follow-up questions about pesticides but does not probe controls"),
    ("John Henry effect", "A comparison group changes behavior to compensate for being a control", "Students in the untreated classroom study harder after learning another class received a tutoring program"),
    ("Lead-time bias", "Earlier diagnosis lengthens measured survival without delaying death", "Screen-detected patients appear to survive longer from diagnosis even though they die at the same age"),
    ("Length-time bias", "Screening preferentially detects slower-progressing cases", "A screening program finds many indolent tumors but misses fast-growing tumors that arise between screens"),
    ("Media bias", "Uneven news coverage changes what events or cases are noticed or reported", "A heavily publicized cluster is reported more often than an equally large cluster elsewhere"),
    ("Mediator", "A variable on the causal pathway from exposure to outcome", "A chemical exposure raises blood pressure, which then contributes to stroke; blood pressure is the pathway variable"),
    ("Mimicry bias", "An apparent exposure-disease link is suspected because another factor produces a similar disease pattern", "A cluster resembles a known exposure-related illness, leading investigators to attribute it to that exposure before evidence is collected"),
    ("Misclassification", "Assigning a person or event to the wrong exposure or outcome category", "A registry labels some uninfected people as cases and some infected people as non-cases"),
    ("Neyman bias", "Prevalence-incidence selection bias caused by missing people who died, recovered, or were missed before sampling", "A study of current cases excludes rapidly fatal cases, distorting the exposure-disease association"),
    ("Nondifferential misclassification", "Classification error occurs at similar rates in the groups being compared", "Exposure histories are imprecise to the same degree for cases and controls"),
    ("Nonresponse bias", "Survey respondents differ systematically from people who do not respond", "People with the most severe symptoms are least likely to return the follow-up questionnaire"),
    ("Observation bias", "The act of observing changes the behavior or measurement being recorded", "Food handlers alter their routines while an inspector is visibly watching"),
    ("Observer bias", "An observer's expectations influence how observations are recorded or interpreted", "A reviewer who expects a treatment to work rates ambiguous symptoms as improved more often in that group"),
    ("Omission bias", "A preference for inaction makes harmful omissions seem safer than comparable actions", "A decision-maker gives more weight to vaccine side effects than to illness caused by choosing no vaccination"),
    ("Panel effect", "Repeated interviews or measurements change responses through fatigue or practice", "Participants give less careful answers after completing the same long survey every week"),
    ("Performance bias", "Groups receive different care or attention beyond the intervention being studied", "Knowing the assignment, staff provide more supportive visits to the new-treatment group"),
    ("Pygmalion effect", "Higher expectations contribute to improved performance", "A mentor expects a trainee to excel and offers extra coaching, followed by better results"),
    ("Question-order bias", "Earlier survey questions influence answers to later questions", "Asking about a frightening outbreak before asking about risk makes respondents rate their symptoms as more severe"),
    ("Publication bias", "Studies with certain results are more likely to be published", "Small studies with positive findings appear in journals while similar null studies remain unseen"),
    ("Researcher bias", "An investigator's expectations influence study design, data collection, or interpretation", "A researcher records ambiguous outcomes more favorably after learning which group received the intervention"),
    ("Response bias", "Self-reported answers differ systematically from the truth", "Participants understate alcohol use on a health questionnaire"),
    ("Sampling bias", "The method of selecting a sample makes it unrepresentative of the target population", "A poll recruits only people who call a radio station, then claims to represent all residents"),
    ("Selection bias", "Systematic error caused by how people enter, remain in, or are selected for a study", "People with both the exposure and illness are more likely to enroll than other eligible residents"),
    ("Social-desirability bias", "Respondents give answers they think will be viewed favorably", "Students report more exercise than they actually do because they think the researcher approves"),
    ("Survivorship bias", "Conclusions are drawn from those who remain visible while failures are overlooked", "A review of successful startups ignores companies that closed before the survey"),
    ("Transfer bias", "Unequal loss to follow-up makes the remaining study groups no longer comparable", "More high-risk patients leave one cohort, so its remaining participants appear healthier"),
    ("Undercoverage bias", "A sampling frame misses part of the target population", "An online-only survey excludes residents without reliable internet access"),
    ("Volunteer bias", "People who choose to participate differ from those who do not", "People especially concerned about air pollution are more likely to join an exposure study"),
    ("Simpson's paradox", "A trend reverses or disappears after data from subgroups are combined", "A treatment looks better in each hospital separately but worse overall because patient severity differs by hospital"),
    ("Confounding", "A third factor related to both exposure and outcome distorts their association", "Coffee drinking appears linked to lung cancer because smoking is more common among coffee drinkers"),
    ("Confounder", "A third variable associated with exposure and outcome that is not on the causal pathway", "Age is related to both a medication's use and heart disease but is not caused by the medication"),
    ("Recall bias", "Cases and controls remember or report past exposures differently", "People with food poisoning search their memories for a meal more intensely than healthy controls"),
    ("Surveillance bias", "More intensive monitoring in one group finds more cases even when true risk is similar", "One neighborhood receives extra screening, so its recorded disease rate rises relative to nearby areas"),
    ("Reporting bias", "Study participants selectively reveal or suppress information", "A respondent omits medication use that they think will be criticized"),
    ("Late-look bias", "People with rapidly severe disease are less likely to survive long enough to be enrolled", "A study of patients seen weeks after onset misses the sickest people who died earlier"),
    ("Effect modification", "The exposure-outcome association truly differs across levels of a third factor", "A vaccine provides stronger protection in children than adults, so results are reported by age group"),
]
for term, definition, scenario in BIAS_ITEMS:
    add(BIAS, f"Which bias or effect describes this pattern: {definition.lower()}?", term)
    add(BIAS, f"{scenario}. What bias or effect does this illustrate?", term, 3)

# This grid term is commonly taught as a synonym of frequency illusion.
add(BIAS, "What is the name for the feeling that a newly learned word suddenly appears everywhere?", "Baader-Meinhof bias|Frequency illusion")
add(BIAS, "After studying one pathogen, a student starts noticing its name in unrelated news stories and thinks it has suddenly become common. What is this effect?", "Baader-Meinhof bias|Frequency illusion", 3)
add("Bias & confounding / Confounding & effect modification", "When two exposures combine to produce a larger biological effect than either alone, what is that interaction called?", "Synergistic effect")
add("Bias & confounding / Confounding & effect modification", "A chemical's effect becomes stronger when a second substance is present. What kind of combined effect is this?", "Synergistic effect", 3)


SURV = "Surveillance / Surveillance methods"
SURV_ITEMS = [
    ("Active surveillance", "A health department repeatedly contacts clinics to ask whether they saw new cases", "Active surveillance"),
    ("Passive surveillance", "Clinicians and laboratories submit routine case reports without being prompted", "Passive surveillance"),
    ("Sentinel surveillance", "A small set of selected clinics reports cases to track trends in a wider area", "Sentinel surveillance"),
    ("Syndromic surveillance", "Emergency-department symptom data are monitored before diagnoses are confirmed", "Syndromic surveillance"),
    ("Medical surveillance", "A nurse monitors exposed workers for early signs of illness", "Medical surveillance"),
    ("Laboratory-based surveillance", "A public-health program tracks infections reported by diagnostic laboratories", "Laboratory-based surveillance"),
    ("Case-based surveillance", "A reporting system records detailed information on each individual case", "Case-based surveillance"),
    ("Event-based surveillance", "Unstructured reports, rumors, or media signals are screened for possible health threats", "Event-based surveillance"),
    ("Risk-factor surveillance", "Repeated surveys track behaviors such as smoking or physical inactivity", "Risk-factor surveillance"),
    ("Zero reporting", "Each reporting site submits a report even when it has no cases", "Zero reporting"),
    ("Notifiable disease", "A condition that providers are legally required to report to public health", "Notifiable disease"),
    ("Reportable disease", "A condition that must be reported under a jurisdiction's rules", "Reportable disease"),
    ("Antibiogram", "A summary of local pathogen susceptibility results used to track resistance", "Antibiogram"),
]
for answer, clue, _ in SURV_ITEMS:
    add(SURV, f"What surveillance approach is described? {clue}.", answer)
    add(SURV, f"A health agency uses this approach: {clue[0].lower()+clue[1:]}. Name the approach.", answer, 3)

SURVEILLANCE_ANALYSIS = [
    ("Case definition", "Before counting cases, investigators define the clinical and time-place-person criteria that qualify someone"),
    ("Data collection", "Clinics and laboratories submit the agreed case information to the health department"),
    ("Data cleaning", "Analysts resolve duplicate records, missing dates, and inconsistent codes before summarizing reports"),
    ("Person-place-time analysis", "Investigators describe who is affected, where cases live, and when illness began"),
    ("Incidence rate", "To compare populations of different sizes, an analyst divides new cases by the population at risk"),
    ("Denominator", "A rate cannot be interpreted without knowing the population that could have become a case"),
    ("Baseline comparison", "Current reports are compared with the usual number expected for the same season and place"),
    ("Epidemic curve", "Cases are plotted by date of onset to examine outbreak timing and pattern"),
    ("Spot map", "A map marks each case location to reveal geographic clustering"),
    ("Stratified analysis", "An overall rate is separated by age group to see whether risks differ"),
    ("Reporting completeness", "Analysts check whether required fields or reporting sites are missing records"),
    ("Timeliness", "A surveillance program evaluates how quickly reports arrive after illness begins"),
    ("Sensitivity", "A system is assessed by what proportion of all true cases it detects"),
    ("Positive predictive value", "A system is assessed by what proportion of its reported alerts are true cases"),
    ("Data dissemination", "A health department shares interpreted findings with clinicians and decision-makers"),
    ("Public health action", "Surveillance findings are used to guide control measures and prevent further illness"),
    ("System evaluation", "Managers assess whether a reporting system is useful, timely, and acceptable"),
]
for answer, clue in SURVEILLANCE_ANALYSIS:
    add("Surveillance / Reporting & monitoring", f"Which surveillance analysis step or measure is described? {clue}.", answer)
    add("Surveillance / Reporting & monitoring", f"In a surveillance review, an analyst does this: {clue[0].lower()+clue[1:]}. Name the step or measure.", answer, 3)


HILL = "Causation (Hill, Koch, Evans) / Bradford Hill criteria"
HILL_ITEMS = [
    ("Strength", "A much higher disease risk among exposed people than unexposed people"),
    ("Consistency", "The same exposure-disease association appears in independent studies and populations"),
    ("Specificity", "One particular exposure is linked to one particular outcome"),
    ("Temporality", "Exposure occurs before the outcome develops"),
    ("Biological gradient", "Disease risk rises as exposure dose or duration increases"),
    ("Plausibility", "A proposed causal link fits a credible biological mechanism"),
    ("Coherence", "The causal explanation fits established biology and the broader disease evidence"),
    ("Experiment", "Changing or removing an exposure changes disease occurrence"),
    ("Analogy", "A known similar causal relationship supports the proposed relationship"),
]
for answer, clue in HILL_ITEMS:
    add(HILL, f"Which Bradford Hill criterion is illustrated when {clue[0].lower()+clue[1:]}?", answer)
    add(HILL, f"Investigators observe that {clue[0].lower()+clue[1:]}. Which Bradford Hill criterion does this support?", answer, 3)


KOCH = "Causation (Hill, Koch, Evans) / Koch & Evans postulates"
KOCH_ITEMS = [
    ("Presence in cases", "The suspected microorganism is found in people with the disease but not healthy controls"),
    ("Pure culture", "The suspected agent is isolated from a case and grown separately from other organisms"),
    ("Reproduction of disease", "A cultured agent causes the same illness when introduced into a susceptible host"),
    ("Re-isolation", "The same agent is recovered again from the newly infected experimental host"),
]
for answer, clue in KOCH_ITEMS:
    add(KOCH, f"Which Koch postulate is represented when {clue[0].lower()+clue[1:]}?", answer)
    add(KOCH, f"An investigator finds that {clue[0].lower()+clue[1:]}. Name the postulate being tested.", answer, 3)
KOCH_LIMITS = [
    ("Asymptomatic carriers", "A pathogen is also found in healthy people who carry it without symptoms"),
    ("Unculturable pathogens", "A suspected pathogen cannot be grown in a pure laboratory culture"),
    ("Host specificity", "A human pathogen does not produce the same disease in available animal models"),
    ("Ethical constraints", "Deliberately exposing a person to a dangerous pathogen would be unethical"),
    ("Polymicrobial disease", "Several microorganisms together contribute to an illness, so one agent alone is insufficient"),
    ("Viral culture requirements", "A virus must replicate inside living cells rather than on ordinary artificial media"),
]
for answer, clue in KOCH_LIMITS:
    add(KOCH, f"Which limitation of Koch's postulates is described? {clue}.", answer)
    add(KOCH, f"Why might Koch's postulates fail here? {clue}.", answer, 3)


EVANS = "Causation (Hill, Koch, Evans) / Koch & Evans postulates"
EVANS_ITEMS = [
    ("Prevalence comparison", "Disease is more prevalent among people exposed to the suspected cause"),
    ("Case-control exposure", "The suspected exposure is more common in cases than controls after other risks are held constant"),
    ("Prospective incidence", "New disease occurs more often in exposed people followed over time"),
    ("Incubation timing", "Disease follows exposure after a biologically reasonable incubation interval"),
    ("Host-response spectrum", "Responses after exposure range along a biological gradient from mild to severe"),
    ("Measurable host response", "A measurable antibody or other host response appears or increases after exposure"),
    ("Experimental reproduction", "Appropriately exposed experimental subjects develop disease more often than controls"),
    ("Cause elimination", "Removing the suspected cause is followed by reduced disease incidence"),
    ("Response modification", "Preventing or modifying the host response reduces disease expression"),
    ("Biological coherence", "The complete evidence makes biological and epidemiological sense"),
]
for answer, clue in EVANS_ITEMS:
    add(EVANS, f"Which Evans postulate is illustrated when {clue[0].lower()+clue[1:]}?", answer)
    add(EVANS, f"A causal investigation finds that {clue[0].lower()+clue[1:]}. Name the Evans criterion.", answer, 3)


NATURAL = "Prevention & natural history / Natural history"
NATURAL_ITEMS = [
    ("Stage of susceptibility", "A person is at risk but the disease process has not begun"),
    ("Subclinical stage", "Disease has begun biologically, but signs and symptoms are not yet apparent"),
    ("Incubation period", "For an infectious disease, time from infection to first symptoms"),
    ("Latent period", "For a chronic disease, time between exposure and detectable disease"),
    ("Prodromal period", "Early, vague symptoms appear before the characteristic illness"),
    ("Clinical stage", "Characteristic signs and symptoms make the disease recognizable"),
    ("Fastigium", "The illness reaches its peak severity"),
    ("Decline stage", "Signs and symptoms begin to lessen after the peak"),
    ("Convalescence", "The patient gradually recovers after the acute illness"),
    ("Sequela", "A lasting condition remains after the original disease resolves"),
    ("Period of communicability", "An infected person is able to transmit the agent to others"),
    ("Serial interval", "Time between symptom onset in a primary case and its secondary case"),
]
for answer, clue in NATURAL_ITEMS:
    add(NATURAL, f"Which stage or interval of disease is described? {clue}.", answer)
    add(NATURAL, f"A patient or investigator observes this: {clue[0].lower()+clue[1:]}. Name the stage or interval.", answer, 3)


OUTBREAK = "Outbreak investigation / Case definitions & steps"
OUTBREAK_STEPS = [
    ("Prepare for field work", "Investigators arrange supplies, permissions, staffing, and safety before visiting an outbreak site"),
    ("Establish outbreak existence", "Reported cases are compared with the expected baseline to decide whether more illness than usual is occurring"),
    ("Verify diagnosis", "Clinical and laboratory evidence is reviewed to confirm what disease is causing the illnesses"),
    ("Construct case definition", "A standard set of clinical, person, place, and time criteria is written to count cases consistently"),
    ("Find cases systematically", "Clinics and community sources are searched and each case is entered in a line list"),
    ("Person-place-time analysis", "Cases are summarized by characteristics, locations, and onset dates"),
    ("Develop hypotheses", "Interviews and descriptive patterns are used to propose likely sources and transmission routes"),
    ("Evaluate hypotheses", "Exposure frequencies or analytic comparisons are used to assess the suspected source"),
    ("Refine hypotheses", "When initial evidence does not fit, investigators revise the explanation and test it again"),
    ("Evidence reconciliation", "Laboratory results are compared with epidemiologic and environmental findings"),
    ("Implement control measures", "Investigators remove a suspected hazard or otherwise prevent additional exposures"),
    ("Maintain surveillance", "New cases continue to be monitored to judge whether control measures are working"),
    ("Communicate findings", "Investigators share conclusions and recommendations with affected communities and officials"),
]
for answer, clue in OUTBREAK_STEPS:
    add(OUTBREAK, f"Which outbreak investigation step is described? {clue}.", answer)
    add(OUTBREAK, f"During an investigation, the team does this: {clue[0].lower()+clue[1:]}. Name the step.", answer, 3)

CASE_DEFINITIONS = [
    ("Suspected case", "A person meets the clinical and exposure criteria but lacks confirmatory laboratory evidence"),
    ("Probable case", "A person meets clinical criteria and has supporting evidence but lacks definitive confirmation"),
    ("Confirmed case", "A person meets the case criteria and has definitive laboratory confirmation"),
    ("Clinically compatible", "A case classification based on symptoms and signs without laboratory proof"),
    ("Epidemiologically linked", "A case meets the exposure link to another confirmed case or common source"),
    ("Index case", "The first case that comes to the attention of public health authorities"),
    ("Primary case", "The first person who becomes ill in a particular chain of transmission"),
    ("Secondary case", "A person infected by transmission from a primary case"),
    ("Contact tracing", "Finding and following people who were exposed to an infectious case"),
    ("Quarantine", "Restricting movement of exposed people who are not yet ill"),
    ("Isolation", "Separating people who are ill and infectious from others"),
    ("Post-exposure prophylaxis", "A vaccine or medicine given after exposure to prevent disease"),
]
for answer, clue in CASE_DEFINITIONS:
    add("Outbreak investigation / Case definitions & steps", f"Which case or control term is described? {clue}.", answer)
    add("Outbreak investigation / Case definitions & steps", f"An outbreak report uses this term: {clue[0].lower()+clue[1:]}. Name it.", answer, 3)


OUT.write_text(json.dumps(questions, ensure_ascii=False, indent=2) + "\n")
print(f"Wrote {len(questions)} focused questions to {OUT}")
