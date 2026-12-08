# H.A.V.E. — 25 Oral OTC Medicine Knowledge Base

**Language:** English  
**Market:** Egypt  
**Purpose:** Retrieval knowledge for the H.A.V.E. medicine vending-machine assistant  
**Target count:** 25 medicine entries  
**Dosage-form preference:** Oral non-syrup products wherever possible. This draft contains no syrups.

> **Draft status:** This is a retrieval-catalog draft, not a final approved vending-machine formulary. Existing entries were carried forward from the project medicine list. Five entries were replaced to reduce near-duplicate use cases and add sinus, mucus-clearance, and throat-related coverage. Every product, strength, dosage form, indication, age group, and current market status must be checked against its current Egyptian approved pack leaflet and EDA records before operational use.

## Selection approach

The goal is useful **use-case coverage**, not unique active ingredients. Different products may share an ingredient or therapeutic category when their documented roles are meaningfully different. Conversely, products with almost identical roles should not occupy multiple catalog slots without a clear reason.

This catalog does not imply that products are interchangeable, suitable for a particular person, or safe to combine.

## Scope

- Oral tablets, capsules, soft capsules, granules, sachets, effervescent products, oral strips, and lozenges.
- Syrups are intentionally excluded from this draft.
- No live stock, price, machine availability, or sale-eligibility information is stored here.
- Nasal sprays/drops, eye drops, creams, gels, ointments, and shampoos are excluded.

## Safety and system boundaries

- The RAG retrieves and explains product information; it must not diagnose, prescribe, or decide that a medicine is suitable for a person.
- Do not generate doses or treatment durations unless taken from the current approved leaflet and an authorized product workflow.
- The backend must independently validate age eligibility, contraindications, interactions, stock, price, and sale eligibility.
- Similarity scores are not evidence of clinical suitability.
- Do not recommend multiple products with overlapping active ingredients. Combination cold products may contain paracetamol, antihistamines, or decongestants also present in other products.
- Different active ingredients do not guarantee that products are safe to combine.
- Severe symptoms, breathing difficulty, chest pain, severe allergic reaction, blood in stool/vomit, dehydration, persistent high fever, or worsening/persistent symptoms require professional assessment rather than vending-machine recommendations.
- EDA OTC-list inclusion alone does not establish current registration, current marketing status, or permission for vending-machine sale.

---

# Medicine entries

## 1. Panadol Advance 500 mg

- **Medicine name:** Panadol Advance 500 mg
- **Active ingredient(s):** Paracetamol
- **Strength:** 500 mg
- **Dosage form:** Tablet
- **Primary use/category:** Pain and fever relief
- **Description:** Product information commonly associates paracetamol with relief of headache, toothache, muscular aches, and fever. Confirm the exact approved Egyptian leaflet and pack-specific indication.
- **Symptom categories:** pain, headache, toothache, muscular pain, fever
- **Search keywords:** panadol advance, paracetamol, headache, toothache, muscular aches, fever, pain relief
- **Safety / retrieval note:** Check for paracetamol in other medicines, especially combination cold products. Confirm current leaflet, age limits, contraindications, interactions, and pack instructions.

## 2. Ibuprofen-EVA Pharma 400 mg

- **Medicine name:** Ibuprofen-EVA Pharma 400 mg
- **Active ingredient(s):** Ibuprofen
- **Strength:** 400 mg
- **Dosage form:** Soft gelatin capsule
- **Primary use/category:** Pain, inflammation, and fever
- **Description:** Non-steroidal anti-inflammatory product. The project source lists short-term relief of mild-to-moderate pain, including headache, migraine, muscular pain, and period pain, and feverishness. Confirm the approved leaflet.
- **Symptom categories:** pain, inflammation, headache, migraine, muscular pain, period pain, fever
- **Search keywords:** ibuprofen, pain, inflammation, headache, migraine, muscle pain, period pain, fever
- **Safety / retrieval note:** NSAID precautions apply. Do not infer suitability; check the current leaflet and backend safety rules.

## 3. Nerhafluks 20 mg

