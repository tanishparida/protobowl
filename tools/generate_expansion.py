#!/usr/bin/env python3
"""Generate a large set of original DD practice questions from test concepts.

The output is deterministic. Numeric items use checked formulas, while the
scenario items turn core test concepts into short-answer applications.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

VENUES = [
    "a school picnic", "a summer camp", "a university dormitory",
    "a nursing home", "a community festival", "a shipboard clinic",
    "a daycare center", "a workplace cafeteria", "a public shelter",
    "a neighborhood clinic",
]
FOODS = [
    "egg salad", "undercooked chicken", "potato salad", "fresh berries",
    "unpasteurized cheese", "ground beef", "cut melon", "raw oysters",
    "reheated rice", "a shared dessert",
]
DISEASES = [
    "norovirus infection", "salmonellosis", "hepatitis A", "measles",
    "influenza", "shigellosis", "gastroenteritis", "a respiratory illness",
    "a skin infection", "a waterborne illness",
]
EXPOSURES = [
    "undercooked poultry", "untreated well water", "shared meals",
    "mosquito bites", "unpasteurized cheese", "contaminated surfaces",
    "close indoor contact", "silica dust", "tick bites",
    "contaminated food",
]
EXPOSURE_DISEASES = [
    "salmonellosis", "giardiasis", "norovirus infection", "West Nile virus infection",
    "listeriosis", "norovirus infection", "influenza", "silicosis",
    "Lyme disease", "foodborne illness",
]
VACCINE_DISEASES = [
    "influenza", "measles", "hepatitis A", "COVID-19", "varicella",
    "pertussis", "rotavirus infection", "meningococcal disease",
    "human papillomavirus infection", "yellow fever",
]
ENTERIC_DISEASES = [
    "norovirus infection", "salmonellosis", "giardiasis", "shigellosis",
    "hepatitis A", "cryptosporidiosis", "campylobacteriosis", "cholera",
    "rotavirus infection", "foodborne illness",
]
RESPIRATORY_DISEASES = [
    "measles", "tuberculosis", "chickenpox", "smallpox", "COVID-19",
    "measles", "tuberculosis", "chickenpox", "smallpox", "COVID-19",
]
DROPLET_DISEASES = [
    "influenza", "pertussis", "mumps", "rubella", "meningococcal disease",
    "influenza", "pertussis", "mumps", "rubella", "meningococcal disease",
]
VECTOR_DISEASES = [
    "West Nile virus infection", "Lyme disease", "malaria", "dengue",
    "Zika virus infection", "West Nile virus infection", "Lyme disease",
    "malaria", "dengue", "Zika virus infection",
]
CONGENITAL_INFECTIONS = [
    "congenital rubella", "congenital syphilis", "cytomegalovirus infection",
    "toxoplasmosis", "HIV infection", "Zika virus infection",
    "congenital varicella", "neonatal herpes", "hepatitis B infection",
    "congenital Chagas disease",
]
SCREENED_DISEASES = [
    "breast cancer", "colorectal cancer", "cervical cancer", "lung cancer",
    "prostate cancer", "hypertension", "tuberculosis", "breast cancer",
    "colorectal cancer", "cervical cancer",
]
COMMUNITIES = [
    "a city", "a rural county", "a school district", "a transit agency",
    "a housing authority", "a regional planning agency", "a local government",
    "a community coalition", "a public housing program", "a neighborhood",
]
CARE_SITES = [
    "a primary-care clinic", "a hospital ward", "an outpatient practice",
    "a nursing home", "an emergency department", "a community clinic",
    "a specialty clinic", "a family-practice office", "a rehabilitation center",
    "a public-health clinic",
]
DOSE_PAIRS = [
    ("silica dust", "silicosis"), ("tobacco smoke", "lung cancer"),
    ("ultraviolet radiation", "skin cancer"), ("lead exposure", "neurodevelopmental harm"),
    ("arsenic in drinking water", "skin lesions"), ("noise exposure", "hearing loss"),
    ("ionizing radiation", "cancer"), ("alcohol consumption", "liver disease"),
    ("air pollution", "cardiovascular disease"), ("pesticide exposure", "neurologic harm"),
]
PERIODS = ["three months", "six months", "one year", "two years", "18 months"]


def custom_numeric_questions():
    """Make 500 arithmetic questions across ten distinct epidemiology measures."""
    questions = []
    for i in range(50):
        venue, food, disease, exposure = (
            VENUES[i % 10], FOODS[(i * 3) % 10], DISEASES[(i * 7) % 10],
            EXPOSURES[i % 10],
        )
        n = 100 + 20 * i
        pct = [5, 10, 15, 20, 25][i % 5]
        cases = n * pct // 100
        period = PERIODS[i % len(PERIODS)]

        questions.append((
            "Epi basics & definitions / Rates & measures",
            f"At {venue}, {cases} of {n} people who ate {food} became ill. What was the attack rate?",
            f"{pct}%", "3",
        ))

        at_risk = 200 + 20 * i
        new_cases = at_risk * pct // 100
        questions.append((
            "Epi basics & definitions / Rates & measures",
            f"A health department follows {at_risk} disease-free residents for {period}; {new_cases} develop {disease}. What is the cumulative incidence?",
            f"{pct}%", "3",
        ))

        population = 500 + 20 * i
        existing = population * pct // 100
        questions.append((
            "Epi basics & definitions / Rates & measures",
            f"On a survey date, {existing} of {population} residents at {venue} have {disease}. What is the point prevalence?",
            f"{pct}%", "3",
        ))

        person_years = (i + 1) * 1000
        incident = 2 + (i % 9)
        incident_cases = incident * (i + 1)
        questions.append((
            "Epi basics & definitions / Rates & measures",
            f"A cohort contributes {person_years:,} person-years and has {incident_cases} new cases of {disease}. What is the incidence rate per 1,000 person-years?",
            f"{incident} per 1000 person-years", "3",
        ))

        cases_total = 100 + 20 * i
        fatality_pct = [5, 10, 15, 20, 25][i % 5]
        deaths = cases_total * fatality_pct // 100
        questions.append((
            "Epi basics & definitions / Rates & measures",
            f"In a hypothetical outbreak of {disease} at {venue}, {deaths} of {cases_total} diagnosed patients die. What is the case-fatality proportion?",
            f"{fatality_pct}%", "3",
        ))

        population = (i + 1) * 100_000
        mortality = 5 * (1 + i % 10)
        deaths = mortality * (i + 1)
        questions.append((
            "Epi basics & definitions / Rates & measures",
            f"A population of {population:,} has {deaths} deaths from {disease} in one year. What is the annual disease-specific mortality rate per 100,000?",
            str(mortality), "3",
        ))

        risk_unexposed = [5, 10, 15, 20, 25][i % 5]
        risk_ratio = 2 + i % 3
        risk_exposed = risk_unexposed * risk_ratio
        n_exposed = 100 + 20 * i
        n_unexposed = 120 + 20 * i
        exposed_cases = n_exposed * risk_exposed // 100
        unexposed_cases = n_unexposed * risk_unexposed // 100
        questions.append((
            "Statistics concepts / Probability & distributions",
            f"At {venue}, {exposed_cases} of {n_exposed} people exposed to {exposure} develop {EXPOSURE_DISEASES[i % 10]}, compared with {unexposed_cases} of {n_unexposed} unexposed people. What is the risk ratio?",
            str(risk_ratio), "3",
        ))

        # Case-control 2x2 table with a known integer cross-product ratio.
        odds_ratio = 2 + i % 8
        control_exposed = 10
        case_unexposed = 20
        control_unexposed = 40
        case_exposed = odds_ratio * 5
        scale = i + 1
        case_exposed *= scale
        case_unexposed *= scale
        control_exposed *= scale
        control_unexposed *= scale
        questions.append((
            "Statistics concepts / Probability & distributions",
            f"In a case-control study of {EXPOSURE_DISEASES[i % 10]} at {venue}, exposed cases={case_exposed}, unexposed cases={case_unexposed}, exposed controls={control_exposed}, and unexposed controls={control_unexposed}. What is the odds ratio, rounded to the nearest whole number?",
            str(round(case_exposed * control_unexposed / (case_unexposed * control_exposed))), "3",
        ))

        unvaccinated_risk = [20, 30, 40, 50, 60][i % 5]
        effectiveness = [50, 60, 70, 80][(i // 5) % 4]
        vaccinated_risk = unvaccinated_risk * (100 - effectiveness) // 100
        trial_size = 1000 + 1000 * i
        unvaccinated_cases = trial_size * unvaccinated_risk // 100
        vaccinated_cases = trial_size * vaccinated_risk // 100
        questions.append((
            "Immunity & vaccines / Vaccines & trials",
            f"In a vaccine study for {VACCINE_DISEASES[i % 10]}, {unvaccinated_cases} of {trial_size} unvaccinated people and {vaccinated_cases} of {trial_size} vaccinated people become ill. What is the estimated vaccine effectiveness?",
            f"{effectiveness}%", "3",
        ))

        # Give the diagnostic-test set balanced examples of all four measures.
        metric = i % 4
        rate = [70, 75, 80, 85, 90][(i // 4) % 5]
        total = 100 + 20 * i
        if metric == 0:
            true_positive = total * rate // 100
            question = f"Among {total} people known to have {disease}, a test correctly identifies {true_positive} as positive. What is its sensitivity?"
            answer = f"{rate}%"
        elif metric == 1:
            true_negative = total * rate // 100
            question = f"Among {total} people known not to have {disease}, a test correctly returns {true_negative} negative results. What is its specificity?"
            answer = f"{rate}%"
        elif metric == 2:
            true_positive = total * rate // 100
            false_positive = total - true_positive
            question = f"A test gives {true_positive} true positives and {false_positive} false positives. What is the positive predictive value?"
            answer = f"{rate}%"
        else:
            true_negative = total * rate // 100
            false_negative = total - true_negative
            question = f"A test gives {true_negative} true negatives and {false_negative} false negatives. What is the negative predictive value?"
            answer = f"{rate}%"
        questions.append(("Lab methods / Diagnostic tests", question, answer, "3"))

    return questions


# Each row supplies two clear, self-contained phrasings of a test concept.
# Ten context combinations per concept create varied application prompts.
CONCEPTS = [
    ("Study design / Observational designs", "Case-control study",
     "At {setting}, investigators enroll people with {disease} and comparison participants without it, then compare their prior exposure to {exposure}. Which design are they using?",
     "Researchers select participants according to whether they have {disease}, then review their prior exposure to {exposure}. Name this study design."),
    ("Study design / Observational designs", "Cohort study",
     "At {setting}, investigators group people by whether they were exposed to {exposure}, then follow them for new {disease} cases. Which design is this?",
     "People with and without exposure to {exposure} are tracked over time to compare their risk of {disease}. What study design is this?"),
    ("Study design / Observational designs", "Cross-sectional study",
     "During one visit at {setting}, researchers measure exposure to {exposure} and current {disease} status. What design is this?",
     "A survey records current exposure to {exposure} and {disease} status at the same time. Name the design."),
    ("Study design / Observational designs", "Ecological study",
     "Researchers compare community-level exposure to {exposure} with community rates of {disease}, without linking records for individuals. Which design is this?",
     "A team relates average exposure to {exposure} with {disease} rates across regions. What study design are they using?"),
    ("Study design / Trials & interventions", "Randomized controlled trial",
     "At {setting}, participants are assigned by chance to receive {intervention} or a comparison condition, and outcomes are compared. What design is this?",
     "Researchers randomly allocate participants to {intervention} or control and then measure new {disease} cases. Name this trial design."),
    ("Study design / Trials & interventions", "Crossover trial",
     "Each participant receives both {crossover_treatment} and a comparison treatment in randomized order, with a washout between periods. What design is this?",
     "Participants switch between {crossover_treatment} and control so each person serves as their own comparison. Name the trial design."),
    ("Study design / Observational designs", "Case series",
     "Clinicians describe the symptoms and outcomes of several {disease} patients at {setting}, without a comparison group. What report type is this?",
     "A paper summarizes a group of patients with {disease} but includes no unaffected comparison participants. What is this called?"),

    ("Bias & confounding / Selection & information bias", "Recall bias",
     "In an investigation at {setting}, people with {disease} remember prior exposure to {exposure} more carefully than people without illness. Which bias can result?",
     "Cases of {disease} report earlier exposure to {exposure} more completely than controls because they have searched their memories more intensely. Name the bias."),
    ("Bias & confounding / Selection & information bias", "Selection bias",
     "At {setting}, cases are recruited from a specialty clinic while comparison participants volunteer from a health fair. What bias could this create?",
     "The way participants with {disease} and controls are chosen makes their prior exposure to {exposure} differ before analysis. Which bias is this?"),
    ("Bias & confounding / Confounding & effect modification", "Confounding",
     "A third factor is associated with both {exposure} and {disease}, distorting their apparent relationship. What problem is present?",
     "An observed link between {exposure} and {disease} weakens after researchers account for a shared risk factor. What was affecting the estimate?"),
    ("Bias & confounding / Selection & information bias", "Interviewer bias",
     "Interviewers at {setting} know who has {disease} and ask those participants more detailed questions about {exposure}. What bias can this introduce?",
     "Because interviewers know participants’ case status, they probe cases more deeply about earlier exposure to {exposure}. Name this bias."),
    ("Bias & confounding / Selection & information bias", "Observer bias",
     "An assessor knows which participants were exposed to {exposure} and rates their symptoms differently. What bias may affect the findings?",
     "Outcome assessors at {setting} know the exposure group and unconsciously score signs of {disease} differently. What bias is this?"),
    ("Bias & confounding / Selection & information bias", "Misclassification bias",
     "Some participants are incorrectly classified as exposed or unexposed to {exposure}, or their {disease} status is recorded incorrectly. What error can result?",
     "A flawed case definition labels some people without {disease} as cases. What type of information error is this?"),
    ("Bias & confounding / Selection & information bias", "Attrition bias",
     "Participants lost during follow-up differ in their risk of {disease} from participants who remain. What bias can this create?",
     "At {setting}, many high-risk participants drop out before outcomes are measured, changing the makeup of the remaining cohort. Name the bias."),
    ("Bias & confounding / Selection & information bias", "Hawthorne effect",
     "Workers at {setting} improve handwashing because they know observers are watching them. What effect does this illustrate?",
     "People at {setting} temporarily change their behavior when they realize their actions are being monitored. What is this called?"),
    ("Bias & confounding / Selection & information bias", "Ecological fallacy",
     "A researcher uses a high neighborhood average exposure to {exposure} to conclude that every resident with {disease} had that exposure. What error is this?",
     "Group-level data show high exposure to {exposure} and high {disease} rates in the same region, so an analyst assumes the same individuals had both. Name the error."),
    ("Bias & confounding / Selection & information bias", "Lead-time bias",
     "Screening moves the date of {screened_disease} diagnosis earlier, making survival after diagnosis look longer without delaying death. What bias is this?",
     "A screening program appears to extend survival for {screened_disease} only because it starts the diagnostic clock sooner. Name this bias."),
    ("Bias & confounding / Selection & information bias", "Length-time bias",
     "A screening program disproportionately finds slowly progressing cases of {screened_disease}, which remain detectable longer. What bias can this cause?",
     "At {setting}, screening is more likely to catch long-duration, slow-growing {screened_disease} cases than rapidly progressing ones. Name this bias."),
    ("Bias & confounding / Selection & information bias", "Healthy worker effect",
     "Employed workers at {workplace} appear healthier than the general population partly because severely ill people are less likely to be employed. What effect is this?",
     "A worker cohort at {workplace} looks unusually healthy compared with all residents because people able to work are selected into it. Name the effect."),

    ("Causation (Hill, Koch, Evans) / Bradford Hill criteria", "Temporality",
     "Records show that people were exposed to {exposure} before the onset of {disease}. Which causal criterion does this establish?",
     "For {disease}, researchers verify that exposure to {exposure} happened before symptoms began. Which Bradford Hill criterion is this?"),
    ("Causation (Hill, Koch, Evans) / Bradford Hill criteria", "Consistency",
     "Independent studies in different populations repeatedly find a similar link between exposure to {exposure} and {disease}. Which causal criterion is supported?",
     "Across several regions, separate teams find a similar association between exposure to {exposure} and {disease}. Which Bradford Hill criterion does this support?"),
    ("Causation (Hill, Koch, Evans) / Bradford Hill criteria", "Biological gradient",
     "People with greater amounts of {dose_exposure} have progressively higher risk of {dose_disease}. Which causal criterion does this illustrate?",
     "As the dose of {dose_exposure} rises, the observed risk of {dose_disease} rises too. Which Bradford Hill criterion is this?"),
    ("Causation (Hill, Koch, Evans) / Bradford Hill criteria", "Plausibility",
     "Laboratory evidence provides a believable biological mechanism linking exposure to {exposure} with {disease}. Which causal criterion is supported?",
     "A proposed exposure to {exposure} has a scientifically credible mechanism for producing {disease}. What Bradford Hill criterion is this?"),
    ("Causation (Hill, Koch, Evans) / Bradford Hill criteria", "Coherence",
     "An explanation linking exposure to {exposure} with {disease} agrees with what is already known about the disease’s biology and natural history. Which criterion is supported?",
     "The proposed explanation that exposure to {exposure} causes {disease} fits the broader evidence. Name the criterion."),
    ("Causation (Hill, Koch, Evans) / Bradford Hill criteria", "Strength of association",
     "People exposed to {exposure} have a much higher rate of {disease} than unexposed people. Which Bradford Hill criterion describes the size of this link?",
     "A large difference in {disease} risk between groups exposed and unexposed to {exposure} supports which causal criterion?"),
    ("Causation (Hill, Koch, Evans) / Bradford Hill criteria", "Specificity",
     "At {setting}, a particular exposure is strongly linked to one distinct outcome, such as {disease}, with few alternative explanations. Which Bradford Hill criterion does this describe?",
     "In {setting}, one specific exposure to {exposure} is linked closely to the outcome {disease}. Which Bradford Hill criterion does this describe?"),

    ("Prevention & natural history / Prevention levels", "Primordial prevention",
     "Leaders in {community} design streets and parks to make active travel routine before sedentary habits become common. Which prevention level is this?",
     "A policy across {community} prevents social and environmental conditions that would create future risk factors. Name the prevention level."),
    ("Prevention & natural history / Prevention levels", "Primary prevention",
     "A community offers vaccination to people before exposure to {vaccine_disease}. Which prevention level is this?",
     "At {setting}, a vaccine is given to prevent {vaccine_disease} before infection begins. Name the prevention level."),
    ("Prevention & natural history / Prevention levels", "Secondary prevention",
     "A clinic screens people without symptoms to detect {screened_disease} early, when treatment works best. Which prevention level is this?",
     "At {setting}, routine screening finds {screened_disease} before patients notice symptoms. Which prevention level is this?"),
    ("Prevention & natural history / Prevention levels", "Tertiary prevention",
     "Rehabilitation helps a patient recover function after complications of {disease}. Which prevention level is this?",
     "Care aims to limit disability after a person has developed {disease}. Name the prevention level."),
    ("Prevention & natural history / Prevention levels", "Quaternary prevention",
     "A clinician at {care_site} avoids unnecessary tests and treatment that could harm a patient with {disease}. Which prevention level is this?",
     "A care team at {care_site} protects patients from overdiagnosis and unnecessary medical intervention for {disease}. What level is this?"),
    ("Prevention & natural history / Natural history", "Incubation period",
     "After acquiring {infectious_disease}, a person has no symptoms for several days before becoming ill. What interval is this?",
     "A person acquires {infectious_disease} at {setting} and develops symptoms later. What is the infection-to-symptom interval called?"),
    ("Prevention & natural history / Natural history", "Latent period",
     "After infection with {infectious_disease}, a person becomes infectious before symptoms begin. What interval from infection to infectiousness is this?",
     "Someone acquires {infectious_disease} at {setting} and later becomes able to transmit it. What is this infection-to-infectiousness interval?"),
    ("Prevention & natural history / Natural history", "Asymptomatic carrier",
     "A person carries and can transmit {infectious_disease} but never develops noticeable symptoms. What are they called?",
     "A person at {setting} has no symptoms but can spread {infectious_disease} to others. What are they called?"),

    ("Surveillance / Surveillance methods", "Active surveillance",
     "A health department contacts clinics directly each week to find new {enteric_disease} cases. What type of surveillance is this?",
     "Investigators actively call hospitals to ask whether they have seen {enteric_disease}. Name this surveillance method."),
    ("Surveillance / Surveillance methods", "Passive surveillance",
     "Clinicians routinely submit required reports of {enteric_disease}, and the health department waits for them. What method is this?",
     "A health agency at {setting} receives {enteric_disease} reports sent by providers without seeking out additional cases. What type of surveillance is this?"),
    ("Surveillance / Surveillance methods", "Sentinel surveillance",
     "A selected group of clinics reports {enteric_disease} each week to track trends. What surveillance approach is this?",
     "To track {enteric_disease}, investigators at {setting} monitor a chosen set of reporting sites rather than every clinic. What method is this?"),
    ("Surveillance / Surveillance methods", "Syndromic surveillance",
     "A system at {setting} tracks emergency visits for fever and cough before laboratory diagnoses of {respiratory_disease} are available. What kind of surveillance is this?",
     "At {setting}, health officials monitor symptom patterns, such as fever with cough, to detect an early signal of {respiratory_disease}. Name this method."),
    ("Outbreak investigation / Case definitions & steps", "Line list",
     "Investigators at {setting} organize each {enteric_disease} patient’s age, onset date, and exposures in one case-by-case table. What tool is this?",
     "At {setting}, a spreadsheet records one row per {enteric_disease} case with symptoms, onset, and possible exposures. What is this investigation tool called?"),
    ("Outbreak investigation / Case definitions & steps", "Case definition",
     "An outbreak team specifies the symptoms, time period, and location that qualify someone as a case of {enteric_disease}. What are they creating?",
     "For {enteric_disease} at {setting}, investigators agree on standard clinical, person, place, and time criteria for counting cases. What is this called?"),
    ("Outbreak investigation / Epidemic curves", "Point-source outbreak",
     "Most {enteric_disease} cases at {setting} begin within one incubation period after a single shared exposure. What outbreak pattern fits?",
     "An epidemic curve for {enteric_disease} at {setting} shows one sharp peak after people encounter the same source at one time. What pattern is this?"),
    ("Outbreak investigation / Epidemic curves", "Propagated epidemic",
     "An epidemic curve for {contagious_disease} shows successive waves separated by about one incubation period as cases infect others. What pattern is this?",
     "Cases of {contagious_disease} at {setting} occur in several generations of peaks because infection spreads from person to person. Name the outbreak pattern."),

    ("Transmission & chain of infection / Transmission routes", "Fomite",
     "Several people at {setting} touch a contaminated door handle and later acquire {enteric_disease}. What is the inanimate object called?",
     "A shared piece of equipment at {setting} carries the agent causing {enteric_disease} from one person to another. What is this object called?"),
    ("Transmission & chain of infection / Chain of infection", "Reservoir",
     "At {setting}, a pathogen persists in a host or environment between human cases of {vector_disease}. What chain-of-infection link is this?",
     "At {setting}, the host or environment where the agent causing {vector_disease} survives between infections is which chain link?"),
    ("Transmission & chain of infection / Transmission routes", "Vector",
     "An arthropod transfers the agent causing {vector_disease} from one host to another at {setting}. What is its role?",
     "At {setting}, an insect transfers the agent causing {vector_disease} between hosts. What is the insect’s role?"),
    ("Transmission & chain of infection / Transmission routes", "Vehicle-borne transmission",
     "Several people acquire {enteric_disease} after consuming the same contaminated water. What transmission route is this?",
     "At {setting}, a shared food item carries the agent causing {enteric_disease} to multiple people. Name the transmission route."),
    ("Transmission & chain of infection / Transmission routes", "Airborne transmission",
     "At {setting}, infectious particles carrying {airborne_disease} remain suspended in air and travel beyond close range before being inhaled. What route is this?",
     "At {setting}, people inhale small particles carrying {airborne_disease} that remain suspended in air. Name the route."),
    ("Transmission & chain of infection / Transmission routes", "Droplet transmission",
     "At {setting}, large respiratory droplets carrying {droplet_disease} reach another person over a short distance during coughing. What route is this?",
     "At {setting}, a nearby person is exposed to large droplets from someone with {droplet_disease}. What route is this?"),
    ("Transmission & chain of infection / Transmission routes", "Fecal-oral transmission",
     "At {setting}, a person becomes infected with {enteric_disease} after swallowing food contaminated with microscopic fecal material. What route is this?",
     "At {setting}, poor handwashing allows the agent causing {enteric_disease} to pass from stool to someone’s mouth. What route is this?"),
    ("Transmission & chain of infection / Transmission routes", "Vertical transmission",
     "At {care_site}, a pregnant person can pass {congenital_infection} to the fetus or newborn. What transmission route is this?",
     "At {care_site}, a parent with {congenital_infection} passes the infection to their infant during pregnancy or birth. What route is this?"),
]

SETTINGS = [
    "a school cafeteria", "a rural clinic", "a summer camp", "a nursing home",
    "a university dormitory", "a community shelter", "a shipboard clinic",
    "a daycare center", "a workplace", "a neighborhood festival",
]
DISEASE_CONTEXTS = EXPOSURE_DISEASES
EXPOSURE_CONTEXTS = EXPOSURES
INTERVENTIONS = [
    "a new vaccine", "a handwashing program", "a water-treatment method",
    "a health education program", "a new screening approach",
    "a protective treatment", "a reminder system", "a food-safety program",
    "a post-exposure medicine", "a new infection-control practice",
]
CROSSOVER_TREATMENTS = [
    "a short-acting medicine", "a brief course of treatment",
    "a symptom-relief drug", "a temporary medication", "a nasal spray",
    "an antihistamine", "a short-term preventive drug", "a pain-relief medicine",
    "a decongestant", "a reversible treatment",
]
WORKPLACES = [
    "a factory", "a mine", "a construction site", "a hospital",
    "a food-processing plant", "a warehouse", "a laboratory", "a farm",
    "a shipyard", "an office building",
]


def custom_concept_questions():
    questions = []
    for concept_index, (category, answer, first, second) in enumerate(CONCEPTS):
        for variant in range(10):
            context = {
                "setting": SETTINGS[(variant + concept_index) % 10],
                "disease": DISEASE_CONTEXTS[(variant + concept_index) % 10],
                "exposure": EXPOSURE_CONTEXTS[(variant + concept_index) % 10],
                "intervention": INTERVENTIONS[(variant * 9 + concept_index) % 10],
                "crossover_treatment": CROSSOVER_TREATMENTS[(variant + concept_index) % 10],
                "workplace": WORKPLACES[(variant + concept_index) % 10],
                "vaccine_disease": VACCINE_DISEASES[(variant + concept_index) % 10],
                "community": COMMUNITIES[(variant + concept_index) % 10],
                "care_site": CARE_SITES[(variant + concept_index) % 10],
                "enteric_disease": ENTERIC_DISEASES[(variant + concept_index) % 10],
                "infectious_disease": ENTERIC_DISEASES[(variant + concept_index) % 10],
                "respiratory_disease": DROPLET_DISEASES[(variant + concept_index) % 10],
                "contagious_disease": DROPLET_DISEASES[(variant + concept_index) % 10],
                "airborne_disease": RESPIRATORY_DISEASES[(variant + concept_index) % 10],
                "droplet_disease": DROPLET_DISEASES[(variant + concept_index) % 10],
                "vector_disease": VECTOR_DISEASES[(variant + concept_index) % 10],
                "congenital_infection": CONGENITAL_INFECTIONS[(variant + concept_index) % 10],
                "screened_disease": SCREENED_DISEASES[(variant + concept_index) % 10],
                "dose_exposure": DOSE_PAIRS[(variant + concept_index) % 10][0],
                "dose_disease": DOSE_PAIRS[(variant + concept_index) % 10][1],
            }
            question = (first if variant % 2 == 0 else second).format(**context)
            if not question.endswith("?"):
                question = question.rstrip(".") + "?"
            difficulty = "3" if variant % 2 else "2"
            questions.append((category, question, answer, difficulty))
    return questions


def main():
    generated = custom_numeric_questions() + custom_concept_questions()
    if len(custom_numeric_questions()) != 500 or len(custom_concept_questions()) != 500:
        raise SystemExit("Expansion source must produce exactly 1,000 questions")
    rows = []
    for index, (category, question, answer, difficulty) in enumerate(generated, start=1):
        rows.append([f"expand-{index:04d}", category, question, answer, difficulty])
    output = ROOT / "data/expanded-dd-questions.json"
    output.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
    print(f"Wrote {len(rows)} original practice questions to {output}")


if __name__ == "__main__":
    main()
