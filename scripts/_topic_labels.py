"""Canonical display labels and outcome normalization for course builders."""

from __future__ import annotations

import re
from collections.abc import Callable
from functools import wraps
from typing import Any

TOPIC_LABELS: dict[str, dict[str, str]] = {
    "calc1": {
        "calc1-w01-real-number-system-and-functions": "Real number system and "
        "functions",
        "calc1-w02-function-algebra-and-inverses": "Function algebra and inverse "
        "functions",
        "calc1-w02-limit-definitions-and-theorems": "Limit definitions and theorems",
        "calc1-w03-continuity-and-transcendental-limits": "Continuity and limits of "
        "transcendental functions",
        "calc1-w04-infinite-limits-and-asymptotes": "Infinite limits and asymptotes",
        "calc1-w05-derivative-fundamentals": "Derivative fundamentals and "
        "differentiation rules",
        "calc1-w06-advanced-derivative-techniques": "Advanced derivative techniques",
        "calc1-w07-applications-of-derivatives": "Applications of derivatives",
        "calc1-w09-indefinite-integrals": "Indefinite integrals",
        "calc1-w10-integration-techniques-basic": "Integration techniques: "
        "substitution, integration by parts, and trigonometric integrals",
        "calc1-w11-integration-techniques-advanced": "Integration techniques: "
        "trigonometric substitution and partial fractions",
        "calc1-w12-definite-integrals": "Definite integrals and the fundamental "
        "theorem of calculus",
        "calc1-w13-integral-average-value-and-improper-integrals": "Average value and "
        "improper integrals",
        "calc1-w13-integral-applications-area-and-volume": "Integral applications: "
        "area and volume",
        "calc1-w14-curve-length-and-surface-area": "Curve length and surface area of "
        "revolution",
    },
    "ddp1": {
        "ddp1-w01-introduction": "Introduction to programming and computer systems",
        "ddp1-w02-variables": "Variables, data types, and number systems",
        "ddp1-w03-control": "Control mechanisms: selection and repetition",
        "ddp1-w04-strings": "Strings",
        "ddp1-w05-text-files": "Text files and exceptions",
        "ddp1-w06-functions": "Functions, parameter passing, and type hints",
        "ddp1-w07-collections": "Lists, tuples, and mutability",
        "ddp1-w10-sets-dictionaries": "Sets, dictionaries, and randomness",
        "ddp1-w11-recursion": "Recursion",
        "ddp1-w12-oop-classes": "Introduction to object-oriented programming, classes, "
        "and namespaces",
        "ddp1-w13-oop-design": "Design of classes and modules",
        "ddp1-w13-gui": "Graphical user interface (GUI)",
        "ddp1-w14-inheritance": "Inheritance, duck typing, and polymorphism",
        "ddp1-w15-advanced": "Binary files and further exception handling",
        "ddp1-w15-functional": "Lambdas, iterators, generators, and decorators",
        "ddp1-w16-advanced-topics": "Advanced topics",
    },
    "dm1": {
        "dm1-w01-propositional-logic": "Propositions, logical operators, and truth "
        "tables",
        "dm1-w02-propositional-logic-applications": "Applications of propositional "
        "logic",
        "dm1-w02-satisfiability-and-equivalence": "Satisfiability and logical "
        "equivalence",
        "dm1-w03-predicates-and-quantifiers": "Predicates and quantifiers",
        "dm1-w03-predicate-equivalence-and-translation": "Predicate equivalence, "
        "negation, and translation",
        "dm1-w04-nested-quantifiers": "Nested quantifiers and translation",
        "dm1-w05-rules-of-inference": "Rules of inference",
        "dm1-w06-direct-and-indirect-proofs": "Direct and indirect proof methods",
        "dm1-w07-proof-strategies": "Biconditional proofs, proof by cases, and "
        "counterexamples",
        "dm1-w09-sets": "Sets and set operations",
        "dm1-w10-sets-continued": "Sets: continued",
        "dm1-w10-relations-and-functions": "Relations and functions",
        "dm1-w10-sequences-and-summations": "Sequences, recurrences, and summations",
        "dm1-w11-countability": "Countability of infinite sets",
        "dm1-w11-mathematical-induction": "Mathematical induction",
        "dm1-w12-induction-continuation-and-strong-induction": "Mathematical induction "
        "continued and strong induction",
        "dm1-w13-basic-counting-rules": "Basic counting rules",
        "dm1-w13-pigeonhole-principle": "Pigeonhole principle",
        "dm1-w14-permutations-and-combinations": "Permutations and combinations",
        "dm1-w15-combinatorial-variants-and-binomial-coefficients": "Permutation and "
        "combination variants and binomial coefficients",
    },
    "kombistek": {
        "kombistek-w01-foundations": "Foundations of business communication and AI",
        "kombistek-w02-writing-process": "The three-step writing process",
        "kombistek-w03-completing-messages": "Planning and completing business "
        "messages",
        "kombistek-w04-business-messages": "Business messages and audience needs",
        "kombistek-w05-digital-media": "Digital, social, and visual media",
        "kombistek-w06-brief-messages": "Brief messages",
        "kombistek-w07-persuasive-messages": "Negative and persuasive messages",
        "kombistek-w09-reports-research": "Finding and evaluating information for "
        "reports",
        "kombistek-w10-writing-reports": "Writing and completing reports and proposals",
        "kombistek-w11-presentations": "Developing and delivering business "
        "presentations",
        "kombistek-w12-employment": "Employment messages and interviews",
        "kombistek-w13-cv-interview": "CV and interview preparation",
        "kombistek-w14-proposal-presentation": "Business proposal presentation",
        "kombistek-w15-presentation-review": "Presentation feedback and reflection",
    },
    "manbis": {
        "manbis-w01-business-environment": "Taking risks and making profits in the "
        "dynamic business environment",
        "manbis-w02-economics-and-ethics": "Economics, ethics, and social "
        "responsibility",
        "manbis-w03-business-ownership": "Business ownership and entrepreneurship",
        "manbis-w03-business-model": "Business model design and testing",
        "manbis-w04-marketing-pricing": "Marketing, product development, and pricing",
        "manbis-w05-distribution-promotion": "Distribution and effective promotion",
        "manbis-w06-accounting": "Accounting and financial information",
        "manbis-w06-financial-management": "Financial management",
        "manbis-w07-personal-finance": "Financial management continued and personal "
        "finance",
        "manbis-w10-managers-decisions": "Managers in the workplace and decision "
        "making",
        "manbis-w11-managerial-challenges": "Managerial constraints, managing change, "
        "and global management",
        "manbis-w12-planning-strategy": "Planning, goal setting, and strategy",
        "manbis-w13-organizing": "Organizational structure, groups, teams, and human "
        "resources",
        "manbis-w13-business-model-application": "Business model canvas application",
        "manbis-w14-leading": "Individual behavior, leadership, and motivation",
        "manbis-w14-controlling": "Monitoring and controlling",
        "manbis-w15-management-case": "Management problems and case study presentation",
    },
    "psd": {
        "psd-w01-digital-systems-and-information": "Digital systems, information, and "
        "number systems",
        "psd-w02-floating-point-numbers": "Floating-point numbers",
        "psd-w03-binary-logic-and-optimization": "Binary logic, Boolean algebra, and "
        "circuit optimization",
        "psd-w04-karnaugh-maps-and-additional-gates": "Karnaugh maps and additional "
        "logic gates",
        "psd-w05-combinational-design-and-decoders": "Combinational circuit design and "
        "decoders",
        "psd-w06-encoding-selection-and-arithmetic": "Encoding, multiplexers, and "
        "binary arithmetic",
        "psd-w07-arithmetic-functions-and-review": "Binary adders, subtractors, and "
        "arithmetic functions",
        "psd-w09-sequential-circuits-and-analysis": "Sequential circuits, latches, "
        "flip-flops, and analysis",
        "psd-w10-sequential-analysis-and-design": "Sequential circuit analysis and "
        "design",
        "psd-w11-sequential-design-project": "Sequential circuit design project",
        "psd-w12-registers-and-register-transfers": "Registers and register transfers",
        "psd-w13-microoperations-shift-registers-and-counters": "Microoperations, "
        "shift registers, and counters",
        "psd-w14-counters-register-cells-and-buses": "Counters, register cells, and "
        "bus-based transfers",
        "psd-w15-memory-basics": "Memory basics",
    },
}