- **Medicine name:** Nerhafluks 20 mg
- **Active ingredient(s):** Famotidine
- **Strength:** 20 mg
- **Dosage form:** Orodispersible film
- **Primary use/category:** Heartburn and acid indigestion
- **Description:** The project source describes use in adults for acid indigestion, heartburn, sour stomach, or upset stomach. Verify the exact local product leaflet.
- **Symptom categories:** heartburn, acid indigestion, sour stomach
- **Search keywords:** nerhafluks, famotidine, heartburn, acid indigestion, sour stomach, upset stomach
- **Safety / retrieval note:** Confirm the current approved leaflet, age limits, contraindications, interactions, and pack-specific instructions.

## 4. Novapantolix 20 mg

- **Medicine name:** Novapantolix 20 mg
- **Active ingredient(s):** Pantoprazole
- **Strength:** 20 mg
- **Dosage form:** Delayed-release tablet
- **Primary use/category:** Gastroesophageal reflux symptoms
- **Description:** The project source lists symptomatic GERD use in adults aged 18 years and older. Confirm the exact product leaflet and whether the product is currently included in the applicable Egyptian OTC list.
- **Symptom categories:** reflux, GERD symptoms, heartburn
- **Search keywords:** novapantolix, pantoprazole, reflux, GERD, heartburn, acid reflux
- **Safety / retrieval note:** Do not infer immediate relief or treatment duration. Confirm current OTC status and approved leaflet before deployment.

## 5. Omez 20 mg

- **Medicine name:** Omez 20 mg
- **Active ingredient(s):** Omeprazole
- **Strength:** 20 mg
- **Dosage form:** Hard gelatin capsule
- **Primary use/category:** Gastroesophageal reflux symptoms
- **Description:** The project source lists symptomatic GERD use in adults. Confirm the exact Egyptian product leaflet and current OTC status.
- **Symptom categories:** reflux, GERD symptoms, heartburn
- **Search keywords:** omez, omeprazole, reflux, GERD, heartburn, acid reflux
- **Safety / retrieval note:** Similar use category to other acid-suppressing products in this catalog. Retrieval relevance does not establish suitability or interchangeability.

## 6. Maalox Stomach Pain Sachets

- **Medicine name:** Maalox Stomach Pain Sachets
- **Active ingredient(s):** Aluminum hydroxide + magnesium hydroxide
- **Strength:** 460 mg + 400 mg per 4.3 ml
- **Dosage form:** Oral suspension sachet
- **Primary use/category:** Heartburn and acid reflux
- **Description:** The project source describes relief of heartburn and reflux of stomach acid in adults and adolescents aged 15 years and older. Verify the local pack.
- **Symptom categories:** heartburn, acid reflux, acidity
- **Search keywords:** maalox stomach pain, aluminum hydroxide, magnesium hydroxide, heartburn, acid reflux, acidity
- **Safety / retrieval note:** Check the leaflet for age restrictions, interactions, contraindications, and pack-specific instructions.

## 7. Maalox Plus

- **Medicine name:** Maalox Plus
- **Active ingredient(s):** Aluminum hydroxide + magnesium hydroxide + simethicone
- **Strength:** Verify from current approved pack leaflet
- **Dosage form:** Oral suspension
- **Primary use/category:** Dyspepsia, heartburn, and flatulence
- **Description:** Combination antacid/antiflatulent product. Confirm the exact Egyptian formulation, indication, and age group from its current leaflet.
- **Symptom categories:** indigestion, heartburn, acidity, flatulence, gas
- **Search keywords:** maalox plus, dyspepsia, indigestion, heartburn, flatulence, gas, simethicone
- **Safety / retrieval note:** Shares antacid ingredients with Maalox Stomach Pain. Do not present both as separate options without backend duplicate/ingredient checks.

## 8. Minalax

