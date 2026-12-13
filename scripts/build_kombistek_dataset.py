"""Build the Kombistek dataset from the BRP outline and public sources."""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import jsonschema

SCRIPTS_DIR = str(Path(__file__).resolve().parent)
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from _topic_labels import normalize_course

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "data" / "courses" / "course.schema.json"
OUTPUT = ROOT / "data" / "courses" / "kombistek.json"

SAYLOR = "https://saylordotorg.github.io/text_business-communication-for-success/"
CH1 = SAYLOR + "s05-effective-business-communicati.html"
CH5 = SAYLOR + "s09-writing-preparation.html"
CH6 = SAYLOR + "s10-writing.html"
CH7 = SAYLOR + "s11-revising-and-presenting-your-w.html"
CH8 = SAYLOR + "s12-feedback-in-the-writing-proces.html"
CH9_EMAIL = SAYLOR + "s13-01-text-e-mail-and-netiquette.html"
CH9_MEMO = SAYLOR + "s13-02-memorandums-and-letters.html"
CH9_PROPOSAL = SAYLOR + "s13-03-business-proposal.html"
CH9_REPORT = SAYLOR + "s13-04-report.html"
CH9_RESUME = SAYLOR + "s13-05-resume.html"
CH9_SALES = SAYLOR + "s13-06-sales-message.html"
CH10 = SAYLOR + "s14-developing-business-presentati.html"
CH11_VISUALS = SAYLOR + "s15-04-visual-aids.html"
CH12 = SAYLOR + "s16-organization-and-outlines.html"
CH14 = SAYLOR + "s18-presentations-to-persuade.html"
CH15 = SAYLOR + "s19-business-presentations-in-acti.html"
CH15_VIRAL = SAYLOR + "s19-09-viral-messages.html"
CH16_INTERVIEWS = SAYLOR + "s20-05-rituals-of-conversation-and-in.html"
CH17 = SAYLOR + "s21-negative-news-and-crisis-commu.html"
CH7_EVALUATION = SAYLOR + "s11-04-evaluating-the-work-of-others.html"
CH5_SOURCES = SAYLOR + "s09-04-ethics-plagiarism-and-reliable.html"

PURDUE_RESUMES = (
    "https://owl.purdue.edu/owl/job_search_writing/resumes_and_vitas/index.html"
)
PURDUE_CV = (
    "https://owl.purdue.edu/owl/job_search_writing/resumes_and_vitas/"
    "writing_the_cv.html"
)
PURDUE_RESUME_WORKSHOP = (
    "https://owl.purdue.edu/owl/job_search_writing/resumes_and_vitas/"
    "resume_workshop/index.html"
)
PURDUE_SAMPLE_RESUMES = (
    "https://owl.purdue.edu/owl/job_search_writing/resumes_and_vitas/"
    "sample_resumes/index.html"
)
PURDUE_OWL = "https://owl.purdue.edu/owl/purdue_owl.html"
GOOGLE_TECH_WRITING = "https://developers.google.com/tech-writing"
GOOGLE_TECH_WRITING_LARGE_DOCS = (
    "https://developers.google.com/tech-writing/two/large-docs"
)
GSU_AI = (
    "https://sites.gsu.edu/lt8000-2020/instructional-design-cases-in-various-settings/"
    "sp-2026-the-use-of-ai-in-business-communication-education-t-forbes"
)

VIDEOS = (
    (
        "kombistek-video-recipe",
        "The recipe for great communication",
        "https://www.youtube.com/watch?v=qFWsTsvJ8Xw",
    ),
    (
        "kombistek-video-improve",
        "How to improve your Business Communication?",
        "https://www.youtube.com/watch?v=SSgOiUNxlOA",
    ),
    (
        "kombistek-video-nonverbal",
        "Verbal and Non-verbal Communications",
        "https://www.youtube.com/watch?v=Nhg1_6NdDfo",
    ),
    (
        "kombistek-video-completing",
        "Completing business messages",
        "https://www.youtube.com/watch?v=TYRFa8mc-lw",
    ),
    (
        "kombistek-video-social",
        "How to use social media for business",
        "https://www.youtube.com/watch?v=rKtijMCqmvM",
    ),
    (
        "kombistek-video-email",
        "Writing an effective business email",
        "https://www.youtube.com/watch?v=amJZXjxnhTI",
    ),
    (
        "kombistek-video-persuasive",
        "Writing persuasive messages",
        "https://www.youtube.com/watch?v=3tdCt2cJxco",
    ),
    (
        "kombistek-video-research",
        "Finding and evaluating sources",
        "https://youtu.be/6aQngN8ml9o",
    ),
    (
        "kombistek-video-report-planning",
        "Part A Understanding and Planning Reports and Proposals -1",
        "https://youtu.be/rvgTfmnoJ3o",
    ),
    (
        "kombistek-video-reports",
        "Writing Proposals",
        "https://youtu.be/moJNIbsjgI4",
    ),
    (
        "kombistek-video-presentations",
        "31 Creative Presentation Ideas to Delight Your Audience",
        "https://youtu.be/BuB7IhWZnJs",
    ),
    (
        "kombistek-video-enhancing",
        "Statistics 101 - Data Visualization",
        "https://youtu.be/SKv7xUvJSpk",
    ),
    (
        "kombistek-video-careers",
        "How to write a powerful CV",
        "https://youtu.be/uG2aEh5xBJE",
    ),
    (
        "kombistek-video-interviewing",
        "Chapter 14: Applying and Interviewing For Employment",
        "https://youtu.be/KdXxGicdFe0",
    ),
)

