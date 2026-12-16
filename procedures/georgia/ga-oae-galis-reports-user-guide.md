---
schema_version: 1
corpus: states-adult-education
jurisdiction: georgia
id: ga-oae-galis-reports-user-guide
title: GALIS Reports User Guide
doc_type: procedure
citation: Technical College System of Georgia, Office of Adult Education, GALIS Reports User Guide (last
  updated March 27, 2023)
authority_level: ''
issuing_body: Technical College System of Georgia, Office of Adult Education
source_url: https://www.tcsg.edu/wp-content/uploads/2025/05/GALIS_Reports_User_Guide_20230327.pdf
source_format: pdf
retrieved: '2026-12-15'
source_sha256: 609e475a92b81551b431bc23ab7df12ac665085c5cbb3472b603301726069a48
effective_date: null
source_version: ''
status: current
content_mode: verbatim
conversion_notes: Text extracted with pdftotext -layout (page headers, footers and column layout kept
  as extracted; form feeds and trailing spaces removed; ligature glyphs such as fi and fl written as their
  letters).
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

# GALIS Reports User Guide (Technical College System of Georgia, Office of Adult Education, GALIS Reports User Guide (last updated March 27, 2023))

## At a glance

The data manual for the state's adult education management information system (GALIS): its reports, as the Data Management page links it.

## Full text

                                                 GALIS Reports User Guide
                                               Last Updated March 27, 2023

Table of Contents
GALIS Reports Folder Organization ............................................................................................ 2
Local Level Reports ...................................................................................................................... 2
   Misc ............................................................................................................................................. 3
   NRS Reports ................................................................................................................................ 5
   Sign-In Sheets ............................................................................................................................. 7
System Level Reports .................................................................................................................... 7
GALIS Report Feedback and Data Requests ........................................................................... 9

GALIS Reports Folder Organization

      Local Level: This folder contains local program reports that can be run by
       fiscal year for each program. The Local Level folder contains three sub-
       folders.
           o Misc: This sub-folder contains local program reports that are not NRS
               reports or sign-in sheets.
           o NRS Reports: This sub-folder contains local versions of federally
               required NRS reports that can be run by fiscal year for each
               program.
           o Reports for Review: This sub-folder contains draft reports for
               programs to review and provide feedback.
           o Sign-In Sheets: This sub-folder contains sign-in sheets that local
               programs use for taking attendance.
      System Level: This folder contains state-level reports that can be run by
       fiscal year for the entire state.

Local Level Reports

The following reports are available as of the latest publication date of the user
guide.

Misc

  Report
           Report Name                                 Description
 Number
                            Provides the name, phone, email, address, sex, date of birth,
                            institutional use fields, and hours for students who have 0.25
           All Student      hours and contact information in GALIS. Use this report to sort by
AEL7001    Contact          different variables and follow up with students. Note:
           Information      AdultOnlineREG@tcsg.edu is the default email address if the
                            student does not provide one in the online registration form and
                            should not be used to contact students.
                            Shows all tests taken by students with at least 0.25 for a given
                            Fiscal Year, local program, and instructor. All students in this
AEL7017    All Tests        report either have a pre-test or post-test. Use this report to view
                            information such as test form, test version, test subject, test
                            score and EFL.

           Assessments      Provides a list of students who have assessments entered
                            without attendance entered on the corresponding date. Use
AEL7013    and no           this report to ensure all students have attendance entered for
           Attendance       their assessment dates. Excluded tests are not listed.
                            Provides information on Adult Ed sites by address, county, CRN,
           Class and
AEL7026                     room number, class times and days of week. The report also
           Sites Report     indicates which courses are Distance Ed.
                            Provides a list of all classes entered in GALIS with information
           Class        including site, title, instructor, unduplicated enrollment, and a
AEL7007    Summary List breakdown of classroom and online hours. Use this report to
           with Hours   monitor in-person vs. online attendance hours by class to assist
                            with data audits.
                            This report shows the count of unique students with at least 0.25
           HSE Test       hours passing GED and HiSET subject tests. Completers may
AEL7018
           History Report include students who completed either GED or HiSET prior to the
                            report Fiscal Year.
                            Provides a list of IETs by CRN. Page 1 provides a count of
           IET Enrollment   students, credentials earned, and students earning credentials
                            by IET and overall. When you click each CRN, the report
AEL7002    and              provides a list of students and credentials they have earned.
           Credentials      Use this report to monitor IET enrollment and credential
                            attainment.
                            The IET Follow-Up Survey collects real-time employment
                            information for IET completers to evaluate the impact of IETs.
                            This report includes IET students who earned a credential during
                            the FY with their IET class and contact information. Programs
           IET Follow-up