- **Medicine name:** Minalax
- **Active ingredient(s):** Docusate sodium + sodium benzoate + bisacodyl
- **Strength:** 100 mg / 17.6 mg / 5 mg
- **Dosage form:** Enteric-coated tablet
- **Primary use/category:** Short-term constipation
- **Description:** The project source lists short-term treatment of constipation in adults aged 18 years and older. Confirm the current leaflet.
- **Symptom categories:** constipation, difficulty passing stool
- **Search keywords:** minalax, constipation, difficulty passing stool, docusate, bisacodyl
- **Safety / retrieval note:** Confirm age limits, contraindications, interactions, and restrictions on duration from the approved leaflet.

## 9. Mebefac 200 mg

- **Medicine name:** Mebefac 200 mg
- **Active ingredient(s):** Mebeverine hydrochloride
- **Strength:** 200 mg
- **Dosage form:** Sustained-release film-coated tablet
- **Primary use/category:** Abdominal cramps / bowel spasm
- **Description:** The project source refers users to the product insert for its indication and specifies adults aged 18 years and older. Do not infer a diagnosis from symptoms.
- **Symptom categories:** abdominal cramps, bowel spasm, abdominal discomfort
- **Search keywords:** mebefac, mebeverine, abdominal cramps, bowel spasm, stomach cramps
- **Safety / retrieval note:** Confirm the exact indication, age limits, contraindications, interactions, and pack instructions from the current leaflet.

## 10. Alverinspasm

- **Medicine name:** Alverinspasm
- **Active ingredient(s):** Alverine citrate + simethicone
- **Strength:** 60 mg + 300 mg
- **Dosage form:** Soft gelatin capsule
- **Primary use/category:** Abdominal cramps and bloating
- **Description:** The project source refers users to the product insert and specifies patients aged 18 years and older. Verify the exact approved indication.
- **Symptom categories:** abdominal cramps, bloating, gas, abdominal discomfort
- **Search keywords:** alverinspasm, alverine citrate, simethicone, abdominal cramps, bloating, gas
- **Safety / retrieval note:** Has some symptom overlap with other digestive products. Keep its distinct documented indication clear; do not infer suitability.

## 11. Buscopan 10 mg

- **Medicine name:** Buscopan 10 mg
- **Active ingredient(s):** Hyoscine-N-butylbromide
- **Strength:** 10 mg
- **Dosage form:** Tablet
- **Primary use/category:** Abdominal cramps
- **Description:** Antispasmodic product for cramp-like abdominal discomfort. Confirm the current Egyptian approved leaflet and age restrictions.
- **Symptom categories:** abdominal cramps, stomach cramps, cramp-like discomfort
- **Search keywords:** buscopan, hyoscine butylbromide, abdominal cramps, stomach cramps, bowel spasm
- **Safety / retrieval note:** Do not treat abdominal pain as a diagnosis. Follow escalation rules for severe, persistent, or unexplained pain.

## 12. Flaticon 62.5 mg

- **Medicine name:** Flaticon 62.5 mg
- **Active ingredient(s):** Simethicone
- **Strength:** 62.5 mg
- **Dosage form:** Oral strip
- **Primary use/category:** Gas and bloating
- **Description:** The project source describes relief of gas-related discomfort and bloating. Verify the exact local product leaflet.
- **Symptom categories:** gas, flatulence, bloating
- **Search keywords:** flaticon, simethicone, gas, flatulence, bloating, trapped wind
- **Safety / retrieval note:** Confirm the current Egyptian approved leaflet, age limits, contraindications, and pack-specific instructions.

## 13. Rasecasec 100 mg

- **Medicine name:** Rasecasec 100 mg
- **Active ingredient(s):** Racecadotril
- **Strength:** 100 mg
- **Dosage form:** Capsule
- **Primary use/category:** Acute diarrhea
- **Description:** The project source lists use in adults. Diarrhea with dehydration, blood, high fever, or persistent symptoms requires medical assessment; oral rehydration remains important.
- **Symptom categories:** acute diarrhea, loose stools
- **Search keywords:** rasecasec, racecadotril, acute diarrhea, loose stools
- **Safety / retrieval note:** Confirm the current leaflet and age restrictions. Do not use retrieval as a substitute for dehydration or red-flag screening.