def _outcomes(value: Any, topic_id: str) -> list[str]:
    if isinstance(value, list):
        if not value or not all(isinstance(item, str) and item for item in value):
            raise ValueError(f"{topic_id}: sub_cpmks must contain nonempty strings")
        return value
    if not isinstance(value, str):
        raise ValueError(f"{topic_id}: sub_cpmk must be a string")
    numbers = re.findall(r"\d+", value) if "Sub-CPMK" in value else []
    if not numbers:
        raise ValueError(f"{topic_id}: no Sub-CPMK numbers in {value!r}")
    return [f"Sub-CPMK {number}" for number in numbers]


def normalize_course(
    builder: Callable[..., dict[str, Any]],
) -> Callable[..., dict[str, Any]]:
    """Decorate a builder so its returned dataset uses the current topic contract."""

    @wraps(builder)
    def normalized(*args: Any, **kwargs: Any) -> dict[str, Any]:
        return apply_topic_labels(builder(*args, **kwargs))

    return normalized


def apply_topic_labels(dataset: dict[str, Any]) -> dict[str, Any]:
    """Add display titles and normalize outcomes before schema validation."""
    course_id = dataset["course"]["id"]
    labels = TOPIC_LABELS[course_id]
    nodes = dataset["nodes"]
    node_ids = {node["id"] for node in nodes}
    if node_ids != set(labels):
        missing = sorted(node_ids - set(labels))
        stale = sorted(set(labels) - node_ids)
        raise ValueError(f"{course_id}: label coverage mismatch: {missing=}, {stale=}")

    normalized = []
    for node in nodes:
        item: dict[str, Any] = {}
        for key, value in node.items():
            if key in {"sub_cpmk", "sub_cpmks"}:
                item["sub_cpmks"] = _outcomes(value, node["id"])
            elif key == "title":
                item["title"] = value
                item["display_title"] = labels[node["id"]]
            else:
                item[key] = value
        normalized.append(item)
    dataset["nodes"] = normalized
    return dataset
