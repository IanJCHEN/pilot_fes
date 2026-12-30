"""Build the browser dataset and local embedding similarity index.

Inputs QS_full/exports/questionnaires.json and the cached BAAI/bge-m3 model.
Outputs data/catalogue.js, semantic-neighbors.js and a reproducibility receipt.
Published source files remain read-only. Inference runs entirely on this machine.
"""

import argparse
import base64
import hashlib
import json
import os
import re
import time
from datetime import UTC, datetime
from pathlib import Path

os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

APP = Path(__file__).resolve().parents[1]
FULL = APP.parent


def normalized(text):
    return re.sub(r"[^\w]+", " ", (text or "").casefold(), flags=re.UNICODE).strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--device", default="cpu", choices=["cpu", "mps"])
    args = parser.parse_args()
    started = time.monotonic()
    source = FULL / "exports/questionnaires.json"
    raw = source.read_bytes()
    payload = json.loads(raw)
    papers, questions = [], []
    for paper in payload["papers"]:
        bibliography = paper["bibliography"]
        authors = [
            a.get("lastName") or a.get("name", "")
            for a in bibliography.get("creators", [])
            if a.get("creatorType") == "author"
        ]
        year = re.search(r"(?:19|20)\d{2}", bibliography.get("date", ""))
        citation = (
            " & ".join(authors[:2]) if len(authors) <= 2 else authors[0] + " et al."
        )
        citation += " " + (year[0] if year else "")
        study = paper["study"]
        evidence = [
            {
                **e,
                "image_url": "../" + e["image"] if e.get("image") else None,
                "text_url": "../" + (e.get("native_text") or e.get("word_blocks", "")),
            }
            for e in paper["form_evidence"]
        ]
        for entry in evidence:
            if entry.get("word_blocks"):
                blocks = json.loads((FULL / entry["word_blocks"]).read_text())
                entry["inline_text"] = "\n\n".join(block["text"] for block in blocks)
        papers.append(
            {
                "id": paper["paper_id"],
                "title": bibliography["title"],
                "citation": citation,
                "year": year[0] if year else None,
                "authors": ", ".join(authors),
                "doi": bibliography.get("DOI"),
                "journal": bibliography.get("publicationTitle"),
                "study": study,
                "evidence": evidence,
                "issues": paper["issues"],
                "instruments": paper["instruments"],
                "question_ids": [],
            }
        )
        for q in paper["questions"]:
            question = {**q, "paper_id": paper["paper_id"], "index": len(questions)}
            question["exact_key"] = (
                normalized(q["text_transcribed"])
                + "|"
                + normalized(q.get("subitem_label"))
                + "|"
                + q["primary_category"]
            )
            questions.append(question)
            papers[-1]["question_ids"].append(q["question_id"])
    texts = []
    for q in questions:
        anchors = " / ".join(o["label"] for o in q["options"] if o["label"])
        texts.append(
            "Question: "
            + q["text_transcribed"]
            + (" Topic: " + q["subitem_label"] if q.get("subitem_label") else "")
            + (" Response labels: " + anchors if anchors else "")
        )
    text_hash = hashlib.sha256(
        json.dumps(texts, ensure_ascii=False).encode()
    ).hexdigest()
    cache = APP / "data/embeddings.npz"
    import numpy as np

    if cache.exists():
        cached = np.load(cache, allow_pickle=False)
        assert (
            cached["text_hash"].item() == text_hash
        ), "Text changed. Remove the generated embedding cache to rebuild."
        vectors = cached["vectors"]
    else:
        import torch
        from huggingface_hub import snapshot_download
        from sentence_transformers import SentenceTransformer

        torch.set_num_threads(6)
        snapshot = snapshot_download("BAAI/bge-m3", local_files_only=True)
        model = SentenceTransformer(snapshot, device=args.device, local_files_only=True)
        model.max_seq_length = 256
        vectors = model.encode(
            texts,
            batch_size=24,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=True,
        )
        np.savez_compressed(cache, vectors=vectors, text_hash=np.array(text_hash))
    assert vectors.shape[0] == len(questions) and np.isfinite(vectors).all()
    similarities = np.clip(vectors @ vectors.T, 0, 1)
    quantized = np.rint(similarities * 10000).astype("<u2")
    assert np.max(np.abs(similarities - quantized.astype(float) / 10000)) <= 0.000051
    # A dense symmetric matrix retains every candidate and permits browser-side
    # threshold/category changes with identical results across entry points.
    semantic = {
        "model": "BAAI/bge-m3",
        "dimensions": int(vectors.shape[1]),
        "input": "question wording + subitem + response labels",
        "default_threshold": 0.86,
        "score_scale": 10000,
        "size": len(questions),
        "matrix_encoding": "base64 little-endian uint16 row-major",
        "matrix": base64.b64encode(quantized.tobytes()).decode(),
    }
    data = {
        "papers": papers,
        "questions": questions,
        "metadata": {
            "source_sha256": hashlib.sha256(raw).hexdigest(),
            "built_at": datetime.now(UTC).isoformat(),
            "collection": payload["collection_name"],
            "review_status": payload["status"],
        },
    }
    (APP / "data/catalogue.js").write_text(
        "window.QS_DATA = "
        + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        + ";\n"
    )
    (APP / "data/semantic-neighbors.js").write_text(
        "window.QS_SEMANTIC = " + json.dumps(semantic, separators=(",", ":")) + ";\n"
    )
    # Aggregate checks are reproducible, while semantic-equivalence accuracy
    # remains an exploratory research judgement.
    receipt = {
        "built_at": data["metadata"]["built_at"],
        "papers": len(papers),
        "question_fields": len(questions),
        "response_options": sum(len(q["options"]) for q in questions),
        "model": semantic["model"],
        "device": args.device,
        "dimensions": semantic["dimensions"],
        "source_sha256": data["metadata"]["source_sha256"],
        "embedding_input_sha256": text_hash,
        "matrix_symmetric": bool(np.array_equal(quantized, quantized.T)),
        "all_diagonal_scores_one": bool(np.all(np.diag(quantized) == 10000)),
        "same_category_neighbors_at_default": {
            q["question_id"]: int(
                sum(
                    similarities[q["index"], j] >= 0.86
                    and q["primary_category"] == other["primary_category"]
                    for j, other in enumerate(questions)
                )
            )
            for q in questions
            if q["question_id"]
            in ["XD6VK9K3-3", "DLMGBCJP-5", "NTXF2JYZ-thermal_sensation"]
        },
        "seconds": round(time.monotonic() - started, 2),
    }
    assert receipt["matrix_symmetric"] and receipt["all_diagonal_scores_one"]
    (APP / "process/data-build.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()