## 14. Claritine 10 mg

- **Medicine name:** Claritine 10 mg
- **Active ingredient(s):** Loratadine
- **Strength:** 10 mg
- **Dosage form:** Tablet
- **Primary use/category:** Allergy symptoms
- **Description:** The project source describes relief of sneezing, runny or itchy nose, and itchy or watery eyes. Confirm the exact local leaflet and age/weight restrictions.
- **Symptom categories:** allergic rhinitis, sneezing, runny nose, itchy nose, watery eyes
- **Search keywords:** claritine, loratadine, allergy, allergic rhinitis, sneezing, runny nose, itchy eyes
- **Safety / retrieval note:** Check for loratadine or other antihistamines in combination products. Confirm current pack-specific instructions.

## 15. Zyrtec 10 mg

- **Medicine name:** Zyrtec 10 mg
- **Active ingredient(s):** Cetirizine dihydrochloride
- **Strength:** 10 mg
- **Dosage form:** Film-coated tablet
- **Primary use/category:** Seasonal and perennial allergy
- **Description:** The project source lists nasal and ocular symptoms of seasonal and perennial allergic rhinitis in adults and children aged 6 years and older. Confirm the exact pack leaflet.
- **Symptom categories:** allergic rhinitis, seasonal allergy, perennial allergy, nasal symptoms, itchy/watery eyes
- **Search keywords:** zyrtec, cetirizine, seasonal allergy, perennial allergy, allergic rhinitis, sneezing, itchy eyes
- **Safety / retrieval note:** Check the current leaflet for age restrictions, drowsiness warnings, contraindications, and interactions.

## 16. Allerfen 120 mg

- **Medicine name:** Allerfen 120 mg
- **Active ingredient(s):** Fexofenadine hydrochloride
- **Strength:** 120 mg
- **Dosage form:** Film-coated tablet
- **Primary use/category:** Seasonal allergic rhinitis
- **Description:** The project source lists relief of seasonal allergic rhinitis symptoms in adults and children aged 12 years and older. Confirm the current approved local leaflet.
- **Symptom categories:** seasonal allergy, allergic rhinitis, sneezing, runny nose, itchy eyes
- **Search keywords:** allerfen, fexofenadine, seasonal allergic rhinitis, allergy, sneezing, runny nose
- **Safety / retrieval note:** Another antihistamine option; do not return multiple antihistamines as a combination recommendation.

## 17. Navoproxin Plus

- **Medicine name:** Navoproxin Plus
- **Active ingredient(s):** Meclizine + pyridoxine
- **Strength:** Verify from current approved pack leaflet
- **Dosage form:** Tablet
- **Primary use/category:** Motion sickness
- **Description:** The project source describes use for motion-sickness-related nausea, vomiting, and dizziness. Verify exact ingredients, age restrictions, and warnings from the current leaflet.
- **Symptom categories:** motion sickness, travel sickness, motion-related nausea, motion-related dizziness
- **Search keywords:** navoproxin plus, meclizine, pyridoxine, motion sickness, travel sickness, nausea, dizziness
- **Safety / retrieval note:** Confirm the current leaflet and drowsiness warnings. Do not generalize this entry to all causes of nausea or vomiting.

## 18. Stopadol Cold & Flu

- **Medicine name:** Stopadol Cold & Flu
- **Active ingredient(s):** Paracetamol + guaifenesin + phenylephrine hydrochloride
- **Strength:** 500 mg / 100 mg / 6.1 mg
- **Dosage form:** Hard gelatin capsule
- **Primary use/category:** Cold and flu symptoms
- **Description:** Combination product listed in the project source for adults and children aged 16 years and older. Confirm the exact approved local leaflet and symptom indications.
- **Symptom categories:** cold symptoms, fever, aches, chest mucus, nasal congestion
- **Search keywords:** stopadol cold flu, paracetamol, guaifenesin, phenylephrine, cold, flu, congestion, mucus
- **Safety / retrieval note:** Check for duplicate paracetamol, decongestants, and expectorants in other products. Confirm age limits and contraindications.