VIDEO_BY_URL = {url: video_id for video_id, _, url in VIDEOS}

COURSE = {
    "id": "kombistek",
    "code": "CSIM603291",
    "name": "Business and Technical Communication",
    "name_id": "Komunikasi Bisnis dan Teknis",
    "term": "Odd Semester 2026/2027",
    "reviewed_on": "2026-12-03",
    "source_scope_label": (
        "BRP Kombistek 2026, weekly schedule, and public Study sources. "
        "Local lecture files are mapped only as unpublished material pointers."
    ),
    "audit_status": "Not Audited",
    "publication_status": "pending_confirmation",
    "data_tier": "development_unverified",
    "unassigned_materials": [],
    "bibliography": [
        {
            "id": "saylor-bcs",
            "kind": "open_textbook",
            "title": "Business Communication for Success",
            "authors": ["Scott McLean"],
            "year": 2012,
            "publisher": "Saylor Academy",
            "url": SAYLOR,
            "publication_ready": True,
        },
        {
            "id": "purdue-owl",
            "kind": "website",
            "title": "Purdue Online Writing Lab",
            "authors": ["Purdue University"],
            "publisher": "Purdue University",
            "url": PURDUE_OWL,
            "publication_ready": True,
        },
        {
            "id": "tamu-writing-center",
            "kind": "website",
            "title": "University Writing Center",
            "authors": ["Texas A&M University"],
            "publisher": "Texas A&M University",
            "url": "https://writingcenter.tamu.edu/",
            "publication_ready": True,
        },
        {
            "id": "google-search-help",
            "kind": "documentation",
            "title": "Google Search Help",
            "publisher": "Google",
            "url": "https://support.google.com/websearch/",
            "publication_ready": True,
        },
        {
            "id": "google-tech-writing",
            "kind": "course_notes",
            "title": "Technical Writing Courses",
            "authors": ["Google"],
            "publisher": "Google for Developers",
            "url": GOOGLE_TECH_WRITING,
            "publication_ready": True,
        },
        {
            "id": "kombistek-ai-case",
            "kind": "website",
            "title": "AI in business communication education",
            "authors": [
                "Tamás Kökuti",
                "László Balázs",
                "István András",
                "Mónika Rajcsányi-Molnár",
            ],
            "publisher": "Georgia State University",
            "url": GSU_AI,
            "publication_ready": True,
        },
        {
            "id": "bovee-thill",
            "kind": "book",
            "title": "Business Communication Today",
            "authors": ["Courtland Bovee", "John Thill"],
            "edition": "14th",
            "year": 2018,
            "publisher": "Pearson",
            "url": "https://isbnsearch.org/isbn/9780134562186",
            "publication_ready": False,
        },
        {
            "id": "lindsell-roberts-ai",
            "kind": "book",
            "title": "Business Writing with AI",
            "authors": ["S. Lindsell-Roberts"],
            "year": 2024,
            "publisher": "John Willey & Sons",
            "publication_ready": False,
        },
    ]
    + [
        {
            "id": video_id,
            "kind": "video",
            "title": title,
            "publisher": "YouTube",
            "url": url,
            "publication_ready": True,
        }
        for video_id, title, url in VIDEOS
    ],
}

