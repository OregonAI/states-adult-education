---
schema_version: 1
corpus: states-adult-education
jurisdiction: arkansas
id: ar-oae-wioa-data-definitions
title: WIOA Data Collection Definitions
doc_type: procedure
citation: Arkansas Office of Adult Education, WIOA Data Collection Definitions
authority_level: ''
issuing_body: Arkansas Workforce Connections, Office of Adult Education
source_url: https://dws.arkansas.gov/wp-content/uploads/WIOA-Data-Collection-Definitions.xlsx
source_format: xlsx
retrieved: '2026-12-15'
source_sha256: 99826aa42c632cd89139c744c910cba1d2a59515f342bd27b97307e7d749ef44
effective_date: null
source_version: ''
status: current
content_mode: verbatim
conversion_notes: 'Text read from the Excel workbook (.xlsx) with openpyxl (the toolkit''s corpus_toolkit.xlsx_to_text):
  every visible sheet in workbook order, each under a line naming the sheet as the workbook names it (spaces
  around the name dropped). Each row that has text is one line, its cells joined by '' | '' (a row with
  no text is left out; an empty cell between two filled ones is kept so columns stay aligned); a merged
  cell is written once, where the merge starts. Cell text is as the workbook stores it, whitespace inside
  a cell collapsed to one space; a formula is read as the result the workbook cached, never as the formula;
  numbers follow their cell''s format where it is a plain decimal, zero-padded, thousands-separated, dollar
  or percent format (any other number format shows the stored number); a date is written as its cell''s
  format shows it where that format is only year, month and day (such as m/d/yyyy or mm-dd-yy), otherwise
  in ISO form (YYYY-MM-DD, with the time of day only when the cell has one). A hidden sheet that holds
  text is mirrored after the visible sheets, under a line ''Sheet (hidden in the workbook): <name>''.
  Hidden rows and hidden columns are not read. No hidden row or column held text. Comments, pictures,
  charts, headers and footers are not read.'
last_verified: ''
verified_by: ''
maintainer: ''
relationships:
  implements: []
  implemented_by: []
  references_external: []
  related: []
  supersedes: []
tags:
- accountability
---

> **NON-AUTHORITATIVE.** This is a convenience copy for machine reading. The official text is published at the source URL above. Verify at source before relying on it.

# WIOA Data Collection Definitions (Arkansas Office of Adult Education, WIOA Data Collection Definitions)

## At a glance

The Office's workbook of the terms and definitions programs use when collecting student data under WIOA (employment status at entry and the others), listed under Data Management System on the Information/Forms page.

## Full text