## 19. Sinupret Coated Tablets

- **Medicine name:** Sinupret Coated Tablets
- **Active ingredient(s):** Multi-herbal combination; transcribe the complete composition from the current approved leaflet
- **Strength:** Verify from current approved pack leaflet
- **Dosage form:** Coated tablet
- **Primary use/category:** Inflammation of the paranasal sinuses
- **Description:** The EDA OTC list includes Sinupret coated tablets for acute and chronic inflammation of the paranasal sinuses. Verify exact composition, indication wording, age restrictions, and pack details from the approved leaflet.
- **Symptom categories:** sinusitis, paranasal sinus inflammation, sinus-related symptoms
- **Search keywords:** sinupret, sinusitis, paranasal sinuses, sinus inflammation
- **Safety / retrieval note:** Do not infer bacterial infection or recommend antibiotics. Confirm the exact product and leaflet before use.

## 20. Bromhexine Hydrochloride-Amriya 8 mg

- **Medicine name:** Bromhexine Hydrochloride-Amriya 8 mg
- **Active ingredient(s):** Bromhexine hydrochloride
- **Strength:** 8 mg
- **Dosage form:** Tablet
- **Primary use/category:** Mucolytic / thick chest mucus
- **Description:** The EDA OTC list describes the tablet as a mucolytic to help break down mucus and clear the chest in conditions accompanied by excessive mucus secretions, such as common cold and influenza, in adults and children aged 6 years and older.
- **Symptom categories:** thick mucus, chest congestion, productive cough
- **Search keywords:** bromhexine, bromhexine hydrochloride, mucolytic, thick mucus, chest congestion, productive cough
- **Safety / retrieval note:** Verify the current leaflet, age restrictions, contraindications, and warnings. Do not use for every type of cough.

## 21. Ambropro 21 mg Lozenges

- **Medicine name:** Ambropro 21 mg
- **Active ingredient(s):** Ambroxol hydrochloride
- **Strength:** 21 mg
- **Dosage form:** Lozenge
- **Primary use/category:** Relief of acute sore throat
- **Description:** The EDA OTC list identifies Ambropro lozenges for relief from acute sore throat in adults and children aged 12 years and over. Confirm the current approved leaflet.
- **Symptom categories:** sore throat, throat pain, acute throat discomfort
- **Search keywords:** ambropro, ambroxol, lozenge, sore throat, throat pain
- **Safety / retrieval note:** Distinguish this lozenge entry from oral mucolytic products. Confirm age restrictions and pack-specific warnings.

## 22. Fluimucil 600 mg

- **Medicine name:** Fluimucil 600 mg
- **Active ingredient(s):** Acetylcysteine
- **Strength:** 600 mg
- **Dosage form:** Effervescent tablet
- **Primary use/category:** Mucolytic / thick mucus
- **Description:** The EDA OTC list includes Fluimucil 600 mg effervescent tablets for adults and adolescents over 12 years; the list refers to the product leaflet for the full indication. Confirm the exact approved indication and instructions from the current leaflet.
- **Symptom categories:** thick mucus, chest congestion, productive cough
- **Search keywords:** fluimucil, acetylcysteine, effervescent tablet, mucolytic, thick mucus, chest congestion
- **Safety / retrieval note:** Similar broad mucolytic category to bromhexine. Do not return both as a combination recommendation. Confirm current leaflet and age limits.

## 23. Bradozen 0.5 mg

- **Medicine name:** Bradozen 0.5 mg
- **Active ingredient(s):** Domiphen bromide
- **Strength:** 0.5 mg
- **Dosage form:** Lozenge
- **Primary use/category:** Prevention of sore throat
- **Description:** The EDA OTC list describes prevention of sore throat in adults and adolescents aged 12 years and older. Preserve the listed preventive wording; do not describe it as treatment of an established infection.
- **Symptom categories:** sore-throat prevention, throat care
- **Search keywords:** bradozen, domiphen bromide, lozenge, sore throat prevention, throat care
- **Safety / retrieval note:** Confirm the current approved leaflet and age restrictions. Do not imply that it treats serious throat infection.