TOPICS = (
    {
        "id": "kombistek-w01-foundations",
        "week": 1,
        "sub_cpmk": "Sub-CPMK 1",
        "title": "Foundations of business communication and AI",
        "material": "Foundations of business communication and AI",
    },
    {
        "id": "kombistek-w02-writing-process",
        "week": 2,
        "sub_cpmk": "Sub-CPMK 1",
        "title": "The three-step writing process",
        "material": "The three-step writing process",
    },
    {
        "id": "kombistek-w03-completing-messages",
        "week": 3,
        "sub_cpmk": "Sub-CPMK 1",
        "title": "Planning and completing business messages",
        "material": "Planning and completing business messages",
        "provenance": "BRP and schedule. Quiz week, writing-process topic retained.",
    },
    {
        "id": "kombistek-w04-business-messages",
        "week": 4,
        "sub_cpmk": "Sub-CPMK 3",
        "title": "Guest lecture: digital and social media",
        "material": "Guest lecture: digital and social media",
        "provenance": (
            "BRP week 4 lists a guest lecture on 16 September 2026 with "
            "[1] Ch 7-8, covering digital and social media."
        ),
    },
    {
        "id": "kombistek-w05-digital-media",
        "week": 5,
        "sub_cpmk": "Sub-CPMK 2",
        "title": "Digital, social, and visual media",
        "material": "Digital, social, and visual media",
    },
    {
        "id": "kombistek-w06-brief-messages",
        "week": 6,
        "sub_cpmk": "Sub-CPMK 3",
        "title": "Brief messages",
        "material": "Brief messages",
    },
    {
        "id": "kombistek-w07-persuasive-messages",
        "week": 7,
        "sub_cpmk": "Sub-CPMK 3",
        "title": "Quiz 2 and material review",
        "material": "Quiz 2 and material review",
        "provenance": (
            "BRP week 7 lists Kuis 2 on 6 October 2026 with [1] Ch 11-12 "
            "and a review of the earlier weeks."
        ),
    },
    {
        "id": "kombistek-w09-reports-research",
        "week": 9,
        "sub_cpmk": "Sub-CPMK 4",
        "title": "Reports and proposals",
        "material": "Reports and proposals",
        "provenance": "BRP week 9 covers Reports and Proposal with [1] Ch 13.",
    },
    {
        "id": "kombistek-w10-writing-reports",
        "week": 10,
        "sub_cpmk": "Sub-CPMK 4",
        "title": "Writing and completing reports and proposals",
        "material": "Writing and completing reports and proposals",
    },
    {
        "id": "kombistek-w11-presentations",
        "week": 11,
        "sub_cpmk": "Sub-CPMK 5",
        "title": "Developing and delivering business presentations",
        "material": "Developing and delivering business presentations",
    },
    {
        "id": "kombistek-w12-employment",
        "week": 12,
        "sub_cpmk": "Sub-CPMK 6",
        "title": "Employment messages and interviews",
        "material": "Employment messages and interviews",
    },
    {
        "id": "kombistek-w13-cv-interview",
        "week": 13,
        "sub_cpmk": "Sub-CPMK 6",
        "title": "CV and interview preparation",
        "material": "CV and interview preparation",
        "provenance": "BRP and schedule. Quiz and review week, CV topic retained.",
    },
    {
        "id": "kombistek-w14-proposal-presentation",
        "week": 14,
        "sub_cpmk": "Sub-CPMK 6",
        "title": "Business proposal presentation",
        "material": "Business proposal presentation",
        "provenance": "BRP and schedule, weeks 14-15, final presentation.",
    },
    {
        "id": "kombistek-w15-presentation-review",
        "week": 15,
        "sub_cpmk": "Sub-CPMK 6",
        "title": "Presentation feedback and reflection",
        "material": "Presentation feedback and reflection",
        "provenance": "BRP and schedule, weeks 14-15, final presentation.",
    },
)

TOPIC_LABELS_ID = {
    "kombistek-w01-foundations": "Fondasi komunikasi bisnis dan AI",
    "kombistek-w02-writing-process": "Proses menulis tiga tahap",
    "kombistek-w03-completing-messages": "Merencanakan dan menyelesaikan pesan bisnis",
    "kombistek-w04-business-messages": "Kuliah tamu: media digital dan sosial",
    "kombistek-w05-digital-media": "Media digital, sosial, dan visual",
    "kombistek-w06-brief-messages": "Pesan singkat",
    "kombistek-w07-persuasive-messages": "Kuis 2 dan tinjauan materi",
    "kombistek-w09-reports-research": "Laporan dan proposal",
    "kombistek-w10-writing-reports": "Menulis dan menyelesaikan laporan dan proposal",
    "kombistek-w11-presentations": "Mengembangkan dan menyampaikan presentasi bisnis",
    "kombistek-w12-employment": "Pesan lamaran kerja dan wawancara",
    "kombistek-w13-cv-interview": "Persiapan CV dan wawancara",
    "kombistek-w14-proposal-presentation": "Presentasi proposal bisnis",
    "kombistek-w15-presentation-review": "Umpan balik dan refleksi presentasi",
}

TOPIC_LABELS_EN = {
    "kombistek-w04-business-messages": "Guest lecture: digital and social media",
    "kombistek-w07-persuasive-messages": "Quiz 2 and material review",
    "kombistek-w09-reports-research": "Reports and proposals",
}

EDGES = (
    ("kombistek-w01-foundations", "kombistek-w02-writing-process"),
    ("kombistek-w02-writing-process", "kombistek-w03-completing-messages"),
    ("kombistek-w01-foundations", "kombistek-w04-business-messages"),
    ("kombistek-w02-writing-process", "kombistek-w05-digital-media"),
    ("kombistek-w04-business-messages", "kombistek-w06-brief-messages"),
    ("kombistek-w06-brief-messages", "kombistek-w07-persuasive-messages"),
    ("kombistek-w03-completing-messages", "kombistek-w09-reports-research"),
    ("kombistek-w09-reports-research", "kombistek-w10-writing-reports"),
    ("kombistek-w10-writing-reports", "kombistek-w11-presentations"),
    ("kombistek-w11-presentations", "kombistek-w12-employment"),
    ("kombistek-w12-employment", "kombistek-w13-cv-interview"),
    ("kombistek-w11-presentations", "kombistek-w14-proposal-presentation"),
    ("kombistek-w14-proposal-presentation", "kombistek-w15-presentation-review"),
)


def reading(
    item_id: str,
    title: str,
    locator: str,
    url: str,
    note: str,
    bibliography_id: str = "saylor-bcs",
) -> dict:
    return {
        "id": item_id,
        "title": title,
        "bibliography_id": bibliography_id,
        "locator": locator,
        "url": url,
        "note": note,
        "publication_ready": True,
    }