Sheet1
Term | Definition | Additional Notes
Employment Status at Program Entry | (a) did any work at all as a paid employee, (b) did any work at all in his or her own business, profession, or farm, (c) worked as an unpaid worker in an enterprise operated by a member of the family, or (d) is one who was not working, but has a job or business from which he or she was temporarily absent because of illness, bad weather, vacation, labor-management dispute, or personal reasons, whether or not paid by the employer for time-off, and whether or not seeking another job.
| participant is a person who, although employed, either (a) has received a notice of termination of employment or the employer has issued a Worker Adjustment and Retraining Notification (WARN) or other notice that the facility or enterprise will close, or (b) is a transitioning service member (i.e., within 12 months of separation or 24 months of retirement).
| participant is a not in the labor force (i.e., those who are not employed and are not actively looking for work, including those who are incarcerated.)
| participant does not meet any one of the conditions described above.
| Leave blank if this data element does not apply to the person.
Long-Term Unemployed | participant has been unemployed for 27 or more consecutive weeks at program entry.
| participant does not meet the condition described above.
| Leave blank if this data is not available.
School Status at Participation | participant has not received a secondary school diploma or its recognized equivalent and is attending any secondary school (including elementary, intermediate, junior high school, whether full or part-time), or is between school terms and intends to return to school.
| participant has not received a secondary school diploma or its recognized equivalent and is attending an alternative high school or an alternative course of study approved by the local educational agency whether full or part-time.
| participant has received a secondary school diploma or its recognized equivalent and is attending a post-secondary school or program (whether full or part-time), or is between school terms and intends to return to school.
| participant is no longer attending any school and has not received a secondary school diploma or its recognized equivalent.
| participant is not attending any school and has either graduated from high school or hold a high school equivalency certificate.
| participant is within the age of compulsory school attendance, but has not attended school for at least the most recent complete school year calendar quarter.
| participant does not meet the conditions described above.
| Leave blank if this data is not available.
Migrant and Seasonal Farmworker Status | if (A) the participant is a low-income individual (i) who for the 12 consecutive months out of the 24 months prior to application for the program involved, has been primarily employed in agriculture or fish farming labor that is characterized by chronic unemployment or underemployment; and (ii) faces multiple barriers to economic self-sufficiency; or (B) a dependent of the person described above.
| participant is a seasonal farmworker and whose agricultural labor requires travel to a job site such that the farmworker is unable to return to a permanent place of residence within the same day; and (B) a dependent of the person described above.
| participant does not meet any one of the conditions described above.
| Leave blank if this data is not available.
Exhausting TANF Within 2 Years (Part A Title IV of the Social Security Act) | participant is within 2 years of exhausting lifetime eligibility under Part A of Title IV of the Social Security Act (42 U.S.C. 601 et seq.).
| participant does not meet the condition described above.
| Leave blank if this data is not available.
Homeless Individual, Homeless Children and Youths, or Runaway Youth | if the individual:
| (a) Lacks a fixed, regular, and adequate nighttime residence; this includes an individual who:
| (i) is sharing the housing of other persons due to loss of housing, economic hardship, or a similar reason;
| (ii) is living in a motel, hotel, trailer park, or campground due to a lack of alternative adequate accommodations;
| (iii) is living in an emergency or transitional shelter;
| (iv) is abandoned in a hospital; or
| (v) is awaiting foster care placement;
| (b) Has a primary nighttime residence that is a public or private place not designed for or ordinarily used as a regular sleeping accommodation for human beings, such as a car, park, abandoned building, bus or train station, airport, or camping ground;
| (c) Is a migratory child who in the preceding 36 months was required to move from one school district to another due to changes in the parent’s or parent’s spouse’s seasonal employment in agriculture, dairy, or fishing work; or
| (d) Is under 18 years of age and absents himself or herself from home or place of legal residence without the permission of his or her family (i.e., runaway youth).
| This definition does not include an individual imprisoned or detained under an Act of Congress or State law. An individual who may be sleeping in a temporary accommodation while away from home should not, as a result of that alone, be recorded as homeless.
Ex-Offender | participant is a person who either (a) has been subject to any stage of the criminal justice process for committing a status offense or delinquent act, or (b) requires assistance in overcoming artificial barriers to employment resulting from a record of arrest or conviction for committing delinquent acts, such as crimes against persons, crimes against property, status offenses, or other crimes.
| participant does not meet any one of the conditions described above.
| Leave blank if this data is not available.
Low Income | participant is a person who:
| (a) Receives, or in the 6 months prior to application to the program has received, or is a member of a family that is receiving or in the past 6 months prior to application to the program has received:
| (i) Assistance through the supplemental nutrition assistance program under the Food and Nutrition Act of 2008 (7 USC 2011 et seq.);
| (ii) Assistance through the temporary assistance for needy families program under part A of Title IV of the Social Security Act (42 USC 601 et seq.);
| (iii) Assistance through the supplemental security income program under Title XVI of the Social Security Act (42 USC 1381); or
| (iv) State or local income-based public assistance.
| (b) Is in a family with total family income that does not exceed the higher of the poverty line or 70% of the lower living standard income level;
| (c) Is a youth who receives, or is eligible to receive a free or reduced price lunch under the Richard B. Russell National School Lunch Act (42 USC 1751 et seq.);
| (d) Is a foster child on behalf of whom State or local government payments are made;
| (e) Is an individual with a disability whose own income is the poverty line but who is a member of a family whose income does not meet this requirement;
| (f) Is a homeless individual or a homeless child or youth or runaway youth (see No. 700 of this chart); or
| (g) Is a youth living in a high-poverty area.
| the individual does not meet the criteria presented above.
| Leave blank if this data is not available.
English Language Learner | participant is a person who has limited ability in speaking, reading, writing or understanding the English language and also meets at least one of the following two conditions (a) his or her native language is a language other than English, or (b) he or she lives in a family or community environment where a language other than English is the dominant language.
| participant does not meet the conditions described above.
| Leave blank if this data is not available.
Low Levels of Literacy | participant is unable to read, write, and speak in English; compute and solve problems at levels of proficiency necessary to function on the job, in the family of the participant, or in society.
| participant does not meet the conditions described above.
| Leave blank if this data is not available.
Single Parent | participant is single, separated, divorced or a widowed individual who has primary responsibility for one or more dependent children under age 18 (including single pregnant women).
| if the participant does not meet the condition described above.
| Leave blank if this data is not available.
Cultural Barriers | participant perceives him or herself as possessing attitudes, beliefs, customs or practices that influence a way of thinking, acting or working that may serve as a hindrance to employment.
| participant does not meet the conditions described above.
| Leave blank if the data is not available.
Displaced Homemaker | participant has been providing unpaid services to family members in the home and who—
| (A)(i) has been dependent on the income of another family member but is no longer supported by that income; or (ii) is the dependent spouse of a member of the Armed Forces on active duty (as defined in section 101(d)(1) of title 10, United States Code) and whose family income is significantly reduced because of a deployment (as defined in section 991(b) of title 10, United States Code, or pursuant to paragraph (4) of such section), a call or order to active duty pursuant to a provision of law referred to in section 101(a)(13)(B) of title 10, United States Code, a permanent change of station, or the service-connected (as defined in section 101(16) of title 38, United States Code) death or disability of the member; and
| (B) is unemployed or underemployed and is experiencing difficulty in obtaining or upgrading employment.
| participant does not meet the conditions described above.
| Leave blank if this data is not available.
Basic Skills Deficient | (A) the participant’s English reading, writing, or computing skills are at or below the 8th grade level on a generally accepted standardized test; or (B) the participant is unable to compute or solve problems, or read, write, or speak English, at a level necessary to function on the job, in the participant’s family, or in society. In addition, for the purpose of the Title I Youth program, states and grantees have the option of establishing their own definition, which must include the above language.
| if the participant does not meet the conditions described above.
| Leave blank if this data is not available.
Foster Care Youth | participant is a person who is currently in foster care or has aged out of the foster care system.
| participant does not meet the conditions described above.
| Leave blank if this data is not available.
Adult - Services Financially Assistance under WIOA | participant received services financially assisted under WIOA section 132(b)(1)(B)(i) as an individual who is not less than age 18 at the time of program entry.
| participant received services financially assisted under WIOA section 132(b)(1)(B).
| participant received services financially assisted under WIOA sections 133(b)(2)(A) and 132(b)(1).
| participant did not receive services under the condition described above.
Dislocated Worker | participant received services financially assisted under WIOA Section 133(b)(2)(B) as a person who—
| (A)(i) has been terminated or laid off, or who has received a notice of termination or layoff, from employment; (ii)(I) is eligible for or has exhausted entitlement to unemployment compensation; or (II) has been employed for a duration sufficient to demonstrate, to the appropriate entity at a one-stop center referred to in section 121(e), attachment to the workforce, but is not eligible for unemployment compensation due to insufficient earnings or having performed services for an employer that were not covered under a State unemployment compensation law; and (iii) is unlikely to return to a previous industry or occupation;
| (B)(i) has been terminated or laid off, or has received a notice of termination or layoff, from employment as a result of any permanent closure of, or any substantial layoff at, a plant, facility, or enterprise; (ii) is employed at a facility at which the employer has made a general announcement that such facility will close within 180 days; or (iii) for purposes of eligibility to receive services other than training services described in WIOA Sec 134(c)(3), career services described in WIOA Sec 134(c)(2)(A)(xii), or supportive services, is employed at a facility at which the employer has made a general announcement that such facility will close;
| (C) was self-employed (including employment as a farmer, a rancher, or a fisherman) but is unemployed as a result of general economic conditions in the community in which the participant resides or because of natural disasters;
| (D) is a displaced homemaker; or
| (E)(i) is the spouse of a member of the Armed Forces on active duty (as defined in section 101(d)(1) of title 10, United States Code), and who has experienced a loss of employment as a direct result of relocation to accommodate a permanent change in duty station of such member; or (ii) is the spouse of a member of the Armed Forces on active duty and who meets the criteria described in WIOA Section 3(16)(B).
| participant received services financially assisted under WIOA section 132(b)(2)(B).
| participant received financially assisted under WIOA sections 133(b)(2)(B) and 132(b)(2)(B).
| participant did not receive services under the condition described above.
Youth - Services Financially Assistance under WIOA | participant received services financially assisted under WIOA section 128(b).
| participant received services financially assisted under WIOA section 127(b)(1)(C).
| participant received services financially assisted under WIOA sections 128(b) and 127(b)(1)(C).
| participant did not receive services under the conditions described above.
Adult Education | participant received services financially assisted under WIOA Title II defined as academic instruction and education services below the postsecondary level that increases an individual’s ability to---
| (A) read, write, and speak in English and perform mathematics or other activities necessary for the attainment of a secondary school diploma or its recognized equivalent;
| (B) transition to postsecondary education and training; and
| (C) obtain employment.
| leave blank if the participant did not receive any services under the condition described above.
| the grantee is unable to track enrollment in the program.
Vocational Rehabilitation | participant received services financially assisted under parts A and B of title I of the Rehabilitation Act of 1973 (29 USC 720 et seq.), WIOA title IV, and Sec. 411(B)(15) defined as transition services for students with disabilities, that facilitate the transition from school to postsecondary life, such as achievement of an employment outcome in competitive integrated employment, or pre-employment transition services.
| participant received services financially assisted by the Vocational Rehabilitation and Employment (VR&E) Program authorized by 38 USC Chapter 31.
| participant received services from both vocational rehabilitation programs.
| participant did not receive any services under the condition described above.
| unknown.
| Leave blank if this data is not available.
Wagner-Peyser Act | participant received services financially assisted under the Wagner-Peyser Act (29 USC 49 et seq.)
| participant did not receive services financially assisted under the Wagner-Peyser Act.
| unknown.
| Leave blank if this data is not available.

## Curator notes

Text read from the Excel workbook (.xlsx) with openpyxl (the toolkit's corpus_toolkit.xlsx_to_text): every visible sheet in workbook order, each under a line naming the sheet as the workbook names it (spaces around the name dropped). Each row that has text is one line, its cells joined by ' | ' (a row with no text is left out; an empty cell between two filled ones is kept so columns stay aligned); a merged cell is written once, where the merge starts. Cell text is as the workbook stores it, whitespace inside a cell collapsed to one space; a formula is read as the result the workbook cached, never as the formula; numbers follow their cell's format where it is a plain decimal, zero-padded, thousands-separated, dollar or percent format (any other number format shows the stored number); a date is written as its cell's format shows it where that format is only year, month and day (such as m/d/yyyy or mm-dd-yy), otherwise in ISO form (YYYY-MM-DD, with the time of day only when the cell has one). A hidden sheet that holds text is mirrored after the visible sheets, under a line 'Sheet (hidden in the workbook): <name>'. Hidden rows and hidden columns are not read. No hidden row or column held text. Comments, pictures, charts, headers and footers are not read.
