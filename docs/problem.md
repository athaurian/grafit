# Problem

Grafit addresses the study workflow of a first-year Fasilkom UI student who takes more than one course in one semester.

## The problem

Course material is spread across different places:

- SCELE course pages
- Weekly plans
- Lecture slides
- Readings
- Personal notes

A student must reconstruct the weekly order, guess the prerequisite relationships, and track progress in a separate place. The cost is duplicated search, missed prerequisites, and progress that is hard to compare across courses.

## Who it is for

The primary user is a first-year Fasilkom UI student who takes more than one course. The secondary user is a teammate or reviewer who checks whether the course data and learning order are accurate.

## How Grafit responds

Grafit combines the weekly plan with the learning dependencies. It adds the published study content and browser-local progress. The four views answer four questions.

| View     | Question                                       |
| :------- | :--------------------------------------------- |
| Matrix   | What is planned for each week                  |
| Graph    | What precedes and follows a topic              |
| Study    | Which readings and exercises belong to a topic |
| Overview | How much of each course is covered             |

## Scope and limits

- Prerequisite edges are team proposals, not official curriculum requirements
- Recommendations are not official academic guidance
- Progress is stored in the browser. The API receives the current statuses to compute views and does not persist them
- Course data is curated from public sources and the team's local course records
- The project does not replace SCELE or the official course plan

## Evidence

The repository ships six curated course datasets. The Matrix and Graph model the weekly topics and the authored prerequisite edges. The Study view publishes the selected topic's study content with public links and its bibliography. The Overview view reports coverage per course from the same browser-local progress.

The team has not run a formal user study. The problem statement is based on the team's own course workflow and the structure of the course material, without invented survey numbers.