AEL7019                     should attempt to follow up with IET completers 6 months after
           Survey           they complete the IET students at least 2 times. Submit the IET
                            Follow-Up Survey to OAE with the Local Program Data Quality
                            Reports. Refer to the footer of the report for instructions on how
                            to complete the survey.

          Post-Test     Provides a list of NRS students with their most recent test
AEL0191   Tracker: Most information, hours, and EFL by instructor. Use this report to help
          Recent Tests identify students who may be ready to post-test.
                           Provides a list of all students with secondary goals entered in
          Secondary        GALIS and goal completion status, disaggregated by family
AEL7014                    literacy and IELCE as well. Use this report to monitor secondary
          Goals
                           goal data entry and progress.
          Staff
          Professional Provides a list of staff members with professional development
          Development hours entered. When you click each staff ID, the report provides
AEL7004                a list of professional development attended. Use this report to
          Hours by
          Local        monitor accumulated staff professional development hours.
          Program
          Staff        Provides a list of professional development events for each
          Professional fiscal year with dates, state vs. local, number of attendees, and
          Development total hours. When you click each CRN, the report provides a list
AEL7005
          Opportunity of attendees for each event. Use this report to monitor what
          by Local     professional development has been entered into GALIS at the
                       state and local level and ensure accuracy.
          Program
          Student          Provides a list of all students with at least 0.25 hours by instructor
          Attendance       and class with their hours, last date of attendance, and pre-
                           and post-test status. The All Instructors drilldown page provides
          Hours: by
AEL0011                    a breakdown of enrollment by ABE, ESL, and students who do
          Instructor,      not have a pre-test. The All Students drilldown page provides a
          Class, and       list of students by total attendance hours in GALIS. Use this
          Student          report to monitor enrollment and identify students for follow-up.
                           Provides the name, phone, email, and address information for
          Student          students who have been assigned to a class(es). Use this report
          Contact          to follow up with students in your program. Note:
AEL0298                    AdultOnlineREG@tcsg.edu is the default email address if the
          Information
          by Instructor    student does not provide one in the online registration form and
                           should not be used to contact students.
          Student
                           This report shows students by org, CRN, and Instructor. Use this
AEL7015   Schedule         report to find student class and contact information.
          Information
          Students with    Provides a list of student IDs and hours for those who do not
                           have a pre-test. Use this report to ensure students have valid
          0.25 Hours,
AEL0003                    pre-tests. If students have more than 12 hours and no pre-test,
          No Pre-Test      ensure the student’s provisional EFL information is entered in
          by Org           GALIS.
          Students
                           This report provides information on students close to or over 18
          without
AEL7028                    years old who need to submit a VOEPB and have at least 0.25
          VOEPB by         hours of attendance.
          Age

NRS Reports
The following reports replicate the state-level NRS reports, but can be run by
local program and fiscal year. These reports only include NRS students (students
with at least 12 hours and an approved pre-test).

 Report         Report Name                                Description
Number
        Table 1 WIOA Local -
        Participants by Entering
                                 Provides a breakdown of NRS students by EFL,
AEL0087 Education Functioning race/ethnicity, and sex.
        Level, Ethnicity, and
        Sex
        Table 1 WIOA Local -
        Participants by Entering
                                 Provides a breakdown of NRS students by EFL,
AEL7023 Education Functioning race/ethnicity, sex and county of residence.
        Level, Ethnicity, and
        Sex by County
        Table 2 WIOA Local -
                                      Provides a breakdown of NRS students by
AEL0089 Enrollment by Age,            race/ethnicity, sex, and age.
        Ethnicity, and Sex
        Table 3 WIOA Local - Provides a breakdown of NRS students by program
AEL0091 Participants by      type (ABE, ASE, ESL, IELCE, IET) and age. Use this report
        Program Type and Age to determine the number of IET NRS students enrolled.
        Table 4 WIOA Local -          Provides a breakdown of MSG performance by EFL.
        Measurable Skill Gains        Use this report to run Table 4 for a specific date range.
AEL0328
        and Attendance by             Can obtain a drilldown list of NRS students and their
        Date                          MSG status.

        Table 4 WIOA Local -   Provides a breakdown of MSG performance by EFL.
AEL0095 Measurable Skill Gains This is a program’s official Table 4 report. Can obtain a
        and Attendance by EFL drilldown list of NRS students and their MSG status.
        Table 4 WIOA Local -
        Measurable Skill Gains Provides a breakdown of MSG performance by EFL,