def exercise(
    item_id: str,
    title: str,
    locator: str,
    url: str,
    note: str,
    bibliography_id: str = "saylor-bcs",
    kind: str = "textbook",
) -> dict:
    return {
        "id": item_id,
        "title": title,
        "kind": kind,
        "bibliography_id": bibliography_id,
        "locator": locator,
        "url": url,
        "note": note,
        "publication_ready": True,
    }


def recommended(
    item_id: str,
    title: str,
    url: str,
    note: str,
    bibliography_id: str | None = None,
) -> dict:
    return {
        "id": item_id,
        "title": title,
        "bibliography_id": bibliography_id or VIDEO_BY_URL[url],
        "url": url,
        "note": note,
        "publication_ready": True,
    }


STUDY = {
    "kombistek-w01-foundations": {
        "readings": [
            reading(
                "kombistek-w01-read-foundations",
                "Why business communication matters",
                "Chapter 1, Sections 1.1-1.2",
                CH1,
                "Connect communication skills to credibility and career outcomes.",
            ),
            reading(
                "kombistek-w01-read-context",
                "Communication context and professional responsibilities",
                "Chapter 1, Sections 1.3-1.4",
                CH1,
                "Compare communication contexts and the responsibilities of a "
                "communicator.",
            ),
            reading(
                "kombistek-w01-read-ai",
                "Artificial intelligence in business communication",
                "Case overview",
                GSU_AI,
                "Review how generative AI changes drafting, revision, and audience "
                "analysis.",
                bibliography_id="kombistek-ai-case",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w01-ex-communication-model",
                "Communication model exercises",
                "Section 1.2 Exercises",
                CH1,
                "Identify the components and models of communication.",
            ),
            exercise(
                "kombistek-w01-ex-responsibilities",
                "Professional communicator exercises",
                "Section 1.4 Exercises",
                CH1,
                "Apply preparation, organization, clarity, and ethics to a message.",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w01-rec-recipe",
                "The recipe for great communication",
                "https://www.youtube.com/watch?v=qFWsTsvJ8Xw",
                "Use the video as a short introduction to the course theme.",
            ),
            recommended(
                "kombistek-w01-rec-improve",
                "How to improve your Business Communication?",
                "https://www.youtube.com/watch?v=SSgOiUNxlOA",
                "Use the BRP video to frame the course's communication goals.",
            ),
        ],
    },
    "kombistek-w02-writing-process": {
        "readings": [
            reading(
                "kombistek-w02-read-preparation",
                "Planning checklist for business messages",
                "Chapter 5, Sections 5.1-5.2",
                CH5,
                "Plan purpose, audience, channel, and timing before drafting.",
            ),
            reading(
                "kombistek-w02-read-drafting",
                "Organizing and drafting the message",
                "Chapter 6, Sections 6.1-6.2",
                CH6,
                "Use organization and writing style to draft a business message.",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w02-ex-planning",
                "Planning checklist exercises",
                "Section 5.2 Exercises",
                CH5,
                "Build a planning checklist for a real message.",
            ),
            exercise(
                "kombistek-w02-ex-drafting",
                "Drafting and organization exercises",
                "Section 6.1 Exercises",
                CH6,
                "Draft and organize a message for a selected audience.",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w02-rec-invention",
                "Invention: starting the writing process",
                (
                    "https://owl.purdue.edu/owl/general_writing/"
                    "the_writing_process/invention_starting_the_writing_process.html"
                ),
                (
                    "Use prewriting questions and strategies to turn a vague "
                    "assignment into a plan."
                ),
                bibliography_id="purdue-owl",
            ),
        ],
    },
    "kombistek-w03-completing-messages": {
        "readings": [
            reading(
                "kombistek-w03-read-revision",
                "Revising business messages",
                "Chapter 7, Sections 7.1-7.2",
                CH7,
                "Revise content, style, and mechanics before delivery.",
            ),
            reading(
                "kombistek-w03-read-feedback",
                "Feedback in the writing process",
                "Chapter 8, Sections 8.1-8.3",
                CH8,
                "Use feedback to improve a message before it is sent.",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w03-ex-revision",
                "Revision and proofreading exercises",
                "Section 7.2 Exercises",
                CH7,
                "Revise a draft for clarity, tone, and correctness.",
            ),
            exercise(
                "kombistek-w03-ex-feedback",
                "Feedback and research exercises",
                "Section 8.2 Exercises",
                CH8,
                "Compare qualitative and quantitative feedback.",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w03-rec-completing",
                "Completing business messages",
                "https://www.youtube.com/watch?v=TYRFa8mc-lw",
                "Review the completing stage before the first graded message.",
            ),
            recommended(
                "kombistek-w03-rec-clarity",
                "Revising for concision and clarity",
                (
                    "https://owl.purdue.edu/owl/subject_specific_writing/"
                    "professional_technical_writing/revision_in_business_writing/"
                    "revising_for_clarity.html"
                ),
                "Cut wordy phrasing and tighten sentences before you proofread.",
                bibliography_id="purdue-owl",
            ),
            recommended(
                "kombistek-w03-rec-proofreading",
                "Finding common errors",
                (
                    "https://owl.purdue.edu/owl/general_writing/"
                    "the_writing_process/proofreading/proofreading_for_errors.html"
                ),
                "Check the draft for common grammar and punctuation errors.",
                bibliography_id="purdue-owl",
            ),
        ],
    },
    "kombistek-w04-business-messages": {
        "readings": [
            reading(
                "kombistek-w04-read-digital",
                "Text, email, and netiquette",
                "Chapter 9, Section 9.1",
                CH9_EMAIL,
                "Choose digital channels and follow professional netiquette.",
            ),
            reading(
                "kombistek-w04-read-social",
                "Viral messages and social networks",
                "Chapter 15, Section 15.9",
                CH15_VIRAL,
                "Examine how social messages spread and how to plan them.",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w04-ex-digital",
                "Digital channel etiquette exercises",
                "Section 9.1 Exercises",
                CH9_EMAIL,
                "Rewrite short digital messages for clarity and tone.",
            ),
            exercise(
                "kombistek-w04-ex-social",
                "Social media message exercises",
                "Section 15.9 Exercises",
                CH15_VIRAL,
                "Plan a short social media message for a business audience.",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w04-rec-social",
                "How to use social media for business",
                "https://www.youtube.com/watch?v=rKtijMCqmvM",
                "Review how businesses use social media for marketing.",
            ),
            recommended(
                "kombistek-w04-rec-nonverbal",
                "Verbal and Non-verbal Communications",
                "https://www.youtube.com/watch?v=Nhg1_6NdDfo",
                "Watch the delivery cues that make a live lecture effective.",
            ),
        ],
    },
    "kombistek-w05-digital-media": {
        "readings": [
            reading(
                "kombistek-w05-read-digital",
                "Text, email, and netiquette",
                "Chapter 9, Section 9.1",
                CH9_EMAIL,
                "Choose digital channels and follow professional netiquette.",
            ),
            reading(
                "kombistek-w05-read-visual",
                "Visual aids for communication",
                "Chapter 11, Section 11.4",
                CH11_VISUALS,
                "Select visual aids that clarify rather than decorate.",
            ),
            reading(
                "kombistek-w05-read-social",
                "Viral messages and social networks",
                "Chapter 15, Section 15.9",
                CH15_VIRAL,
                "Examine how social messages spread and how to plan them.",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w05-ex-digital",
                "Digital channel etiquette exercises",
                "Section 9.1 Exercises",
                CH9_EMAIL,
                "Rewrite short digital messages for clarity and tone.",
            ),
            exercise(
                "kombistek-w05-ex-visual",
                "Visual aid design exercises",
                "Section 11.4 Exercises",
                CH11_VISUALS,
                "Evaluate a visual aid for relevance and legibility.",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w05-rec-social",
                "How to use social media for business",
                "https://www.youtube.com/watch?v=rKtijMCqmvM",
                "Review how businesses use social media for marketing.",
            ),
            recommended(
                "kombistek-w05-rec-illustrating",
                "Illustrating",
                "https://developers.google.com/tech-writing/two/illustrations",
                (
                    "Choose figures that carry meaning and keep labels simple "
                    "and consistent."
                ),
                bibliography_id="google-tech-writing",
            ),
        ],
    },
    "kombistek-w06-brief-messages": {
        "readings": [
            reading(
                "kombistek-w06-read-memos",
                "Memorandums and letters",
                "Chapter 9, Section 9.2",
                CH9_MEMO,
                "Compare memo and letter formats for routine messages.",
            ),
            reading(
                "kombistek-w06-read-sales",
                "Sales messages",
                "Chapter 9, Section 9.6",
                CH9_SALES,
                "Adapt a brief message for a persuasive sales purpose.",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w06-ex-memos",
                "Memo and letter exercises",
                "Section 9.2 Exercises",
                CH9_MEMO,
                "Draft a memo and a letter for the same business situation.",
            ),
            exercise(
                "kombistek-w06-ex-sales",
                "Sales message exercises",
                "Section 9.6 Exercises",
                CH9_SALES,
                "Adapt a brief message for a persuasive sales purpose.",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w06-rec-email",
                "Writing an effective business email",
                "https://www.youtube.com/watch?v=amJZXjxnhTI",
                "Use the email checklist before the brief message assignment.",
            ),
            recommended(
                "kombistek-w06-rec-memo",
                "Parts of a memo",
                (
                    "https://owl.purdue.edu/owl/subject_specific_writing/"
                    "professional_technical_writing/memos/parts_of_a_memo.html"
                ),
                (
                    "Compare the memo header and structure with the email "
                    "you already studied."
                ),
                bibliography_id="purdue-owl",
            ),
        ],
    },
    "kombistek-w07-persuasive-messages": {
        "readings": [
            reading(
                "kombistek-w07-read-negative",
                "Delivering negative news",
                "Chapter 17, Sections 17.1-17.2",
                CH17,
                "Plan a negative message that preserves the relationship.",
            ),
            reading(
                "kombistek-w07-read-persuasion",
                "Principles of persuasion",
                "Chapter 14, Sections 14.1-14.2",
                CH14,
                (
                    "Identify the principles behind a persuasive appeal. "
                    "The principles transfer to written messages."
                ),
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w07-ex-negative",
                "Negative news message exercises",
                "Section 17.1 Exercises",
                CH17,
                "Draft a negative message with a clear explanation and next step.",
            ),
            exercise(
                "kombistek-w07-ex-persuasion",
                "Persuasion principles exercises",
                "Section 14.2 Exercises",
                CH14,
                "Analyze a persuasive message against the principles of persuasion.",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w07-rec-persuasive",
                "Writing persuasive messages",
                "https://www.youtube.com/watch?v=3tdCt2cJxco",
                "Compare persuasive techniques before the message assignment.",
            ),
            recommended(
                "kombistek-w07-rec-positives",
                "Accentuating the positives",
                (
                    "https://owl.purdue.edu/owl/subject_specific_writing/"
                    "professional_technical_writing/"
                    "accentuating_the_positives.html"
                ),
                "Word a negative message so the reader keeps a clear next step.",
                bibliography_id="purdue-owl",
            ),
            recommended(
                "kombistek-w07-rec-rhetoric",
                "Using rhetorical strategies for persuasion",
                (
                    "https://owl.purdue.edu/owl/general_writing/"
                    "academic_writing/establishing_arguments/"
                    "rhetorical_strategies.html"
                ),
                (
                    "Review ethos, pathos, and logos before analyzing a "
                    "persuasive message."
                ),
                bibliography_id="purdue-owl",
            ),
        ],
    },
    "kombistek-w09-reports-research": {
        "readings": [
            reading(
                "kombistek-w09-read-research",
                "Research and investigation",
                "Chapter 5, Sections 5.3 and 5.5",
                CH5,
                "Narrow a topic, plan the investigation, and organize findings.",
            ),
            reading(
                "kombistek-w09-read-sources",
                "Evaluating sources and avoiding plagiarism",
                "Chapter 5, Section 5.4",
                CH5_SOURCES,
                "Judge a source for authority, accuracy, and relevance.",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w09-ex-research",
                "Research planning exercises",
                "Section 5.3 Exercises",
                CH5,
                "Turn a broad topic into a focused research plan.",
            ),
            exercise(
                "kombistek-w09-ex-sources",
                "Source evaluation exercises",
                "Section 5.4 Exercises",
                CH5_SOURCES,
                "Judge a source for authority, accuracy, and relevance.",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w09-rec-finding",
                "Finding and evaluating sources",
                "https://youtu.be/6aQngN8ml9o",
                "Use the video as a walkthrough before the analytical report.",
            ),
            recommended(
                "kombistek-w09-rec-planning",
                "Part A Understanding and Planning Reports and Proposals -1",
                "https://youtu.be/rvgTfmnoJ3o",
                "Plan the report before drafting, as the BRP week 9 topic requires.",
            ),
            recommended(
                "kombistek-w09-rec-evaluating",
                "Evaluating sources: general guidelines",
                (
                    "https://saylordotorg.github.io/text_business-communication-for-success/"
                    "s09-04-ethics-plagiarism-and-reliable.html"
                ),
                "Apply a checklist for authority, accuracy, and currency.",
                bibliography_id="saylor-bcs",
            ),
            recommended(
                "kombistek-w09-rec-search",
                "Searching with a search engine",
                "https://support.google.com/websearch/answer/2466433",
                "Narrow a broad topic with modifiers before you search.",
                bibliography_id="google-search-help",
            ),
        ],
    },
    "kombistek-w10-writing-reports": {
        "readings": [
            reading(
                "kombistek-w10-read-proposals",
                "Business proposals",
                "Chapter 9, Section 9.3",
                CH9_PROPOSAL,
                "Identify the common elements of a business proposal.",
            ),
            reading(
                "kombistek-w10-read-reports",
                "Reports and report organization",
                "Chapter 9, Section 9.4",
                CH9_REPORT,
                "Choose an informational or analytical report structure.",
            ),
            reading(
                "kombistek-w10-read-tech-writing",
                "Organizing large documents",
                "Organizing large docs",
                GOOGLE_TECH_WRITING_LARGE_DOCS,
                "Apply document organization and drafting guidance to the report.",
                bibliography_id="google-tech-writing",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w10-ex-proposals",
                "Proposal writing exercises",
                "Section 9.3 Exercises",
                CH9_PROPOSAL,
                "Outline a proposal for a real business need.",
            ),
            exercise(
                "kombistek-w10-ex-reports",
                "Report organization exercises",
                "Section 9.4 Exercises",
                CH9_REPORT,
                "Organize findings into a report structure.",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w10-rec-reports",
                "Writing proposals",
                "https://youtu.be/moJNIbsjgI4",
                "Focus on proposal structure and pair it with the report reading.",
            ),
            recommended(
                "kombistek-w10-rec-documents",
                "Documents",
                "https://developers.google.com/tech-writing/one/documents",
                (
                    "Plan a document's scope and section order before drafting "
                    "the report."
                ),
                bibliography_id="google-tech-writing",
            ),
            recommended(
                "kombistek-w10-rec-abstracts",
                "Writing report abstracts",
                (
                    "https://owl.purdue.edu/owl/subject_specific_writing/"
                    "professional_technical_writing/"
                    "technical_reports_and_report_abstracts/index.html"
                ),
                (
                    "Compare informational and descriptive abstracts "
                    "before writing yours."
                ),
                bibliography_id="purdue-owl",
            ),
        ],
    },
    "kombistek-w11-presentations": {
        "readings": [
            reading(
                "kombistek-w11-read-development",
                "Developing a business presentation",
                "Chapter 10, Sections 10.1-10.3",
                CH10,
                "Choose a topic, find resources, and plan the presentation.",
            ),
            reading(
                "kombistek-w11-read-outline",
                "Organizing and outlining a presentation",
                "Chapter 12, Sections 12.4-12.6",
                CH12,
                "Build an outline with organizing principles and transitions.",
            ),
            reading(
                "kombistek-w11-read-visuals",
                "Visual aids for presentations",
                "Chapter 11, Section 11.4",
                CH11_VISUALS,
                "Design visual aids that support the presentation.",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w11-ex-development",
                "Presentation planning exercises",
                "Section 10.2 Exercises",
                CH10,
                "Turn a course topic into a presentation plan.",
            ),
            exercise(
                "kombistek-w11-ex-outline",
                "Presentation outline exercises",
                "Section 12.4 Exercises",
                CH12,
                "Create and test a presentation outline.",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w11-rec-developing",
                "31 creative presentation ideas",
                "https://youtu.be/BuB7IhWZnJs",
                "Use the examples to plan the presentation.",
            ),
            recommended(
                "kombistek-w11-rec-speaking-guide",
                "Delivering a presentation",
                (
                    "https://writingcenter.tamu.edu/guides/resources/"
                    "delivering-presentation.html"
                ),
                "Adapt space, voice, and slides to the room before you present.",
                bibliography_id="tamu-writing-center",
            ),
        ],
    },
    "kombistek-w12-employment": {
        "readings": [
            reading(
                "kombistek-w12-read-resume",
                "Resume sections and design",
                "Chapter 9, Section 9.5",
                CH9_RESUME,
                "Identify the sections and design choices of a scannable resume.",
            ),
            reading(
                "kombistek-w12-read-owl-resume",
                "Resumes and CVs",
                "Resumes and CVs",
                PURDUE_RESUMES,
                "Browse the resume and CV resources before drafting.",
                bibliography_id="purdue-owl",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w12-ex-resume",
                "Resume writing exercises",
                "Section 9.5 Exercises",
                CH9_RESUME,
                "Draft resume content for a target role.",
            ),
            exercise(
                "kombistek-w12-ex-owl-workshop",
                "Resume workshop",
                "Resume Workshop",
                PURDUE_RESUME_WORKSHOP,
                "Review and revise a resume against the workshop checklist.",
                bibliography_id="purdue-owl",
                kind="practice_set",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w12-rec-careers",
                "How to write a powerful CV",
                "https://youtu.be/uG2aEh5xBJE",
                "Connect the CV to the wider job search.",
            ),
            recommended(
                "kombistek-w12-rec-cover-letter",
                "Quick content tips for cover letters",
                (
                    "https://owl.purdue.edu/owl/job_search_writing/"
                    "job_search_letters/cover_letters_1_quick_tips/"
                    "quick_content_tips.html"
                ),
                "Match each cover letter paragraph to the employer's needs.",
                bibliography_id="purdue-owl",
            ),
            recommended(
                "kombistek-w12-rec-thank-you",
                "Thank you letters",
                (
                    "https://owl.purdue.edu/owl/job_search_writing/"
                    "job_search_letters/letters_concerning_employment/"
                    "thank_you_letters.html"
                ),
                "Thank references and placement contacts who helped with your job "
                "search.",
                bibliography_id="purdue-owl",
            ),
        ],
    },
    "kombistek-w13-cv-interview": {
        "readings": [
            reading(
                "kombistek-w13-read-cv",
                "Writing the curriculum vitae",
                "Writing the Curriculum Vitae",
                PURDUE_CV,
                "Distinguish a CV from a resume and plan the sections.",
                bibliography_id="purdue-owl",
            ),
            reading(
                "kombistek-w13-read-interviews",
                "Rituals of conversation and interviews",
                "Chapter 16, Section 16.5",
                CH16_INTERVIEWS,
                "Prepare for the structure and expectations of an interview.",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w13-ex-interviews",
                "Interview preparation exercises",
                "Section 16.5 Exercises",
                CH16_INTERVIEWS,
                "Plan answers for common interview questions.",
            ),
            exercise(
                "kombistek-w13-ex-sample-resumes",
                "Sample resume review",
                "Sample Resumes",
                PURDUE_SAMPLE_RESUMES,
                "Browse the sample resumes and identify effective choices.",
                bibliography_id="purdue-owl",
                kind="practice_set",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w13-rec-interviewing",
                "Chapter 14: Applying and Interviewing For Employment",
                "https://youtu.be/KdXxGicdFe0",
                "Plan answers with the STAR method before the mock interview.",
            ),
            recommended(
                "kombistek-w13-rec-interview-prep",
                "Preparing for a job interview",
                (
                    "https://owl.purdue.edu/owl/job_search_writing/"
                    "skilled_labor_job_search_resources/interviews/"
                    "interviews_part_1.html"
                ),
                "Research the employer and rehearse answers before the interview.",
                bibliography_id="purdue-owl",
            ),
        ],
    },
    "kombistek-w14-proposal-presentation": {
        "readings": [
            reading(
                "kombistek-w14-read-persuasive-presentation",
                "Persuasive presentation functions",
                "Chapter 14, Sections 14.3-14.5",
                CH14,
                "Adapt a proposal to the audience and the persuasive purpose.",
            ),
            reading(
                "kombistek-w14-read-business-presentations",
                "Business presentations in action",
                "Chapter 15, Sections 15.1-15.5",
                CH15,
                "Compare formats for meetings, sound bites, and media appearances.",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w14-ex-persuasive",
                "Persuasive presentation exercises",
                "Section 14.5 Exercises",
                CH14,
                "Build a persuasive case for a proposal.",
            ),
            exercise(
                "kombistek-w14-ex-meetings",
                "Meeting and presentation exercises",
                "Section 15.3 Exercises",
                CH15,
                "Plan a short business presentation for a meeting.",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w14-rec-enhancing",
                "Statistics 101 - Data Visualization",
                "https://youtu.be/SKv7xUvJSpk",
                "Review data visualization choices before designing the proposal "
                "slides.",
            ),
        ],
    },
    "kombistek-w15-presentation-review": {
        "readings": [
            reading(
                "kombistek-w15-read-feedback",
                "Diverse forms of feedback",
                "Chapter 8, Sections 8.1-8.3",
                CH8,
                "Use peer and instructor feedback to improve a presentation.",
            ),
            reading(
                "kombistek-w15-read-evaluation",
                "Evaluating the work of others",
                "Chapter 7, Section 7.4",
                CH7_EVALUATION,
                "Apply the five evaluation steps to a peer's work.",
            ),
        ],
        "exercises": [
            exercise(
                "kombistek-w15-ex-feedback",
                "Feedback practice exercises",
                "Section 8.1 Exercises",
                CH8,
                "Write specific and actionable feedback for a draft.",
            ),
            exercise(
                "kombistek-w15-ex-evaluation",
                "Peer evaluation exercises",
                "Section 7.4 Exercises",
                CH7_EVALUATION,
                "Evaluate a peer's work against clear criteria.",
            ),
        ],
        "recommended": [
            recommended(
                "kombistek-w15-rec-peer-review",
                "Giving feedback for peer review",
                (
                    "https://owl.purdue.edu/owl/general_writing/"
                    "the_writing_process/feedback/"
                    "giving%20feedback_peer%20review.html"
                ),
                "Use the peer review questions to make feedback specific and "
                "actionable.",
                bibliography_id="purdue-owl",
            ),
        ],
    },
}


