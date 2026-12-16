"""Validate cross-field evidence IDs, source integrity and epistemic labels."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SOURCE_TYPES = {
    "source_model",
    "formal_source",
    "research_notes",
    "peer_reviewed_observation",
    "observatory_release",
    "observatory_analysis",
    "peer_reviewed_controversial",
    "theoretical_model",
    "peer_reviewed_theoretical_review",
    "peer_reviewed_theoretical_source",
    "internal_reproducible_computation",
}


def _require(condition: bool, message: str) -> None:
    """Raise a validation error even when Python is run with optimization."""
    if not condition:
        raise ValueError(message)


def validate(root: Path = ROOT) -> dict[str, object]:
    registry = json.loads((root / "data" / "evidence.json").read_text(encoding="utf-8"))
    references = json.loads((root / "data" / "sources.json").read_text(encoding="utf-8"))
    sources = references["sources"]
    claims = registry["evidence"]
    vocabulary = set(registry["status_vocabulary"])
    ids = [r["id"] for r in sources]
    claim_ids = [c["id"] for c in claims]

    _require(len(ids) == len(set(ids)), "duplicate source ID")
    _require(len(claim_ids) == len(set(claim_ids)), "duplicate claim ID")
    _require(len(claims) >= 20 and len(sources) >= 15, "unexpectedly small corpus")

    for src in sources:
        _require(bool(src.get("id")) and isinstance(src.get("url"), str)
                 and src["url"].startswith("https://"), "malformed source")
        _require(bool(src.get("title")) and bool(src.get("type")),
                 "source missing description")
        _require(src["type"] in SOURCE_TYPES,
                 "unknown source type: " + str(src["type"]))

    for claim in claims:
        cid = claim.get("id", "<missing-id>")
        _require(claim.get("status") in vocabulary, f"unknown evidence status {cid}")
        _require(bool(claim.get("claim")) and bool(claim.get("description"))
                 and bool(claim.get("domain")), f"empty claim {cid}")
        _require(bool(str(claim.get("limits", "")).strip())
                 and bool(claim.get("relevance_to_global_rotation")),
                 f"unqualified claim {cid}")
        source_ids = claim.get("source_ids")
        _require(isinstance(source_ids, list) and bool(source_ids),
                 f"uncited claim {cid}")
        _require(all(source_id in ids for source_id in source_ids),
                 f"invalid citation {cid}")

    counts = {status: sum(1 for claim in claims if claim["status"] == status)
              for status in sorted(vocabulary)}
    return {"status": "PASS_SCHEMA_AND_CITATIONS", "claims": len(claims),
            "sources": len(sources), "status_counts": counts,
            "warning": "This checks internal registry consistency, NOT publication accuracy or scientific validation."}


def main() -> None:
    print(json.dumps(validate(), indent=2))


if __name__ == "__main__":
    main()
