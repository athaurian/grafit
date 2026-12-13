"""Structural and status validation for loaded courses."""

from __future__ import annotations

from collections.abc import Mapping

from grafit_engine.course.model import STATUSES, Course


def validate(course: Course, statuses: Mapping[str, str]) -> tuple[str, ...]:
    """Return structural and status errors as short messages."""
    errors: list[str] = []
    ids = [topic.id for topic in course.topics]
    if len(ids) != len(set(ids)):
        errors.append("duplicate topic id")
    known = set(ids)

    weeks = {topic.id: topic.week for topic in course.topics}
    seen_edges: set[tuple[str, str]] = set()
    connections: dict[str, set[str]] = {topic_id: set() for topic_id in ids}
    for edge in course.edges:
        pair = (edge.source, edge.target)
        if pair in seen_edges:
            errors.append(f"duplicate edge: {edge.source} -> {edge.target}")
        seen_edges.add(pair)
        if edge.source not in known or edge.target not in known:
            errors.append(
                f"edge references an unknown topic: {edge.source} -> {edge.target}"
            )
            continue
        if weeks[edge.source] >= weeks[edge.target]:
            errors.append(
                f"edge does not move to a later week: {edge.source} -> {edge.target}"
            )
        connections[edge.source].add(edge.target)
        connections[edge.target].add(edge.source)

    incoming: dict[str, list[str]] = {topic.id: [] for topic in course.topics}
    for edge in course.edges:
        if edge.target in incoming:
            incoming[edge.target].append(edge.source)
    for index, topic in enumerate(course.topics):
        if index > 0 and not incoming[topic.id]:
            errors.append(f"{topic.id} has no incoming edge")
        if list(topic.prerequisites) != incoming[topic.id]:
            errors.append(f"{topic.id} prerequisites do not match incoming edges")

    adjacency: dict[str, list[str]] = {topic.id: [] for topic in course.topics}
    for edge in course.edges:
        if edge.source in adjacency and edge.target in adjacency:
            adjacency[edge.source].append(edge.target)
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> None:
        if node in visiting:
            errors.append("cycle in prerequisite graph")
            return
        if node in visited:
            return
        visiting.add(node)
        for child in adjacency[node]:
            visit(child)
        visiting.remove(node)
        visited.add(node)

    for node in adjacency:
        visit(node)

    if ids:
        reachable = {ids[0]}
        queue = [ids[0]]
        while queue:
            current = queue.pop()
            for neighbor in connections[current]:
                if neighbor not in reachable:
                    reachable.add(neighbor)
                    queue.append(neighbor)
        if reachable != known:
            errors.append("not every topic is connected to the root topic")

    bibliography_by_id = {entry.id: entry for entry in course.bibliography}
    if len(course.bibliography) != len(bibliography_by_id):
        errors.append("duplicate bibliography id")

    seen_study_ids: set[str] = set()
    for topic in course.topics:
        study = topic.study
        if study is None:
            continue
        for item in (*study.readings, *study.exercises, *study.recommended):
            if item.id in seen_study_ids:
                errors.append(f"duplicate study item id: {item.id}")
            seen_study_ids.add(item.id)
            if item.bibliography_id is None:
                continue
            entry = bibliography_by_id.get(item.bibliography_id)
            if entry is None:
                errors.append(
                    f"{topic.id} study item references an unknown bibliography entry: "
                    f"{item.bibliography_id}"
                )
            elif item.publication_ready and not entry.publication_ready:
                errors.append(
                    f"{topic.id} published study item references an unpublished "
                    f"bibliography entry: {item.bibliography_id}"
                )
        material_keys = set(topic.reference.material_keys)
        seen_material_keys: set[str] = set()
        for material in study.materials:
            if material.key not in material_keys:
                errors.append(
                    f"{topic.id} study material references an unknown key: "
                    f"{material.key}"
                )
            if material.key in seen_material_keys:
                errors.append(
                    f"{topic.id} study material contains a duplicate key: "
                    f"{material.key}"
                )
            seen_material_keys.add(material.key)

    for topic_id, status in statuses.items():
        if topic_id not in known:
            errors.append(f"status for unknown topic: {topic_id}")
        elif status not in STATUSES:
            errors.append(f"unsupported status: {status}")
    return tuple(errors)