## 24. Eucarbon

- **Medicine name:** Eucarbon
- **Active ingredient(s):** Senna leaf + rhubarb root + wood charcoal + sulfur
- **Strength:** Verify from current approved pack leaflet
- **Dosage form:** Tablet
- **Primary use/category:** Occasional constipation
- **Description:** The project source lists occasional and hemorrhoidal constipation in adults and children over 12 years. Verify the current leaflet and avoid inferring routine or prolonged use.
- **Symptom categories:** occasional constipation, difficulty passing stool
- **Search keywords:** eucarbon, occasional constipation, senna, rhubarb, bowel movement
- **Safety / retrieval note:** Overlaps with Minalax in the constipation category. Do not recommend both together. Verify exact composition, age limits, and restrictions.

## 25. G.C. Mol

- **Medicine name:** G.C. Mol
- **Active ingredient(s):** Guaifenesin + ascorbic acid + paracetamol
- **Strength:** 100 mg / 250 mg / 325 mg
- **Dosage form:** Effervescent granules
- **Primary use/category:** Cold symptoms
- **Description:** The project source lists this combination for adults and children aged 6 years and older, with detailed indication referred to the approved leaflet. Confirm the exact Egyptian pack and indication.
- **Symptom categories:** cold symptoms, fever, aches, mucus
- **Search keywords:** g.c. mol, guaifenesin, ascorbic acid, paracetamol, cold symptoms, fever, mucus
- **Safety / retrieval note:** Contains paracetamol. Check for duplicate paracetamol and guaifenesin in other products. Confirm current age limits and pack instructions.

---

## Retrieval metadata guidance

The ingestion pipeline should extract structured metadata for each medicine:

- `medicine_name`
- `active_ingredients`
- `strength`
- `dosage_form`
- `primary_use`
- `symptom_categories`
- `search_keywords`
- `age_restrictions` (only when verified)
- `source_status`

Use symptom categories and primary use to improve retrieval relevance. Do not treat a category match or similarity score as a medical suitability decision.

## Evaluation query ideas

Add retrieval queries for at least:

- headache
- toothache
- joint pain
- muscle pain
- fever
- heartburn
- acid reflux
- indigestion
- abdominal cramps
- bloating and gas
- constipation
- diarrhea
- allergic rhinitis
- itchy and watery eyes
- motion sickness
- sinus symptoms
- thick chest mucus
- productive cough
- sore throat

For each query, define expected medicines based on the approved indication, not merely keyword overlap. Have the expected labels reviewed by a qualified pharmacist before treating the evaluation as a clinical-quality measure.

## Source and verification

1. Egyptian Drug Authority (EDA), **Non-Prescription Medication List**, June 2026. Official EDA publication.  
   https://edaegypt.gov.eg/media/3sahxlf0/قائمة-الأدوية-غير-الوصفية-يونيو-2026_.pdf
2. Egyptian Drug Authority (EDA), **Non-Prescription Medication List**, 2026 list pages containing Sinupret, Bromhexine Hydrochloride-Amriya, Ambropro, Fluimucil, Windy, and Bradozen entries.  
   https://edaegypt.gov.eg/media/xbbf30aj/otc-list-5-1-2026.pdf
3. EDA periodic lists page: https://edaegypt.gov.eg/en/publications-reports-and-eda-in-numbers/eda-publications/periodic-lists/

**Source limitation:** The existing medicine entries carried forward from the supplied project Markdown have not all been independently revalidated against the latest approved Egyptian leaflets. The EDA list itself may refer to the product insert for full indications and may show a document footer with an older version identifier. Therefore, do not treat this draft as proof of current registration, availability, or vending-machine sale authorization.

**Before deployment:** Verify every one of the 25 entries against the current EDA record and exact approved pack leaflet, including brand, active ingredients, strength, dosage form, indication, age group, contraindications, and warnings. Obtain the required regulatory and pharmacy approvals for the vending-machine workflow.