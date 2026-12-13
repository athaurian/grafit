"""Build the Manbis dataset from the BRP outline and public sources."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import jsonschema

SCRIPTS_DIR = str(Path(__file__).resolve().parent)
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from _topic_labels import normalize_course

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "data" / "courses" / "course.schema.json"
OUTPUT = ROOT / "data" / "courses" / "manbis.json"

COURSE = {
    "id": "manbis",
    "code": "CSIM601190",
    "name": "Business Management",
    "name_id": "Manajemen Bisnis",
    "term": "Odd Semester 2026/2027",
    "reviewed_on": "2026-12-03",
    "source_scope_label": "BRP and 2026/2027 lecture schedule, supplied "
    "slides, textbook excerpts, and practice inventory. Some decks "
    "carry 2025/2026 labels. Public Study links come from publisher "
    "pages. Cross-competency edges follow the BRP week order with "
    "one week 3 exception. Within-competency edges are editorial. "
    "No edge is an official prerequisite.",
    "audit_status": "Not Audited",
    "publication_status": "pending_confirmation",
    "data_tier": "development_unverified",
    "bibliography": [
        {
            "id": "nickels",
            "kind": "book",
            "title": "Understanding Business",
            "authors": ["William G. Nickels", "James M. McHugh", "Susan M. McHugh"],
            "edition": "14th",
            "year": 2024,
            "publisher": "McGraw Hill",
            "publication_ready": False,
        },
        {
            "id": "robbins",
            "kind": "book",
            "title": "Management",
            "authors": ["Stephen P. Robbins", "Mary Coulter"],
            "edition": "15th",
            "year": 2020,
            "publisher": "Pearson Education",
            "publication_ready": False,
        },
        {
            "id": "manbis-openstax-introduction-business",
            "kind": "open_textbook",
            "title": "Introduction to Business",
            "publisher": "OpenStax, Rice University",
            "publication_ready": True,
            "url": "https://openstax.org/books/introduction-business/pages/preface",
            "authors": [
                "Lawrence J. Gitman",
                "Carl McDaniel",
                "Amit Shah",
                "Monique Reece",
                "Linda Koffel",
                "Bethann Talsma",
                "James C. Hyatt",
            ],
            "year": 2018,
            "edition": "1st",
        },
        {
            "id": "manbis-openstax-introduction-business-2e",
            "kind": "open_textbook",
            "title": "Introduction to Business",
            "publisher": "OpenStax, Rice University",
            "publication_ready": True,
            "url": "https://openstax.org/books/introduction-business-2e/pages/preface",
            "authors": [
                "Lawrence J. Gitman",
                "Carl McDaniel",
                "Amit Shah",
                "Monique Reece",
                "Linda Koffel",
                "Bethann Talsma",
                "James C. Hyatt",
            ],
            "year": 2026,
            "edition": "2nd",
        },
        {
            "id": "manbis-openstax-principles-management",
            "kind": "open_textbook",
            "title": "Principles of Management",
            "publisher": "OpenStax, Rice University",
            "publication_ready": True,
            "url": "https://openstax.org/books/principles-management/pages/1-introduction",
            "authors": ["David S. Bright", "Anastasia H. Cortes"],
            "year": 2019,
        },
        {
            "id": "manbis-openstax-entrepreneurship",
            "kind": "open_textbook",
            "title": "Entrepreneurship",
            "publisher": "OpenStax, Rice University",
            "publication_ready": True,
            "url": "https://openstax.org/books/entrepreneurship/pages/1-introduction",
            "authors": ["Michael Laverty", "Chris Littel"],
            "year": 2020,
        },
        {
            "id": "manbis-openstax-principles-financial-accounting",
            "kind": "open_textbook",
            "title": "Principles of Accounting, Volume 1: Financial Accounting",
            "publisher": "OpenStax, Rice University",
            "publication_ready": True,
            "url": "https://openstax.org/books/principles-financial-accounting/pages/preface",
            "authors": ["Mitchell Franklin", "Patty Graybeal", "Dixon Cooper"],
            "year": 2019,
        },
        {
            "id": "manbis-openstax-principles-finance",
            "kind": "open_textbook",
            "title": "Principles of Finance",
            "publisher": "OpenStax, Rice University",
            "publication_ready": True,
            "url": "https://openstax.org/books/principles-finance/pages/preface",
            "authors": ["Julie Dahlquist", "Rainford Knight"],
            "year": 2022,
        },
        {
            "id": "manbis-openstax-organizational-behavior",
            "kind": "open_textbook",
            "title": "Organizational Behavior",
            "publisher": "OpenStax, Rice University",
            "publication_ready": True,
            "url": "https://openstax.org/books/organizational-behavior/pages/1-introduction",
            "authors": ["J. Stewart Black", "David S. Bright"],
            "year": 2019,
        },
        {
            "id": "manbis-openstax-principles-marketing",
            "kind": "open_textbook",
            "title": "Principles of Marketing",
            "publisher": "OpenStax, Rice University",
            "publication_ready": True,
            "url": "https://openstax.org/books/principles-marketing/pages/preface",
            "authors": ["Maria Gomez Albrecht", "Mark Green", "Linda Hoffman"],
            "year": 2023,
        },
        {
            "id": "manbis-strategyzer-business-model-canvas",
            "kind": "website",
            "title": "Business Model Canvas template",
            "publisher": "Strategyzer",
            "url": "https://www.strategyzer.com/library/the-business-model-canvas",
            "publication_ready": True,
            "authors": ["Strategyzer"],
        },
        {
            "id": "manbis-strategyzer-experiment-design",
            "kind": "website",
            "title": "Design a validation experiment",
            "publisher": "Strategyzer",
            "url": "https://www.strategyzer.com/library/design-experiment-that-connects-to-your-value-proposition-canvas",
            "publication_ready": True,
            "authors": ["David J. Bland", "Franziska Beeler"],
        },
        {
            "id": "manbis-openstax-college-success",
            "kind": "open_textbook",
            "title": "College Success",
            "authors": ["Amy Baldwin"],
            "year": 2020,
            "publisher": "OpenStax, Rice University",
            "url": "https://openstax.org/books/college-success/pages/1-introduction",
            "publication_ready": True,
        },
        {
            "id": "manbis-tutor2u",
            "kind": "video",
            "title": "PESTLE Analysis",
            "authors": ["tutor2u"],
            "publisher": "tutor2u",
            "url": "https://www.youtube.com/watch?v=sP2sDw5waEU",
            "publication_ready": True,
        },
        {
            "id": "manbis-markkula-ethics",
            "kind": "website",
            "title": "A Framework for Ethical Decision Making",
            "authors": ["Markkula Center for Applied Ethics"],
            "publisher": "Santa Clara University",
            "url": "https://www.scu.edu/ethics/ethics-resources/a-framework-for-ethical-decision-making/",
            "publication_ready": True,
        },
        {
            "id": "manbis-mru",
            "kind": "video",
            "title": "Elasticity of Demand",
            "authors": ["Marginal Revolution University"],
            "publisher": "Marginal Revolution University",
            "url": "https://www.youtube.com/watch?v=J82_xd5XxXg",
            "publication_ready": True,
        },
        {
            "id": "manbis-sba",
            "kind": "website",
            "title": "Small Business Administration business guides",
            "authors": ["U.S. Small Business Administration"],
            "publisher": "U.S. Small Business Administration",
            "url": "https://www.sba.gov/business-guide/launch-your-business/choose-business-structure",
            "publication_ready": True,
        },
        {
            "id": "manbis-crashcourse",
            "kind": "video",
            "title": "Crash Course Business: Entrepreneurship",
            "authors": ["CrashCourse"],
            "publisher": "CrashCourse",
            "url": "https://www.youtube.com/watch?v=1-xiSOvgNvw",
            "publication_ready": True,
        },
        {
            "id": "manbis-strategyzer-videos",
            "kind": "video",
            "title": "Strategyzer canvas explainers",
            "authors": ["Strategyzer"],
            "publisher": "Strategyzer",
            "url": "https://www.youtube.com/watch?v=QoAOzMTLP5s",
            "publication_ready": True,
        },
        {
            "id": "manbis-mit-ocw",
            "kind": "website",
            "title": "MIT OpenCourseWare management and finance courses",
            "authors": ["MIT OpenCourseWare"],
            "publisher": "Massachusetts Institute of Technology",
            "url": "https://ocw.mit.edu/courses/15-810-marketing-management-fall-2010/pages/lecture-notes/",
            "publication_ready": True,
        },
        {
            "id": "manbis-professor-wolters",
            "kind": "video",
            "title": "Marketing Mix: Place",
            "authors": ["Professor Wolters"],
            "publisher": "Professor Wolters",
            "url": "https://www.youtube.com/watch?v=9yuGa0Dnya8",
            "publication_ready": True,
        },
        {
            "id": "manbis-ted",
            "kind": "video",
            "title": "TED talks on management and marketing",
            "authors": ["TED"],
            "publisher": "TED",
            "url": "https://www.ted.com/talks/john_doerr_why_the_secret_to_success_is_setting_the_right_goals",
            "publication_ready": True,
        },
        {
            "id": "manbis-accounting-stuff",
            "kind": "video",
            "title": "The Accounting Equation for Beginners",
            "authors": ["Accounting Stuff"],
            "publisher": "Accounting Stuff",
            "url": "https://www.youtube.com/watch?v=56xscQ4viWE",
            "publication_ready": True,
        },
        {
            "id": "manbis-khan-academy",
            "kind": "video",
            "title": "Time Value of Money",
            "authors": ["Khan Academy"],
            "publisher": "Khan Academy",
            "url": "https://www.youtube.com/watch?v=733mgqrzNKs",
            "publication_ready": True,
        },
        {
            "id": "manbis-investor-gov",
            "kind": "tool",
            "title": "Compound Interest Calculator",
            "authors": ["U.S. Securities and Exchange Commission"],
            "publisher": "Investor.gov",
            "url": "https://investor.gov/financial-tools-calculators/calculators/compound-interest-calculator",
            "publication_ready": True,
        },
        {
            "id": "manbis-decision-lab",
            "kind": "website",
            "title": "List of Cognitive Biases and Heuristics",
            "authors": ["The Decision Lab"],
            "publisher": "The Decision Lab",
            "url": "https://thedecisionlab.com/biases",
            "publication_ready": True,
        },
        {
            "id": "manbis-kotter",
            "kind": "website",
            "title": "The 8-Step Process for Leading Change",
            "authors": ["John Kotter"],
            "publisher": "Kotter Inc.",
            "url": "https://kotterinc.com/methodology/8-steps/",
            "publication_ready": True,
        },
        {
            "id": "manbis-hofstede",
            "kind": "website",
            "title": "The 6 Dimensions Model of National Culture",
            "authors": ["Geert Hofstede", "Gert Jan Hofstede"],
            "publisher": "Geert Hofstede",
            "url": "https://geerthofstede.com/culture-geert-hofstede-gert-jan-hofstede/6d-model-of-national-culture/",
            "publication_ready": True,
        },
        {
            "id": "manbis-google-rework",
            "kind": "website",
            "title": "Understand Team Effectiveness",
            "authors": ["Google re:Work"],
            "publisher": "Google",
            "url": "https://rework.withgoogle.com/intl/en/guides/understand-team-effectiveness",
            "publication_ready": True,
        },
        {
            "id": "manbis-hbs",
            "kind": "website",
            "title": "Harvard Business School case method and online insights",
            "authors": ["Harvard Business School"],
            "publisher": "Harvard Business School",
            "url": "https://www.hbs.edu/mba/academic-experience/the-case-method",
            "publication_ready": True,
        },
    ],
    "unassigned_materials": [],
}

TOPICS = [
    {
        "id": "manbis-w01-business-environment",
        "week": 1,
        "sub_cpmk": "Sub-CPMK 1",
        "title": "Taking Risks and Making Profits in the Dynamic Business Environment",
        "display_title_id": "Mengambil risiko dan meraih laba dalam lingkungan bisnis "
        "yang dinamis",
        "prerequisites": [],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": ["Taking Risks and Making Profits"],
            "slide_numbers_by_key": {
                "slide:manbis-001": [
                    1,
                    2,
                    3,
                    4,
                    5,
                    6,
                    7,
                    8,
                    9,
                    10,
                    11,
                    12,
                    13,
                    14,
                    15,
                    16,
                    17,
                ]
            },
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. Slide indices are PDF page "
            "indices. Whole-deck pointers unless a section is "
            "specified.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-001", "practice:manbis-001"],
            "supporting_materials": [
                {
                    "key": "practice:manbis-001",
                    "title": "Topic 1 Exercise",
                    "kind": "practice",
                }
            ],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w01-business-environment-read-1",
                    "title": "Taking Risks and Making Profits",
                    "bibliography_id": "nickels",
                    "locator": "Assigned chapter excerpt",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w01-business-environment-read-open-2",
                    "title": "Business purpose, risk and profit",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/1-1-the-nature-of-business",
                    "note": "Distinguish revenue, expenses, profit and risk.",
                    "publication_ready": True,
                    "locator": "1.1",
                },
                {
                    "id": "manbis-w01-business-environment-read-open-3",
                    "title": "Business environment",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/1-2-understanding-the-business-environment",
                    "note": "Identify external forces affecting a new venture.",
                    "publication_ready": True,
                    "locator": "1.2",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w01-business-environment-ex-1",
                    "title": "Topic 1 Exercise",
                    "kind": "practice_set",
                    "source": "Business Management course materials",
                    "publication_ready": False,
                },
                {
                    "id": "manbis-w01-business-environment-ex-open-2",
                    "title": "Business environment case",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/1-critical-thinking-case",
                    "note": "Explain how changing retail conditions affect "
                    "business choices.",
                    "publication_ready": True,
                    "locator": "Chapter 1, Critical Thinking Case",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w01-business-environment-ex-open-3",
                    "title": "Entrepreneurship review",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/1-review-questions",
                    "note": "Connect business risk with opportunity and value "
                    "creation.",
                    "publication_ready": True,
                    "locator": "Chapter 1, Review Questions",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w01-business-environment-rec-open-1",
                    "title": "External environment framework",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/4-1-the-organizations-external-environment",
                    "note": "Classify external forces before proposing a response.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w01-business-environment-rec-open-2",
                    "title": "PESTLE analysis of the business environment",
                    "bibliography_id": "manbis-tutor2u",
                    "url": "https://www.youtube.com/watch?v=sP2sDw5waEU",
                    "note": "Walk through political, economic, social, technological, "
                    "legal and environmental forces with examples.",
                    "publication_ready": True,
                },
            ],
            "materials": [
                {"key": "slide:manbis-001", "publication_ready": False},
                {"key": "practice:manbis-001", "publication_ready": False},
            ],
        },
    },
    {
        "id": "manbis-w02-economics-and-ethics",
        "week": 2,
        "sub_cpmk": "Sub-CPMK 1",
        "title": "Economics, Ethics and Social Responsibility",
        "display_title_id": "Ekonomi, etika, dan tanggung jawab sosial",
        "prerequisites": ["manbis-w01-business-environment"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": ["Economics, Ethics and Social Responsibility"],
            "slide_numbers_by_key": {
                "slide:manbis-002": [
                    1,
                    2,
                    3,
                    4,
                    5,
                    6,
                    7,
                    8,
                    9,
                    10,
                    11,
                    12,
                    13,
                    14,
                    15,
                    16,
                    17,
                    18,
                    19,
                    20,
                    21,
                    22,
                    23,
                    24,
                    25,
                    26,
                    27,
                    28,
                    29,
                    30,
                ]
            },
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. Slide indices are PDF page "
            "indices. Whole-deck pointers unless a section is "
            "specified.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-002", "practice:manbis-002"],
            "supporting_materials": [
                {
                    "key": "practice:manbis-002",
                    "title": "Topic 2 Exercise",
                    "kind": "practice",
                }
            ],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w02-economics-and-ethics-read-open-1",
                    "title": "Macroeconomic conditions",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/1-4-macroeconomics-the-big-picture",
                    "note": "Explain inflation, growth and business cycles.",
                    "publication_ready": True,
                    "locator": "1.4",
                },
                {
                    "id": "manbis-w02-economics-and-ethics-read-open-2",
                    "title": "Demand and supply",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/1-6-microeconomics-zeroing-in-on-businesses-and-consumers",
                    "note": "Predict changes in equilibrium and distinguish "
                    "shifts from movements.",
                    "publication_ready": True,
                    "locator": "1.6",
                },
                {
                    "id": "manbis-w02-economics-and-ethics-read-open-3",
                    "title": "Corporate social responsibility",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/2-3-managing-a-socially-responsible-business",
                    "note": "Distinguish ethical duties from legal obligations.",
                    "publication_ready": True,
                    "locator": "2.3",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w02-economics-and-ethics-ex-1",
                    "title": "Topic 2 Exercise",
                    "language": "id",
                    "kind": "practice_set",
                    "source": "Business Management course materials",
                    "publication_ready": False,
                },
                {
                    "id": "manbis-w02-economics-and-ethics-ex-open-2",
                    "title": "Ethical dilemma",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/2-ethics-activity",
                    "note": "Justify a response using stakeholder interests.",
                    "publication_ready": True,
                    "locator": "Chapter 2, Ethics Activity",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w02-economics-and-ethics-ex-open-3",
                    "title": "Ethics and stakeholders",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/5-chapter-review-questions",
                    "note": "Compare ethical reasoning approaches.",
                    "publication_ready": True,
                    "locator": "Chapter 5, Chapter Review Questions",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w02-economics-and-ethics-rec-open-1",
                    "title": "Economics recap",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/1-summary-of-learning-outcomes",
                    "note": "Review market structures and macroeconomic objectives.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w02-economics-and-ethics-rec-open-2",
                    "title": "A framework for ethical decision making",
                    "bibliography_id": "manbis-markkula-ethics",
                    "url": "https://www.scu.edu/ethics/ethics-resources/a-framework-for-ethical-decision-making/",
                    "note": "Apply the utilitarian, rights, justice, virtue and common "
                    "good approaches to a stakeholder decision.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w02-economics-and-ethics-rec-open-3",
                    "title": "Elasticity of demand",
                    "bibliography_id": "manbis-mru",
                    "url": "https://www.youtube.com/watch?v=J82_xd5XxXg",
                    "note": "See how elasticity changes the effect of a price change "
                    "on quantity demanded.",
                    "publication_ready": True,
                },
            ],
            "materials": [
                {"key": "slide:manbis-002", "publication_ready": False},
                {"key": "practice:manbis-002", "publication_ready": False},
            ],
        },
    },
    {
        "id": "manbis-w03-business-ownership",
        "week": 3,
        "sub_cpmk": "Sub-CPMK 2",
        "title": "Business Ownership and Entrepreneurship",
        "display_title_id": "Kepemilikan bisnis dan kewirausahaan",
        "prerequisites": ["manbis-w01-business-environment"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": ["Business Ownership and Entrepreneurship"],
            "slide_numbers_by_key": {
                "slide:manbis-003a": [
                    1,
                    2,
                    3,
                    4,
                    5,
                    6,
                    7,
                    8,
                    9,
                    10,
                    11,
                    12,
                    13,
                    14,
                    15,
                    16,
                    17,
                    18,
                    19,
                    20,
                    21,
                    22,
                    23,
                    24,
                    25,
                    26,
                    27,
                    28,
                    29,
                    30,
                    31,
                ]
            },
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. Slide indices are PDF page "
            "indices. Whole-deck pointers unless a section is "
            "specified.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-003a"],
            "supporting_materials": [],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w03-business-ownership-read-1",
                    "title": "How to Form a Business",
                    "bibliography_id": "nickels",
                    "locator": "Chapter 5",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w03-business-ownership-read-2",
                    "title": "Entrepreneurship and Starting a Small Business",
                    "bibliography_id": "nickels",
                    "locator": "Chapter 6",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w03-business-ownership-read-open-3",
                    "title": "Business ownership structures",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/13-1-business-structures-overview-of-legal-and-tax-considerations",
                    "note": "Compare ownership, liability and control. Legal "
                    "examples are US-specific.",
                    "publication_ready": True,
                    "locator": "13.1",
                },
                {
                    "id": "manbis-w03-business-ownership-read-open-4",
                    "title": "Entrepreneurship fundamentals",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/1-1-entrepreneurship-today",
                    "note": "Distinguish opportunity recognition from operating "
                    "an established business.",
                    "publication_ready": True,
                    "locator": "1.1",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w03-business-ownership-ex-open-1",
                    "title": "Ownership case",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/4-critical-thinking-case",
                    "note": "Evaluate a suitable ownership form using risk and "
                    "capital needs.",
                    "publication_ready": True,
                    "locator": "Chapter 4, Critical Thinking Case",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w03-business-ownership-ex-open-2",
                    "title": "Opportunity assessment",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/5-case-questions",
                    "note": "Assess market need and feasibility.",
                    "publication_ready": True,
                    "locator": "Chapter 5, Case Questions",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w03-business-ownership-rec-open-1",
                    "title": "Ownership comparison",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/4-summary-of-learning-outcomes",
                    "note": "Review sole proprietorships, partnerships and "
                    "corporations.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w03-business-ownership-rec-open-2",
                    "title": "Business structure guide",
                    "bibliography_id": "manbis-sba",
                    "url": "https://www.sba.gov/business-guide/launch-your-business/choose-business-structure",
                    "note": "Compare liability, taxation and control across the common "
                    "ownership forms under US-specific rules.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w03-business-ownership-rec-open-3",
                    "title": "Legal basics and business entity formation",
                    "bibliography_id": "manbis-crashcourse",
                    "url": "https://www.youtube.com/watch?v=1-xiSOvgNvw",
                    "note": "Follow the legal steps for registering an entity and "
                    "limiting personal liability.",
                    "publication_ready": True,
                },
            ],
            "materials": [{"key": "slide:manbis-003a", "publication_ready": False}],
        },
    },
    {
        "id": "manbis-w03-business-model",
        "week": 3,
        "sub_cpmk": "Sub-CPMK 3",
        "title": "Business Model Design and Testing",
        "display_title_id": "Perancangan dan pengujian model bisnis",
        "prerequisites": ["manbis-w01-business-environment"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": ["Business Model Design and Testing"],
            "slide_numbers_by_key": {"slide:manbis-003b": [32, 33, 34, 35, 36, 37, 38]},
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. Slide indices are PDF page "
            "indices. Whole-deck pointers unless a section is "
            "specified.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-003b", "practice:manbis-003"],
            "supporting_materials": [
                {
                    "key": "practice:manbis-003",
                    "title": "Business Model Design and Testing",
                    "kind": "practice",
                }
            ],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w03-business-model-read-open-1",
                    "title": "Business Model Canvas and Value Proposition Canvas",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/11-2-designing-the-business-model",
                    "note": "Relate the nine blocks to customer jobs, pains and gains.",
                    "publication_ready": True,
                    "locator": "11.2",
                },
                {
                    "id": "manbis-w03-business-model-read-open-2",
                    "title": "Researching potential business opportunities",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/5-2-researching-potential-business-opportunities",
                    "note": "Use customer and industry evidence to test a "
                    "business opportunity.",
                    "publication_ready": True,
                    "locator": "5.2",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w03-business-model-ex-1",
                    "title": "Topic 3 Exercise",
                    "kind": "practice_set",
                    "source": "Business Management course materials",
                    "publication_ready": False,
                },
                {
                    "id": "manbis-w03-business-model-ex-open-2",
                    "title": "Business model review",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/11-review-questions",
                    "note": "Check understanding of model design and feasibility.",
                    "publication_ready": True,
                    "locator": "Chapter 11, Review Questions",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w03-business-model-ex-open-3",
                    "title": "Design a validation experiment",
                    "bibliography_id": "manbis-strategyzer-experiment-design",
                    "url": "https://www.strategyzer.com/library/design-experiment-that-connects-to-your-value-proposition-canvas",
                    "note": "Use the article's landing-page tips to draft an "
                    "experiment and set a success criterion.",
                    "publication_ready": True,
                    "locator": "Experiment design article",
                    "kind": "practice_set",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w03-business-model-rec-open-1",
                    "title": "Official BMC template",
                    "bibliography_id": "manbis-strategyzer-business-model-canvas",
                    "url": "https://www.strategyzer.com/library/the-business-model-canvas",
                    "note": "Use the canvas as an editable planning aid. "
                    "Download conditions may apply.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w03-business-model-rec-open-2",
                    "title": "Value Proposition Canvas walkthrough",
                    "bibliography_id": "manbis-strategyzer-videos",
                    "url": "https://www.youtube.com/watch?v=ReM1uqmVfP0",
                    "note": "Map customer jobs, pains and gains to a proposed value "
                    "proposition.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w03-business-model-rec-open-3",
                    "title": "Business Model Canvas walkthrough",
                    "bibliography_id": "manbis-strategyzer-videos",
                    "url": "https://www.youtube.com/watch?v=QoAOzMTLP5s",
                    "note": "See the nine blocks filled in as a coherent one-page "
                    "model.",
                    "publication_ready": True,
                },
            ],
            "materials": [
                {"key": "slide:manbis-003b", "publication_ready": False},
                {"key": "practice:manbis-003", "publication_ready": False},
            ],
        },
    },
    {
        "id": "manbis-w04-marketing-pricing",
        "week": 4,
        "sub_cpmk": "Sub-CPMK 4",
        "title": "Marketing, Product Development and Pricing",
        "display_title_id": "Pemasaran, pengembangan produk, dan penetapan harga",
        "prerequisites": ["manbis-w03-business-ownership"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": ["Marketing, Product Development and Pricing"],
            "slide_numbers_by_key": {
                "slide:manbis-004": [
                    1,
                    2,
                    3,
                    4,
                    5,
                    6,
                    7,
                    8,
                    9,
                    10,
                    11,
                    12,
                    13,
                    14,
                    15,
                    16,
                    17,
                    18,
                    19,
                    20,
                    21,
                    22,
                    23,
                    24,
                    25,
                    26,
                    27,
                    28,
                    29,
                    30,
                    31,
                    32,
                    33,
                    34,
                    35,
                    36,
                    37,
                    38,
                    39,
                    40,
                    41,
                    42,
                    43,
                    44,
                    45,
                    46,
                    47,
                    48,
                    49,
                    50,
                    51,
                    52,
                    53,
                    54,
                ]
            },
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. Slide indices are PDF page "
            "indices. Whole-deck pointers unless a section is "
            "specified.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-004", "practice:manbis-004"],
            "supporting_materials": [
                {
                    "key": "practice:manbis-004",
                    "title": "Topic 4 Exercise",
                    "kind": "practice",
                }
            ],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w04-marketing-pricing-read-1",
                    "title": "Marketing: Helping Buyers Buy",
                    "bibliography_id": "nickels",
                    "locator": "Chapter 13",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w04-marketing-pricing-read-2",
                    "title": "Developing and Pricing Goods and Services",
                    "bibliography_id": "nickels",
                    "locator": "Chapter 14",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w04-marketing-pricing-read-open-3",
                    "title": "Marketing strategy",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/11-2-creating-a-marketing-strategy",
                    "note": "Identify target customers and competitive advantage.",
                    "publication_ready": True,
                    "locator": "11.2",
                },
                {
                    "id": "manbis-w04-marketing-pricing-read-open-4",
                    "title": "Product development",
                    "bibliography_id": "manbis-openstax-introduction-business-2e",
                    "url": "https://openstax.org/books/introduction-business-2e/pages/11-7-creating-products-that-deliver-value",
                    "note": "Connect customer research to product testing and launch.",
                    "publication_ready": True,
                    "locator": "11.7",
                },
                {
                    "id": "manbis-w04-marketing-pricing-read-open-5",
                    "title": "Pricing decisions",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/11-9-pricing-strategies-and-future-trends",
                    "note": "Compare penetration and skimming strategies.",
                    "publication_ready": True,
                    "locator": "11.9",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w04-marketing-pricing-ex-1",
                    "title": "Topic 4 Exercise",
                    "kind": "practice_set",
                    "source": "Business Management course materials",
                    "publication_ready": False,
                },
                {
                    "id": "manbis-w04-marketing-pricing-ex-open-2",
                    "title": "Marketing case",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/11-critical-thinking-case",
                    "note": "Evaluate product positioning and customer value.",
                    "publication_ready": True,
                    "locator": "Chapter 11, Critical Thinking Case",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w04-marketing-pricing-ex-open-3",
                    "title": "Market opportunity practice",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/5-case-questions",
                    "note": "Use research to assess a target market.",
                    "publication_ready": True,
                    "locator": "Chapter 5, Case Questions",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w04-marketing-pricing-rec-open-1",
                    "title": "Marketing plan structure",
                    "bibliography_id": "manbis-openstax-principles-marketing",
                    "url": "https://openstax.org/books/principles-marketing/pages/2-3-purpose-and-structure-of-the-marketing-plan",
                    "note": "Translate the marketing mix into a practical plan.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w04-marketing-pricing-rec-open-2",
                    "title": "MIT marketing management lecture notes",
                    "bibliography_id": "manbis-mit-ocw",
                    "url": "https://ocw.mit.edu/courses/15-810-marketing-management-fall-2010/pages/lecture-notes/",
                    "note": "Use the session slides to connect segmentation, "
                    "positioning, pricing and product decisions.",
                    "publication_ready": True,
                },
            ],
            "materials": [
                {"key": "slide:manbis-004", "publication_ready": False},
                {"key": "practice:manbis-004", "publication_ready": False},
            ],
        },
    },
    {
        "id": "manbis-w05-distribution-promotion",
        "week": 5,
        "sub_cpmk": "Sub-CPMK 4",
        "title": "Distribution and Effective Promotion",
        "display_title_id": "Distribusi dan promosi yang efektif",
        "prerequisites": ["manbis-w04-marketing-pricing"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": ["Distribution and Effective Promotion"],
            "slide_numbers_by_key": {
                "slide:manbis-005": [
                    1,
                    2,
                    3,
                    4,
                    5,
                    6,
                    7,
                    8,
                    9,
                    10,
                    11,
                    12,
                    13,
                    14,
                    15,
                    16,
                    17,
                    18,
                    19,
                    20,
                    21,
                    22,
                    23,
                    24,
                    25,
                    26,
                    27,
                    28,
                    29,
                    30,
                    31,
                    32,
                    33,
                    34,
                    35,
                    36,
                    37,
                    38,
                    39,
                    40,
                    41,
                    42,
                ]
            },
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. Slide indices are PDF page "
            "indices. Whole-deck pointers unless a section is "
            "specified.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-005", "practice:manbis-005"],
            "supporting_materials": [
                {
                    "key": "practice:manbis-005",
                    "title": "Topic 5 Exercise",
                    "kind": "practice",
                }
            ],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w05-distribution-promotion-read-1",
                    "title": "Distributing Products",
                    "bibliography_id": "nickels",
                    "locator": "Chapter 15",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w05-distribution-promotion-read-2",
                    "title": "Using Effective Promotions",
                    "bibliography_id": "nickels",
                    "locator": "Chapter 16",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w05-distribution-promotion-read-open-3",
                    "title": "Distribution channels",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/12-1-the-nature-and-functions-of-distribution-place",
                    "note": "Compare direct and intermediary-based channels.",
                    "publication_ready": True,
                    "locator": "12.1",
                },
                {
                    "id": "manbis-w05-distribution-promotion-read-open-4",
                    "title": "Promotion strategy",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/12-5-promotion-strategy",
                    "note": "Choose a coherent promotion mix for the target audience.",
                    "publication_ready": True,
                    "locator": "12.5",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w05-distribution-promotion-ex-1",
                    "title": "Topic 5 Exercise",
                    "kind": "practice_set",
                    "source": "Business Management course materials",
                    "publication_ready": False,
                },
                {
                    "id": "manbis-w05-distribution-promotion-ex-open-2",
                    "title": "Distribution and promotion case",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/12-critical-thinking-case",
                    "note": "Evaluate communication and channel choices.",
                    "publication_ready": True,
                    "locator": "Chapter 12, Critical Thinking Case",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w05-distribution-promotion-ex-open-3",
                    "title": "Responsible promotion",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/12-ethics-activity",
                    "note": "Evaluate ethical tradeoffs in advertising.",
                    "publication_ready": True,
                    "locator": "Chapter 12, Ethics Activity",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w05-distribution-promotion-rec-open-1",
                    "title": "Distribution and promotion recap",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/12-summary-of-learning-outcomes",
                    "note": "Review channel and communication concepts together.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w05-distribution-promotion-rec-open-2",
                    "title": "Place in the marketing mix",
                    "bibliography_id": "manbis-professor-wolters",
                    "url": "https://www.youtube.com/watch?v=9yuGa0Dnya8",
                    "note": "Trace how place decisions deliver the value proposition "
                    "to the customer.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w05-distribution-promotion-rec-open-3",
                    "title": "How ideas spread",
                    "bibliography_id": "manbis-ted",
                    "url": "https://www.ted.com/talks/seth_godin_how_to_get_your_ideas_to_spread",
                    "note": "Consider why attention depends on remarkability rather "
                    "than ordinary advertising.",
                    "publication_ready": True,
                },
            ],
            "materials": [
                {"key": "slide:manbis-005", "publication_ready": False},
                {"key": "practice:manbis-005", "publication_ready": False},
            ],
        },
    },
    {
        "id": "manbis-w06-accounting",
        "week": 6,
        "sub_cpmk": "Sub-CPMK 5",
        "title": "Accounting and Financial Information",
        "display_title_id": "Akuntansi dan informasi keuangan",
        "prerequisites": ["manbis-w03-business-ownership"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": ["Accounting and Financial Information"],
            "slide_numbers_by_key": {
                "slide:manbis-006": [
                    1,
                    2,
                    3,
                    4,
                    5,
                    6,
                    7,
                    8,
                    9,
                    10,
                    11,
                    12,
                    13,
                    14,
                    15,
                    16,
                    17,
                    18,
                    19,
                    20,
                    21,
                    22,
                    23,
                    24,
                    25,
                    26,
                    27,
                    28,
                    29,
                    30,
                    31,
                    32,
                    33,
                    34,
                    35,
                    36,
                    37,
                    38,
                    39,
                    40,
                    41,
                    42,
                    43,
                    44,
                ]
            },
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. Slide indices are PDF page "
            "indices. Whole-deck pointers unless a section is "
            "specified.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-006", "practice:manbis-006"],
            "supporting_materials": [
                {
                    "key": "practice:manbis-006",
                    "title": "Topic 6 Accounting Exercise",
                    "kind": "practice",
                }
            ],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w06-accounting-read-1",
                    "title": "Understanding Accounting and Financial Information",
                    "bibliography_id": "nickels",
                    "locator": "Chapter 17",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w06-accounting-read-open-2",
                    "title": "Financial statements",
                    "bibliography_id": (
                        "manbis-openstax-principles-financial-accounting"
                    ),
                    "url": "https://openstax.org/books/principles-financial-accounting/pages/2-1-describe-the-income-statement-statement-of-owners-equity-balance-sheet-and-statement-of-cash-flows-and-how-they-interrelate",
                    "note": "Distinguish income, equity, assets, liabilities and "
                    "cash flow.",
                    "publication_ready": True,
                    "locator": "2.1",
                },
                {
                    "id": "manbis-w06-accounting-read-open-3",
                    "title": "Startup financial statements",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/9-4-developing-startup-financial-statements-and-projections",
                    "note": "Connect transaction information to projections.",
                    "publication_ready": True,
                    "locator": "9.4",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w06-accounting-ex-1",
                    "title": "Topic 6 Accounting Exercise",
                    "kind": "practice_set",
                    "source": "Business Management course materials",
                    "publication_ready": False,
                },
                {
                    "id": "manbis-w06-accounting-ex-open-2",
                    "title": "Financial statement identification",
                    "bibliography_id": (
                        "manbis-openstax-principles-financial-accounting"
                    ),
                    "url": "https://openstax.org/books/principles-financial-accounting/pages/2-multiple-choice",
                    "note": "Classify accounts and statement components.",
                    "publication_ready": True,
                    "locator": "Chapter 2, Multiple Choice",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w06-accounting-ex-open-3",
                    "title": "Accounting equation problems",
                    "bibliography_id": (
                        "manbis-openstax-principles-financial-accounting"
                    ),
                    "url": "https://openstax.org/books/principles-financial-accounting/pages/2-problem-set-a",
                    "note": "Compute missing assets, liabilities and equity.",
                    "publication_ready": True,
                    "locator": "Chapter 2, Problem Set A",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w06-accounting-rec-open-1",
                    "title": "Accounting recap",
                    "bibliography_id": (
                        "manbis-openstax-principles-financial-accounting"
                    ),
                    "url": "https://openstax.org/books/principles-financial-accounting/pages/2-summary",
                    "note": "Review the relationships between financial statements.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w06-accounting-rec-open-2",
                    "title": "Accounting equation for beginners",
                    "bibliography_id": "manbis-accounting-stuff",
                    "url": "https://www.youtube.com/watch?v=56xscQ4viWE",
                    "note": "See how assets, liabilities and equity stay balanced in "
                    "double-entry bookkeeping.",
                    "publication_ready": True,
                },
            ],
            "materials": [
                {"key": "slide:manbis-006", "publication_ready": False},
                {"key": "practice:manbis-006", "publication_ready": False},
            ],
        },
    },
    {
        "id": "manbis-w06-financial-management",
        "week": 6,
        "sub_cpmk": "Sub-CPMK 5",
        "title": "Financial Management",
        "display_title_id": "Manajemen keuangan",
        "prerequisites": ["manbis-w03-business-ownership"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": ["Financial Management"],
            "slide_numbers_by_key": {
                "slide:manbis-007a": [
                    1,
                    2,
                    3,
                    4,
                    5,
                    6,
                    7,
                    8,
                    9,
                    10,
                    11,
                    12,
                    13,
                    14,
                    15,
                    16,
                    17,
                    18,
                    19,
                    20,
                    21,
                    22,
                    23,
                    24,
                    25,
                    26,
                ]
            },
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. Slide indices are PDF page "
            "indices. Whole-deck pointers unless a section is "
            "specified.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-007a"],
            "supporting_materials": [],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w06-financial-management-read-1",
                    "title": "Financial Management",
                    "bibliography_id": "nickels",
                    "locator": "Chapter 18",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w06-financial-management-read-open-2",
                    "title": "Working capital and uses of funds",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/16-2-how-organizations-use-funds",
                    "note": "Explain cash, inventory and receivables management.",
                    "publication_ready": True,
                    "locator": "16.2",
                },
                {
                    "id": "manbis-w06-financial-management-read-open-3",
                    "title": "Equity financing",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/16-5-equity-financing",
                    "note": "Compare equity with debt and retained earnings.",
                    "publication_ready": True,
                    "locator": "16.5",
                },
                {
                    "id": "manbis-w06-financial-management-read-open-4",
                    "title": "Long-term financing",
                    "bibliography_id": "manbis-openstax-introduction-business-2e",
                    "url": "https://openstax.org/books/introduction-business-2e/pages/16-4-raising-long-term-financing",
                    "note": "Match long-term funding to capital expenditures.",
                    "publication_ready": True,
                    "locator": "16.4",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w06-financial-management-ex-open-1",
                    "title": "Financing case",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/16-critical-thinking-case",
                    "note": "Evaluate financing choices in a growing business.",
                    "publication_ready": True,
                    "locator": "Chapter 16, Critical Thinking Case",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w06-financial-management-ex-open-2",
                    "title": "Entrepreneurial finance practice",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/9-discussion-questions",
                    "note": "Explain financing and cash-flow considerations.",
                    "publication_ready": True,
                    "locator": "Chapter 9, Discussion Questions",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w06-financial-management-rec-open-1",
                    "title": "Financial projections",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/9-4-developing-startup-financial-statements-and-projections",
                    "note": "Use a startup example to relate projected "
                    "revenue and expenses to funding.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w06-financial-management-rec-open-2",
                    "title": "MIT corporate finance lecture notes",
                    "bibliography_id": "manbis-mit-ocw",
                    "url": "https://ocw.mit.edu/courses/15-402-finance-theory-ii-spring-2003/pages/lecture-notes/",
                    "note": "Review capital structure and valuation slides when "
                    "comparing debt and equity financing.",
                    "publication_ready": True,
                },
            ],
            "materials": [{"key": "slide:manbis-007a", "publication_ready": False}],
        },
    },
    {
        "id": "manbis-w07-personal-finance",
        "week": 7,
        "sub_cpmk": "Sub-CPMK 5",
        "title": "Financial Management Continuation and Personal Finance",
        "display_title_id": "Lanjutan manajemen keuangan dan keuangan pribadi",
        "prerequisites": ["manbis-w06-financial-management", "manbis-w06-accounting"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": ["Personal Finance"],
            "slide_numbers_by_key": {
                "slide:manbis-007b": [
                    27,
                    28,
                    29,
                    30,
                    31,
                    32,
                    33,
                    34,
                    35,
                    36,
                    37,
                    38,
                    39,
                ]
            },
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. Slide indices are PDF page "
            "indices. Whole-deck pointers unless a section is "
            "specified. Personal finance is explicitly scheduled in "
            "week 7. The financial management continuation shares "
            "the week 6 deck.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-007b"],
            "supporting_materials": [],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w07-personal-finance-read-open-1",
                    "title": "Time value of money calculations",
                    "bibliography_id": "manbis-openstax-principles-finance",
                    "url": "https://openstax.org/books/principles-finance/pages/7-3-methods-for-solving-time-value-of-money-problems",
                    "note": "Compute future and present values.",
                    "publication_ready": True,
                    "locator": "7.3",
                },
                {
                    "id": "manbis-w07-personal-finance-read-open-2",
                    "title": "Financial applications of time value of money",
                    "bibliography_id": "manbis-openstax-principles-finance",
                    "url": "https://openstax.org/books/principles-finance/pages/7-4-applications-of-tvm-in-finance",
                    "note": "Compare saving and investment choices over time.",
                    "publication_ready": True,
                    "locator": "7.4",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w07-personal-finance-ex-open-1",
                    "title": "Compound interest practice",
                    "bibliography_id": "manbis-openstax-principles-finance",
                    "url": "https://openstax.org/books/principles-finance/pages/7-problems",
                    "note": "Calculate deposits and future values.",
                    "publication_ready": True,
                    "locator": "Chapter 7, Problems",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w07-personal-finance-ex-open-2",
                    "title": "Personal budgeting practice",
                    "bibliography_id": "manbis-openstax-college-success",
                    "url": "https://openstax.org/books/college-success/pages/10-2-savings-expenses-and-budgeting",
                    "note": "Build a simple budget from the chapter savings and "
                    "expense framework.",
                    "publication_ready": True,
                    "locator": "10.2 Savings, Expenses, and Budgeting",
                    "kind": "practice_set",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w07-personal-finance-rec-open-1",
                    "title": "Loan and payment practice",
                    "bibliography_id": "manbis-openstax-principles-finance",
                    "url": "https://openstax.org/books/principles-finance/pages/8-problems",
                    "note": "Extend to recurring payments if relevant to the course.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w07-personal-finance-rec-open-2",
                    "title": "Time value of money",
                    "bibliography_id": "manbis-khan-academy",
                    "url": "https://www.youtube.com/watch?v=733mgqrzNKs",
                    "note": "Work through present value and compounding to compare "
                    "cash flows over time.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w07-personal-finance-rec-open-3",
                    "title": "Compound interest calculator",
                    "bibliography_id": "manbis-investor-gov",
                    "url": "https://investor.gov/financial-tools-calculators/calculators/compound-interest-calculator",
                    "note": "Check how contribution, rate and horizon change compound "
                    "growth.",
                    "publication_ready": True,
                },
            ],
            "materials": [{"key": "slide:manbis-007b", "publication_ready": False}],
        },
    },
    {
        "id": "manbis-w10-managers-decisions",
        "week": 10,
        "sub_cpmk": "Sub-CPMK 7",
        "title": "Managers in the Workplace and Decision Making",
        "display_title_id": "Manajer di tempat kerja dan pengambilan keputusan",
        "prerequisites": ["manbis-w01-business-environment"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": ["Managers in the Workplace and Decision Making"],
            "slide_numbers_by_key": {
                "slide:manbis-008": [
                    1,
                    2,
                    3,
                    4,
                    5,
                    6,
                    7,
                    8,
                    9,
                    10,
                    11,
                    12,
                    13,
                    14,
                    15,
                    16,
                    17,
                    18,
                    19,
                    20,
                    21,
                    22,
                    23,
                    24,
                    25,
                    26,
                    27,
                    28,
                    29,
                    30,
                    31,
                    32,
                    33,
                    34,
                    35,
                    36,
                    37,
                    38,
                    39,
                    40,
                ]
            },
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. Slide indices are PDF page "
            "indices. Whole-deck pointers unless a section is "
            "specified.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-008", "practice:manbis-007"],
            "supporting_materials": [
                {
                    "key": "practice:manbis-007",
                    "title": "Topic 7 Exercise",
                    "kind": "practice",
                }
            ],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w10-managers-decisions-read-1",
                    "title": "Managers in the Workplace",
                    "bibliography_id": "robbins",
                    "locator": "Assigned chapter excerpt",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w10-managers-decisions-read-2",
                    "title": "Making Decisions",
                    "bibliography_id": "robbins",
                    "locator": "Assigned chapter excerpt",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w10-managers-decisions-read-open-3",
                    "title": "Managerial work",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/1-1-what-do-managers-do",
                    "note": "Identify the activities performed by managers.",
                    "publication_ready": True,
                    "locator": "1.1",
                },
                {
                    "id": "manbis-w10-managers-decisions-read-open-4",
                    "title": "Decision types",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/2-3-programmed-and-nonprogrammed-decisions",
                    "note": "Compare routine and novel managerial decisions.",
                    "publication_ready": True,
                    "locator": "2.3",
                },
                {
                    "id": "manbis-w10-managers-decisions-read-open-5",
                    "title": "Decision quality",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/2-5-improving-the-quality-of-decision-making",
                    "note": "Recognize biases and use evidence to improve decisions.",
                    "publication_ready": True,
                    "locator": "2.5",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w10-managers-decisions-ex-1",
                    "title": "Topic 7 Exercise",
                    "kind": "practice_set",
                    "source": "Business Management course materials",
                    "publication_ready": False,
                },
                {
                    "id": "manbis-w10-managers-decisions-ex-open-2",
                    "title": "Managerial roles practice",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/1-chapter-review-questions",
                    "note": "Distinguish managerial roles and levels.",
                    "publication_ready": True,
                    "locator": "Chapter 1, Chapter Review Questions",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w10-managers-decisions-ex-open-3",
                    "title": "Decision-making practice",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/2-chapter-review-questions",
                    "note": "Explain how managers choose among alternatives.",
                    "publication_ready": True,
                    "locator": "Chapter 2, Chapter Review Questions",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w10-managers-decisions-rec-open-1",
                    "title": "Managerial roles framework",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/6-6-managerial-roles",
                    "note": "Connect interpersonal, informational and "
                    "decisional roles.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w10-managers-decisions-rec-open-2",
                    "title": "Cognitive biases and heuristics",
                    "bibliography_id": "manbis-decision-lab",
                    "url": "https://thedecisionlab.com/biases",
                    "note": "Look up a bias by name before critiquing a decision or a "
                    "case.",
                    "publication_ready": True,
                },
            ],
            "materials": [
                {"key": "slide:manbis-008", "publication_ready": False},
                {"key": "practice:manbis-007", "publication_ready": False},
            ],
        },
    },
    {
        "id": "manbis-w11-managerial-challenges",
        "week": 11,
        "sub_cpmk": "Sub-CPMK 8",
        "title": "Managerial Constraints, Managing Change and Global Management",
        "display_title_id": "Kendala manajerial, pengelolaan perubahan, dan manajemen "
        "global",
        "prerequisites": ["manbis-w10-managers-decisions"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": [
                "Managerial Constraints, Managing Change and Global Management"
            ],
            "slide_numbers_by_key": {
                "slide:manbis-009": [
                    1,
                    2,
                    3,
                    4,
                    5,
                    6,
                    7,
                    8,
                    9,
                    10,
                    11,
                    12,
                    13,
                    14,
                    15,
                    16,
                    17,
                    18,
                    19,
                    20,
                    21,
                    22,
                    23,
                    24,
                    25,
                    26,
                    27,
                    28,
                    29,
                    30,
                    31,
                    32,
                    33,
                    34,
                    35,
                    36,
                    37,
                ]
            },
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. Slide indices are PDF page "
            "indices. Whole-deck pointers unless a section is "
            "specified.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-009", "practice:manbis-008"],
            "supporting_materials": [
                {
                    "key": "practice:manbis-008",
                    "title": "Topic 8 Change Management Case",
                    "kind": "practice",
                }
            ],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w11-managerial-challenges-read-1",
                    "title": "Managerial Constraints",
                    "bibliography_id": "robbins",
                    "locator": "Assigned chapter excerpt",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w11-managerial-challenges-read-2",
                    "title": "Managing Change",
                    "bibliography_id": "robbins",
                    "locator": "Assigned chapter excerpt",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w11-managerial-challenges-read-open-3",
                    "title": "Managerial constraints",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/4-1-the-organizations-external-environment",
                    "note": "Analyze environmental forces that constrain "
                    "managerial discretion.",
                    "publication_ready": True,
                    "locator": "4.1",
                },
                {
                    "id": "manbis-w11-managerial-challenges-read-open-4",
                    "title": "Organizational change",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/10-2-organizational-change",
                    "note": "Identify sources and types of change.",
                    "publication_ready": True,
                    "locator": "10.2",
                },
                {
                    "id": "manbis-w11-managerial-challenges-read-open-5",
                    "title": "Global management",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/6-1-importance-of-international-management",
                    "note": "Explain why management practices must adapt across "
                    "contexts.",
                    "publication_ready": True,
                    "locator": "6.1",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w11-managerial-challenges-ex-1",
                    "title": "Topic 8 Change Management Case",
                    "language": "id",
                    "kind": "practice_set",
                    "source": "Business Management course materials",
                    "publication_ready": False,
                },
                {
                    "id": "manbis-w11-managerial-challenges-ex-open-2",
                    "title": "Change management application",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/10-management-skills-application-exercises",
                    "note": "Develop a response to employee concerns during change.",
                    "publication_ready": True,
                    "locator": "Chapter 10, Management Skills Application Exercises",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w11-managerial-challenges-ex-open-3",
                    "title": "Global management review",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/6-chapter-review-questions",
                    "note": "Compare cross-cultural management considerations.",
                    "publication_ready": True,
                    "locator": "Chapter 6, Chapter Review Questions",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w11-managerial-challenges-rec-open-1",
                    "title": "Global business case",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/3-critical-thinking-case",
                    "note": "Examine how a company adapts to different markets.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w11-managerial-challenges-rec-open-2",
                    "title": "Kotter 8-step change process",
                    "bibliography_id": "manbis-kotter",
                    "url": "https://kotterinc.com/methodology/8-steps/",
                    "note": "Use the eight steps to diagnose why a change effort "
                    "stalls.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w11-managerial-challenges-rec-open-3",
                    "title": "Hofstede 6 dimensions of national culture",
                    "bibliography_id": "manbis-hofstede",
                    "url": "https://geerthofstede.com/culture-geert-hofstede-gert-jan-hofstede/6d-model-of-national-culture/",
                    "note": "Compare national culture dimensions before adapting a "
                    "management practice.",
                    "publication_ready": True,
                },
            ],
            "materials": [
                {"key": "slide:manbis-009", "publication_ready": False},
                {"key": "practice:manbis-008", "publication_ready": False},
            ],
        },
    },
    {
        "id": "manbis-w12-planning-strategy",
        "week": 12,
        "sub_cpmk": "Sub-CPMK 9",
        "title": "Planning, Goal Setting and Strategy",
        "display_title_id": "Perencanaan, penetapan tujuan, dan strategi",
        "prerequisites": ["manbis-w11-managerial-challenges"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": ["Planning, Goal Setting and Strategy"],
            "slide_numbers_by_key": {
                "slide:manbis-010": [
                    1,
                    2,
                    3,
                    4,
                    5,
                    6,
                    7,
                    8,
                    9,
                    10,
                    11,
                    12,
                    13,
                    14,
                    15,
                    16,
                    17,
                    18,
                    19,
                    20,
                    21,
                    22,
                    23,
                    24,
                    25,
                    26,
                    27,
                    28,
                    29,
                    30,
                    31,
                    32,
                    33,
                    34,
                    35,
                    36,
                    37,
                    38,
                    39,
                    40,
                    41,
                    42,
                    43,
                ]
            },
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. Slide indices are PDF page "
            "indices. Whole-deck pointers unless a section is "
            "specified.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-010"],
            "supporting_materials": [],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w12-planning-strategy-read-1",
                    "title": "Planning and Goal-Setting",
                    "bibliography_id": "robbins",
                    "locator": "Chapter 8",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w12-planning-strategy-read-2",
                    "title": "Strategic Planning",
                    "bibliography_id": "robbins",
                    "locator": "Chapter 9",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w12-planning-strategy-read-open-3",
                    "title": "Planning process",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/17-2-the-planning-process",
                    "note": "Connect objectives, actions and feedback.",
                    "publication_ready": True,
                    "locator": "17.2",
                },
                {
                    "id": "manbis-w12-planning-strategy-read-open-4",
                    "title": "Strategic analysis",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/9-3-the-role-of-strategic-analysis-in-formulating-a-strategy",
                    "note": "Evaluate environmental and organizational factors.",
                    "publication_ready": True,
                    "locator": "9.3",
                },
                {
                    "id": "manbis-w12-planning-strategy-read-open-5",
                    "title": "Strategy implementation",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/9-5-planning-firm-actions-to-implement-strategies",
                    "note": "Translate strategy into operational plans.",
                    "publication_ready": True,
                    "locator": "9.5",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w12-planning-strategy-ex-open-1",
                    "title": "Strategic planning review",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/9-chapter-review-questions",
                    "note": "Distinguish strategic levels and planning activities.",
                    "publication_ready": True,
                    "locator": "Chapter 9, Chapter Review Questions",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w12-planning-strategy-ex-open-2",
                    "title": "Strategy case",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/9-critical-thinking-case",
                    "note": "Assess strategic choices and stakeholder implications.",
                    "publication_ready": True,
                    "locator": "Chapter 9, Critical Thinking Case",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w12-planning-strategy-rec-open-1",
                    "title": "Vision and mission",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/9-2-firm-vision-and-mission",
                    "note": "Connect mission with measurable objectives.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w12-planning-strategy-rec-open-2",
                    "title": "Goals that drive execution",
                    "bibliography_id": "manbis-ted",
                    "url": "https://www.ted.com/talks/john_doerr_why_the_secret_to_success_is_setting_the_right_goals",
                    "note": "See how objectives and measurable key results keep goals "
                    "actionable.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w12-planning-strategy-rec-open-3",
                    "title": "MIT strategic management lecture notes",
                    "bibliography_id": "manbis-mit-ocw",
                    "url": "https://ocw.mit.edu/courses/15-902-strategic-management-i-fall-2006/pages/lecture-notes/",
                    "note": "Use the Porter and resource-based view notes to compare "
                    "strategy frameworks.",
                    "publication_ready": True,
                },
            ],
            "materials": [{"key": "slide:manbis-010", "publication_ready": False}],
        },
    },
    {
        "id": "manbis-w13-organizing",
        "week": 13,
        "sub_cpmk": "Sub-CPMK 10",
        "title": "Organizational Structure, Groups, Teams and Human Resources",
        "display_title_id": "Struktur organisasi, kelompok, tim, dan sumber daya "
        "manusia",
        "prerequisites": ["manbis-w12-planning-strategy"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": [],
            "slide_numbers_by_key": {},
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. No matching lecture slide "
            "deck in the supplied archive.",
            "publication_ready": False,
            "material_keys": ["practice:manbis-009", "practice:manbis-010"],
            "supporting_materials": [
                {
                    "key": "practice:manbis-009",
                    "title": "Organization Design Exercise",
                    "kind": "practice",
                },
                {
                    "key": "practice:manbis-010",
                    "title": "Organizing Jigsaw Activity",
                    "kind": "practice",
                },
            ],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w13-organizing-read-open-1",
                    "title": "Organizational structure",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/10-1-organizational-structures-and-design",
                    "note": "Compare mechanistic and organic designs.",
                    "publication_ready": True,
                    "locator": "10.1",
                },
                {
                    "id": "manbis-w13-organizing-read-open-2",
                    "title": "Groups and teams",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/15-1-teamwork-in-the-workplace",
                    "note": "Identify team responsibilities and coordination "
                    "challenges.",
                    "publication_ready": True,
                    "locator": "15.1",
                },
                {
                    "id": "manbis-w13-organizing-read-open-3",
                    "title": "Human resource management",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/11-1-an-introduction-to-human-resource-management",
                    "note": "Explain the contribution of HR to organizational "
                    "objectives.",
                    "publication_ready": True,
                    "locator": "11.1",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w13-organizing-ex-1",
                    "title": "Organization Design Exercise",
                    "language": "id",
                    "kind": "practice_set",
                    "source": "Business Management course materials",
                    "publication_ready": False,
                },
                {
                    "id": "manbis-w13-organizing-ex-2",
                    "title": "Organizing Jigsaw Activity",
                    "language": "id",
                    "kind": "practice_set",
                    "source": "Business Management course materials",
                    "publication_ready": False,
                },
                {
                    "id": "manbis-w13-organizing-ex-open-3",
                    "title": "Team management review",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/15-chapter-review-questions",
                    "note": "Analyze team effectiveness.",
                    "publication_ready": True,
                    "locator": "Chapter 15, Chapter Review Questions",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w13-organizing-ex-open-4",
                    "title": "HR management review",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/11-chapter-review-questions",
                    "note": "Explain key HR responsibilities.",
                    "publication_ready": True,
                    "locator": "Chapter 11, Chapter Review Questions",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w13-organizing-rec-open-1",
                    "title": "Alternative organizational designs",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/4-3-organizational-designs-and-structures",
                    "note": "Compare functional, divisional and matrix structures.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w13-organizing-rec-open-2",
                    "title": "What makes teams effective",
                    "bibliography_id": "manbis-google-rework",
                    "url": "https://rework.withgoogle.com/intl/en/guides/understand-team-effectiveness",
                    "note": "Read the five team factors and the psychological safety "
                    "definition before the jigsaw activity.",
                    "publication_ready": True,
                },
            ],
            "materials": [
                {"key": "practice:manbis-009", "publication_ready": False},
                {"key": "practice:manbis-010", "publication_ready": False},
            ],
        },
    },
    {
        "id": "manbis-w13-business-model-application",
        "week": 13,
        "sub_cpmk": "Sub-CPMK 6",
        "title": "Business Model Canvas Application",
        "display_title_id": "Penerapan Business Model Canvas",
        "prerequisites": [
            "manbis-w03-business-model",
            "manbis-w05-distribution-promotion",
            "manbis-w06-financial-management",
        ],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": ["Business Model Canvas and Value Proposition Canvas"],
            "slide_numbers_by_key": {"slide:manbis-003c": [32, 33, 34, 35, 36, 37, 38]},
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP and schedule. Week 13 is an editorial project "
            "milestone tied to the 21 November business plan "
            "deadline.",
            "publication_ready": False,
            "material_keys": ["slide:manbis-003c"],
            "supporting_materials": [],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w13-business-model-application-read-open-1",
                    "title": "Integrated business model",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/11-2-designing-the-business-model",
                    "note": "Revisit the nine blocks using market and financial "
                    "evidence.",
                    "publication_ready": True,
                    "locator": "11.2",
                },
                {
                    "id": "manbis-w13-business-model-application-read-open-2",
                    "title": "Feasibility analysis",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/11-3-conducting-a-feasibility-analysis",
                    "note": "Test the commercial and operational assumptions of "
                    "a model.",
                    "publication_ready": True,
                    "locator": "11.3",
                },
                {
                    "id": "manbis-w13-business-model-application-read-open-3",
                    "title": "Business plan",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/11-4-the-business-plan",
                    "note": "Connect the canvas to a coherent written plan.",
                    "publication_ready": True,
                    "locator": "11.4",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w13-business-model-application-ex-open-1",
                    "title": "Business plan discussion",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/11-discussion-questions",
                    "note": "Critique assumptions and identify missing evidence.",
                    "publication_ready": True,
                    "locator": "Chapter 11, Discussion Questions",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w13-business-model-application-ex-open-2",
                    "title": "Complete a business model canvas",
                    "bibliography_id": "manbis-strategyzer-business-model-canvas",
                    "url": "https://www.strategyzer.com/library/the-business-model-canvas",
                    "note": "Fill nine blocks for a proposed venture and check "
                    "consistency. Download conditions may apply.",
                    "publication_ready": True,
                    "locator": "Official BMC template",
                    "kind": "practice_set",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w13-business-model-application-rec-open-1",
                    "title": "Marketing plan integration",
                    "bibliography_id": "manbis-openstax-entrepreneurship",
                    "url": "https://openstax.org/books/entrepreneurship/pages/8-5-marketing-strategy-and-the-marketing-plan",
                    "note": "Check alignment between customer segments, "
                    "channels and revenue streams.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w13-business-model-application-rec-open-2",
                    "title": "Business plan guide",
                    "bibliography_id": "manbis-sba",
                    "url": "https://www.sba.gov/business-guide/plan-your-business/write-your-business-plan",
                    "note": "Check the canvas assumptions against the sections of a "
                    "standard business plan.",
                    "publication_ready": True,
                },
            ],
            "materials": [{"key": "slide:manbis-003c", "publication_ready": False}],
        },
    },
    {
        "id": "manbis-w14-leading",
        "week": 14,
        "sub_cpmk": "Sub-CPMK 11",
        "title": "Individual Behavior, Leadership and Motivation",
        "display_title_id": "Perilaku individu, kepemimpinan, dan motivasi",
        "prerequisites": ["manbis-w12-planning-strategy"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": [],
            "slide_numbers_by_key": {},
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP and schedule. No matching slide deck is in the "
            "supplied archive. Local Robbins excerpts are in "
            "study.readings.",
            "publication_ready": False,
            "material_keys": [
                "material:manbis-robbins-ch15",
                "material:manbis-robbins-ch16",
                "material:manbis-robbins-ch17",
            ],
            "supporting_materials": [
                {
                    "key": "material:manbis-robbins-ch15",
                    "title": "Organizational Behavior",
                    "kind": "material",
                },
                {
                    "key": "material:manbis-robbins-ch16",
                    "title": "Leadership",
                    "kind": "material",
                },
                {
                    "key": "material:manbis-robbins-ch17",
                    "title": "Motivation",
                    "kind": "material",
                },
            ],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w14-leading-read-1",
                    "title": "Organizational Behavior",
                    "bibliography_id": "robbins",
                    "locator": "Chapter 15",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w14-leading-read-2",
                    "title": "Motivation",
                    "bibliography_id": "robbins",
                    "locator": "Chapter 17",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w14-leading-read-3",
                    "title": "Leadership",
                    "bibliography_id": "robbins",
                    "locator": "Chapter 16",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w14-leading-read-open-4",
                    "title": "Individual and cultural factors in employee performance",
                    "bibliography_id": "manbis-openstax-organizational-behavior",
                    "url": "https://openstax.org/books/organizational-behavior/pages/2-1-individual-and-cultural-factors-in-employee-performance",
                    "note": "Identify individual differences that influence "
                    "performance.",
                    "publication_ready": True,
                    "locator": "2.1",
                },
                {
                    "id": "manbis-w14-leading-read-open-5",
                    "title": "Leadership",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/13-1-the-nature-of-leadership",
                    "note": "Distinguish leadership from management.",
                    "publication_ready": True,
                    "locator": "13.1",
                },
                {
                    "id": "manbis-w14-leading-read-open-6",
                    "title": "Motivation theories",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/14-2-content-theories-of-motivation",
                    "note": "Compare needs-based approaches to employee motivation.",
                    "publication_ready": True,
                    "locator": "14.2",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w14-leading-ex-open-1",
                    "title": "Leadership review",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/13-chapter-review-questions",
                    "note": "Compare leadership concepts and behaviors.",
                    "publication_ready": True,
                    "locator": "Chapter 13, Chapter Review Questions",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w14-leading-ex-open-2",
                    "title": "Motivation review",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/14-chapter-review-questions",
                    "note": "Explain motivation theories in work situations.",
                    "publication_ready": True,
                    "locator": "Chapter 14, Chapter Review Questions",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w14-leading-rec-open-1",
                    "title": "Perception and behavior",
                    "bibliography_id": "manbis-openstax-organizational-behavior",
                    "url": "https://openstax.org/books/organizational-behavior/pages/3-1-the-perceptual-process",
                    "note": "Analyze how perception influences workplace interactions.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w14-leading-rec-open-2",
                    "title": "The puzzle of motivation",
                    "bibliography_id": "manbis-ted",
                    "url": "https://www.ted.com/talks/dan_pink_the_puzzle_of_motivation",
                    "note": "Contrast extrinsic rewards with autonomy, mastery and "
                    "purpose.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w14-leading-rec-open-3",
                    "title": "How great leaders inspire action",
                    "bibliography_id": "manbis-ted",
                    "url": "https://www.ted.com/talks/simon_sinek_how_great_leaders_inspire_action",
                    "note": "Use the golden circle to explain why a leadership message "
                    "resonates.",
                    "publication_ready": True,
                },
            ],
            "materials": [
                {"key": "material:manbis-robbins-ch15", "publication_ready": False},
                {"key": "material:manbis-robbins-ch16", "publication_ready": False},
                {"key": "material:manbis-robbins-ch17", "publication_ready": False},
            ],
        },
    },
    {
        "id": "manbis-w14-controlling",
        "week": 14,
        "sub_cpmk": "Sub-CPMK 12",
        "title": "Monitoring and Controlling",
        "display_title_id": "Pemantauan dan pengendalian",
        "prerequisites": ["manbis-w13-organizing"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": [],
            "slide_numbers_by_key": {},
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP and schedule. No matching slide deck is in the "
            "supplied archive. Local Robbins excerpts are in "
            "study.readings.",
            "publication_ready": False,
            "material_keys": ["material:manbis-robbins-ch18"],
            "supporting_materials": [
                {
                    "key": "material:manbis-robbins-ch18",
                    "title": "Controlling Activities and Operations",
                    "kind": "material",
                }
            ],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w14-controlling-read-1",
                    "title": "Controlling Activities and Operations",
                    "bibliography_id": "robbins",
                    "locator": "Chapter 18",
                    "publication_ready": False,
                    "note": "Private course excerpt. Check the chapter and edition "
                    "against the assigned BRP edition before "
                    "publication.",
                },
                {
                    "id": "manbis-w14-controlling-read-open-2",
                    "title": "Management control process",
                    "bibliography_id": "manbis-openstax-introduction-business-2e",
                    "url": "https://openstax.org/books/introduction-business-2e/pages/6-5-controlling",
                    "note": "Set standards, measure performance and choose "
                    "corrective action.",
                    "publication_ready": True,
                    "locator": "6.5",
                },
                {
                    "id": "manbis-w14-controlling-read-open-3",
                    "title": "Organizational control and employee responses",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/17-6-employees-responses-to-planning",
                    "note": "Relate feedback and control to employee performance.",
                    "publication_ready": True,
                    "locator": "17.6",
                },
                {
                    "id": "manbis-w14-controlling-read-open-4",
                    "title": "Performance measurement",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/9-6-measuring-and-evaluating-strategic-performance",
                    "note": "Connect performance indicators to strategic objectives.",
                    "publication_ready": True,
                    "locator": "9.6",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w14-controlling-ex-open-1",
                    "title": "Control systems review",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/17-chapter-review-questions",
                    "note": "Compare types of control and their timing.",
                    "publication_ready": True,
                    "locator": "Chapter 17, Chapter Review Questions",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w14-controlling-ex-open-2",
                    "title": "Planning and control case",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/17-critical-thinking-case",
                    "note": "Identify performance gaps and propose responses.",
                    "publication_ready": True,
                    "locator": "Chapter 17, Critical Thinking Case",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w14-controlling-rec-open-1",
                    "title": "Management by objectives",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/17-7-management-by-objectives-a-planning-and-control-technique",
                    "note": "Connect goal setting, feedback and control.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w14-controlling-rec-open-2",
                    "title": "Balanced scorecard primer",
                    "bibliography_id": "manbis-hbs",
                    "url": "https://online.hbs.edu/blog/post/balanced-scorecard",
                    "note": "Connect financial, customer, internal process and "
                    "learning measures.",
                    "publication_ready": True,
                },
            ],
            "materials": [
                {"key": "material:manbis-robbins-ch18", "publication_ready": False}
            ],
        },
    },
    {
        "id": "manbis-w15-management-case",
        "week": 15,
        "sub_cpmk": "Sub-CPMK 13",
        "title": "Management Problems and Case Study Presentation",
        "display_title_id": "Permasalahan manajemen dan presentasi studi kasus",
        "prerequisites": ["manbis-w14-controlling"],
        "reference": {
            "availability": "present",
            "audit_status": "Not Audited",
            "slide_file_titles": [],
            "slide_numbers_by_key": {},
            "lab_topic": None,
            "location_label": "Business Management / Course Materials",
            "question_codes": [],
            "provenance": "BRP Manbis 2026 pp. 3-6 and 2026/2027 lecture schedule. "
            "Local material inventory. No matching lecture slide "
            "deck in the supplied archive.",
            "publication_ready": False,
            "material_keys": ["material:manbis-011"],
            "supporting_materials": [
                {
                    "key": "material:manbis-011",
                    "title": "Organization Interview Case Study",
                    "kind": "material",
                }
            ],
        },
        "study": {
            "readings": [
                {
                    "id": "manbis-w15-management-case-read-open-1",
                    "title": "Evidence-based diagnosis",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/2-5-improving-the-quality-of-decision-making",
                    "note": "Separate symptoms from plausible causes and "
                    "evaluate alternatives.",
                    "publication_ready": True,
                    "locator": "2.5",
                },
                {
                    "id": "manbis-w15-management-case-read-open-2",
                    "title": "Evaluating organizational outcomes",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/9-6-measuring-and-evaluating-strategic-performance",
                    "note": "Select indicators to assess a proposed intervention.",
                    "publication_ready": True,
                    "locator": "9.6",
                },
            ],
            "exercises": [
                {
                    "id": "manbis-w15-management-case-ex-1",
                    "title": "Organization Interview Case Study",
                    "kind": "practice_set",
                    "source": "Business Management course materials",
                    "publication_ready": False,
                },
                {
                    "id": "manbis-w15-management-case-ex-open-2",
                    "title": "Leadership failure case",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/13-critical-thinking-case",
                    "note": "Identify problems and propose defensible "
                    "corrective actions.",
                    "publication_ready": True,
                    "locator": "Chapter 13, Critical Thinking Case",
                    "kind": "textbook",
                },
                {
                    "id": "manbis-w15-management-case-ex-open-3",
                    "title": "Management improvement case",
                    "bibliography_id": "manbis-openstax-introduction-business",
                    "url": "https://openstax.org/books/introduction-business/pages/6-critical-thinking-case",
                    "note": "Analyze a managerial problem and its operational "
                    "implications.",
                    "publication_ready": True,
                    "locator": "Chapter 6, Critical Thinking Case",
                    "kind": "textbook",
                },
            ],
            "recommended": [
                {
                    "id": "manbis-w15-management-case-rec-open-1",
                    "title": "Group decision-making",
                    "bibliography_id": "manbis-openstax-principles-management",
                    "url": "https://openstax.org/books/principles-management/pages/2-6-group-decision-making",
                    "note": "Use structured team discussion to compare "
                    "recommendations before presentation.",
                    "publication_ready": True,
                },
                {
                    "id": "manbis-w15-management-case-rec-open-2",
                    "title": "The Harvard case method",
                    "bibliography_id": "manbis-hbs",
                    "url": "https://www.hbs.edu/mba/academic-experience/the-case-method",
                    "note": "See how a case discussion moves from facts to a "
                    "defensible recommendation.",
                    "publication_ready": True,
                },
            ],
            "materials": [{"key": "material:manbis-011", "publication_ready": False}],
        },
    },
]

EDGES = [
    {
        "from": "manbis-w01-business-environment",
        "to": "manbis-w02-economics-and-ethics",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w01-business-environment",
        "to": "manbis-w03-business-ownership",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w03-business-ownership",
        "to": "manbis-w04-marketing-pricing",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w04-marketing-pricing",
        "to": "manbis-w05-distribution-promotion",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w03-business-ownership",
        "to": "manbis-w06-accounting",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w06-financial-management",
        "to": "manbis-w07-personal-finance",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w01-business-environment",
        "to": "manbis-w10-managers-decisions",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w10-managers-decisions",
        "to": "manbis-w11-managerial-challenges",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w11-managerial-challenges",
        "to": "manbis-w12-planning-strategy",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w12-planning-strategy",
        "to": "manbis-w13-organizing",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w03-business-model",
        "to": "manbis-w13-business-model-application",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w05-distribution-promotion",
        "to": "manbis-w13-business-model-application",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w06-financial-management",
        "to": "manbis-w13-business-model-application",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w12-planning-strategy",
        "to": "manbis-w14-leading",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w13-organizing",
        "to": "manbis-w14-controlling",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w14-controlling",
        "to": "manbis-w15-management-case",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w01-business-environment",
        "to": "manbis-w03-business-model",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w03-business-ownership",
        "to": "manbis-w06-financial-management",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
    {
        "from": "manbis-w06-accounting",
        "to": "manbis-w07-personal-finance",
        "basis": "team_proposal_illustrative",
        "audit_status": "Not Audited",
    },
]


@normalize_course
def build() -> dict:
    return {
        "schema_version": "1.0",
        "course": COURSE,
        "nodes": TOPICS,
        "edges": EDGES,
    }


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