@normalize_course
def _build_normalized() -> dict:
    prerequisites: dict[str, list[str]] = defaultdict(list)
    for source, target in EDGES:
        prerequisites[target].append(source)

    nodes = []
    for topic in TOPICS:
        topic_id = topic["id"]
        material_key = f"material:{topic_id}"
        material_title = topic["material"]
        study = STUDY.get(topic_id)
        if study is None:
            raise ValueError(f"missing study content for {topic_id}")
        node = {
            "id": topic_id,
            "week": topic["week"],
            "sub_cpmk": topic["sub_cpmk"],
            "title": topic["title"],
            "display_title_id": TOPIC_LABELS_ID[topic_id],
            "prerequisites": prerequisites.get(topic_id, []),
            "reference": {
                "availability": "present",
                "audit_status": "Not Audited",
                "slide_file_titles": [],
                "slide_numbers_by_key": {},
                "question_codes": [],
                "provenance": topic.get(
                    "provenance",
                    (
                        "BRP and schedule. Local lecture material is recorded "
                        "as an unpublished pointer."
                    ),
                ),
                "location_label": "Kombistek course archive",
                "publication_ready": False,
                "material_keys": [material_key],
                "supporting_materials": [
                    {
                        "key": material_key,
                        "title": material_title,
                        "kind": "material",
                    }
                ],
            },
            "study": {
                "readings": study["readings"],
                "exercises": study["exercises"],
                "recommended": study["recommended"],
                "materials": [{"key": material_key, "publication_ready": False}],
            },
        }
        nodes.append(node)

    edges = [
        {
            "from": source,
            "to": target,
            "basis": "team_proposal_illustrative",
            "audit_status": "Not Audited",
        }
        for source, target in EDGES
    ]

    return {
        "schema_version": "1.0",
        "course": COURSE,
        "nodes": nodes,
        "edges": edges,
    }


def build() -> dict:
    dataset = _build_normalized()
    for node in dataset["nodes"]:
        label = TOPIC_LABELS_EN.get(node["id"])
        if label is not None:
            node["display_title"] = label
    return dataset


def main() -> None:
    dataset = build()
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    jsonschema.Draft202012Validator(
        schema, format_checker=jsonschema.FormatChecker()
    ).validate(dataset)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        json.dumps(dataset, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    readings = sum(len(node["study"]["readings"]) for node in dataset["nodes"])
    exercises = sum(len(node["study"]["exercises"]) for node in dataset["nodes"])
    recommended_items = sum(
        len(node["study"]["recommended"]) for node in dataset["nodes"]
    )
    print(
        f"wrote {OUTPUT} with {len(dataset['nodes'])} topics, "
        f"{len(dataset['edges'])} edges, {readings} readings, "
        f"{exercises} exercises, and {recommended_items} recommendations"
    )


if __name__ == "__main__":
    main()