AEL7022
        and Attendance by EFL local org and student county of residence.
        and County
                                   Provides a breakdown of MSG performance by
          Table 4 WIOA Local -     instructor that programs can then drilldown by CRN
          Measurable Skill Gains and student. Use this report to analyze MSG
AEL0334                            performance by instructor for a specific date range.
          and Attendance by        Can obtain a drilldown list of NRS students and their
          Instructor, CRN, Student MSG status. This is the recommended report for
                                   analyzing program performance.

        Table 4 WIOA Local -           Provides a breakdown of MSG performance by
                                       instructor that programs can then drilldown by EFL and
        Measurable Skill Gains
AEL0214                                student. Use this report to analyze MSG performance
        and Attendance by              by instructor for a specific date range. Can obtain a
        Instructor, EFL, Student       drilldown list of NRS students and their MSG status.
                                       Provides a breakdown of MSG performance by site
        Table 4 WIOA Local -   that programs can then drilldown by CRN and
AEL0335 Measurable Skill Gains student. Use this report to analyze MSG performance
        by Site, CRN, Student  by site for a specific date range. Can obtain a
                                       drilldown list of NRS students and their MSG status.
                                       Provides a breakdown of MSG performance by site
        Table 4 WIOA Local -   that programs can then drilldown by EFL and student.
AEL0216 Measurable Skill Gains Use this report to analyze MSG performance by site.
        by Site, EFL, Student  Can obtain a drilldown list of NRS students and their
                                       MSG status.
                                    Provides a breakdown of MSG performance for pre-
           Table 4B WIOA Local - and post-tested students that programs can drilldown
                                    by instructor and EFL. Use this report to analyze post-
AEL0215    Post-Tested Participants test rates and MSG performance for post-tested
           by Instructor, EFL       students by instructor. Can obtain a drilldown list of
                                    post-tested students by instructor and their MSG status.
                                       Provides a breakdown of MSG performance for pre-
        Table 4B WIOA Local - and post-tested students only. Use this report to
AEL0097 Post-Tested Participants analyze post-test rates and MSG performance for
        with all MSGs            post-tested students. Can obtain a drilldown list of
                                       post-tested students and their MSG status.
        Table 4C WIOA Local -
        Measurable Skill Gains         Provides a breakdown of MSG performance for
                                       distance education (>50% hours are proxy) students
AEL7019 (MSG) by Entry Level           by EFL. Can obtain a drilldown list of distance
        for Participants in            education students and their MSG status.
        Distance Education
                                       Provides a breakdown of NRS students by student
        Table 6 WIOA Local -           status, including employment, previous education,
AEL7012 Participant Status and         family literacy, workplace literacy, and corrections.
        Program Enrollment             Can obtain a drilldown list of NRS students and
                                       individual status designations.
        Table 7 WIOA Local -           Provides a breakdown of active and inactive staff
        Adult Education                roles and part-time/full-time status. Can obtain a
AEL0012                                drilldown of all staff and their position, years of
        Personnel by Function
        and Job Status                 experience, certification, personnel type, and status.

Sign-In Sheets

     Report           Report Name                  Description/Instructions
    Number
                  Sign In Sheet Daily    Provides a sign-in sheet that can be used for
AEL0074
                  by Instructor          one day.
                  Sign In Sheet
                                         Provides a sign-in sheet that can be used for
AEL0283           Weekly by Instructor   four days in a week.
                  4 Column
                  Sign In Sheet          Provides a sign-in sheet that can be used for
AEL0073                                  three days in a week.
                  Weekly by Instructor

System Level Reports
The following reports provide data for all adult education students in Georgia
and include reports available as of the latest publication date of the user guide.

  Report           Report Name                     Description/Instructions
 Number
           HSE Statewide History         Provides statewide count of GED and HiSET tests
AES7018                                  passed per subject, disagreggated by local org.
           Report
                                         Provides the total count of students enrolled in
           IET Enrollment and
AES7003                                  IET with over 0.25 hours by training provider, CRN,
           Credentials Statewide         Class Title, start and end date.
                                         Provides the count of Target-X applications
AES7027 Intake Application Report        received by local org.
                                         Provides a breakdown of the primary indicators
           Joint Report – Participant
N/A                                      of performance by age, race/ethnicity, and sex
           Characteristics (p.1)         for all periods of participation in a report year.
                                         Provides a breakdown of the primary indicators
           Joint Report Barriers to      of performance by barriers to employment
N/A                                      categories for all periods of participation in a
           Employment (p.2)
                                         report year.
                                         Provides a breakdown of credential attainment
           Joint Report Credential
N/A                                      for relevant periods of participation in a report
           Attainment (p.3)              year.
           Joint Report Measurable       Provides a breakdown of MSG achievement for
N/A                                      relevant periods of participation in a report year.
           Skill Gains (p.4)
                                         Provides count of NRS students with MSG by
AES0500 MSG Report                       MSG type.
        Table 1 WIOA - Entering
                                    Provides a breakdown of NRS students by EFL,
AES0019 Educational Functioning     race/ethnicity, and sex.
        Level, Ethnicity and Gender

        Table 10 WIOA - Outcome
        Achievement for              Provides a breakdown of the primary indicators
AES0029
        Participants in Correctional of performance for NRS corrections participants.
        Education Programs
        Table 11 WIOA - Outcome
        Achievement for
                                         Provides a breakdown of the primary indicators
AES0342 Participants in Integrated       of performance for NRS IET participants.
        Education and Training
        Programs
          Table 2 WIOA - Enrollment      Provides a breakdown of NRS students by
AES0020                                  race/ethnicity, sex, and age.
          by Age, Ethnicity, and Sex
        Table 2A WIOA - Reportable Provides a breakdown of students with less than
AES0339 Individuals by Age,        12 contact hours by race/ethnicity, sex, and
        Ethnicity, and Sex         age.
                                         Provides a breakdown of NRS students by
        Table 3 WIOA - Enrollment        program type (ABE, ASE, ESL, IELCE, IET) and
AES0021
        by Program Type and Age          age. Use this report to determine the number of
                                         IET NRS students enrolled in the state.
          Table 4 WIOA - Measurable Provides a breakdown of MSG performance by
AES0022
          Skill Gains by Entry Level EFL for all NRS students in the state.

        Table 4 WIOA Local -             Provides each program’s local Table 4 report on
        Measurable Skill Gains and       a single page. Note: For accurate historical
AEL0008
        Attendance by Org Single         comparisons, programs should archive copies of
        Page                             this report over time.

        Table 4A WIOA -                  Provides a breakdown of EFL gains (pre/post-
AES0340 Educational Functioning          testing or transition to postsecondary) by EFL for
        Level Gain                       NRS students in the state.
                                         Provides a breakdown of EFL gains for pre- and
AES0023 Table 4B WIOA                    post-tested NRS participants in the state.
        Table 4C WIOA -
        Measurable Skill Gains           Provides a breakdown of MSG performance by
AES0293 (MSG) by Entry Level for         EFL for all NRS distance education students in the
        Participants in Distance         state.
        Education
                                         Provides a breakdown of the employment and
        Table 5 WIOA - Primary
AES0024                                  credential primary indicators of performance for
        Indicators of Performance        NRS participants in the state.
        Table 5A WIOA - Primary
                                         Provides a breakdown of the employment and
        Indicators of Performance
AES0296                                  credential primary indicators of performance for
        for Participants in Distance     NRS distance education participants in the state.
        Education

        Table 6 WIOA - Participant      Provides a breakdown of participant status for
                                        NRS participants, including employment status,
AES0025 Status and Program              highest level of education, and corrections
        Enrollment                      information.
        Table 7 WIOA - Adult            Provides a breakdown of adult education
AES0026 Education Personnel by          personnel by job function, years of experience,
        Function and Job Status         and certification.

        Table 9 WIOA - Outcome
        Achievement for
                                        Provides a breakdown of the primary indicators
AES0341 Participants in Integrated      of performance for NRS IELCE participants.
        English Literacy and Civics
        Education
        Table 8 WIOA - Outcomes         Provides a breakdown of employment and
AES7016 for Participants in Family      credential primary indicators for student
        Literacy Programs               participants enrolled in Family Literacy.
                                        Provides the total count of students with at least
          Unduplicated Student
AES0001                                 0.25 hours of attendance for the state and by
          Count                         local program.

        Unduplicated Student            Provides the total count of students and
                                        distance education students with at least 0.25
AES0006 Count by Distance               hours of attendance for the state and by local
        Education Status                program.

OAE will continue to update this list as reports are developed.

GALIS Report Feedback and Data Requests

To provide feedback on existing reports or request new reports for future
consideration, submit your request to research@tcsg.edu. TCSG ITDR and OAE
will consider all requests on a case-by-case basis.

If you have an ad hoc data request, contact Director of Research and Impact,
Rosaline Tio, at rtio@tcsg.edu. OAE will work with ITDR to determine if the ad hoc
data request can be addressed within the requested time frame.

## Curator notes

Text extracted with pdftotext -layout (page headers, footers and column layout kept as extracted; form feeds and trailing spaces removed; ligature glyphs such as fi and fl written as their letters).
