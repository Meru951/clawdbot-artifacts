#!/usr/bin/env python3
"""Compare Mary's corrections against human proofreader's marks."""

import fitz
import json
import os
from pathlib import Path

def load_human_annotations(pdf_path, pages=None):
    """Extract all annotations from the human-marked PDF."""
    doc = fitz.open(pdf_path)
    
    annotations = []
    for page_num in range(len(doc)):
        if pages and (page_num + 1) not in pages:
            continue
            
        page = doc[page_num]
        annots = list(page.annots()) if page.annots() else []
        
        for annot in annots:
            atype = annot.type[1]
            content = annot.info.get("content", "")
            rect = annot.rect
            
            # Get text near annotation
            expanded = fitz.Rect(rect.x0 - 30, rect.y0 - 5, rect.x1 + 30, rect.y1 + 5)
            context = page.get_text("text", clip=expanded).replace('\n', ' ')[:60]
            
            # Categorize
            if "roman" in content.lower() or "italic" in content.lower():
                category = "formatting"
            elif atype == "Text":
                category = "query"
            elif atype == "Highlight" and len(content) > 10:
                category = "query"
            elif atype in ["Caret", "StrikeOut"]:
                category = "correction"
            else:
                category = "other"
            
            annotations.append({
                "page": page_num + 1,
                "type": atype,
                "content": content,
                "context": context,
                "category": category
            })
    
    doc.close()
    return annotations

def load_mary_results(results_path):
    """Load Mary's proofread results."""
    with open(results_path) as f:
        data = json.load(f)
    
    results = []
    for item in data:
        page = item.get("page_index", 0) + 1  # Mary uses 0-indexed
        results.append({
            "page": page,
            "kind": item.get("kind", ""),
            "before": item.get("before", ""),
            "after": item.get("after", ""),
            "question": item.get("question", "")
        })
    
    return results

def compare(human_annotations, mary_results, page_offset=0):
    """Compare human vs Mary corrections."""
    
    # Adjust Mary's page numbers if there's an offset
    for m in mary_results:
        m["adjusted_page"] = m["page"] + page_offset
    
    # Count by page
    human_by_page = {}
    mary_by_page = {}
    
    for h in human_annotations:
        p = h["page"]
        if p not in human_by_page:
            human_by_page[p] = {"corrections": 0, "formatting": 0, "queries": 0}
        if h["category"] == "correction":
            human_by_page[p]["corrections"] += 1
        elif h["category"] == "formatting":
            human_by_page[p]["formatting"] += 1
        elif h["category"] == "query":
            human_by_page[p]["queries"] += 1
    
    for m in mary_results:
        p = m["adjusted_page"]
        if p not in mary_by_page:
            mary_by_page[p] = {"corrections": 0, "queries": 0}
        if m["kind"] == "correction":
            mary_by_page[p]["corrections"] += 1
        else:
            mary_by_page[p]["queries"] += 1
    
    return human_by_page, mary_by_page

if __name__ == "__main__":
    human_pdf = "manuscripts/Original_Between Yesterday and Tomorrow.pdf"
    mary_results = "pdf-markup-proofreader/output/full_test/proofread_results.json"
    
    if os.path.exists(mary_results):
        human = load_human_annotations(human_pdf)
        mary = load_mary_results(mary_results)
        
        print(f"Human annotations: {len(human)}")
        print(f"Mary corrections: {len(mary)}")
        
        # Corrections only (exclude formatting)
        human_corrections = [h for h in human if h["category"] == "correction"]
        mary_corrections = [m for m in mary if m["kind"] == "correction"]
        
        print(f"\nHuman corrections (typos/errors): {len(human_corrections)}")
        print(f"Mary corrections: {len(mary_corrections)}")
    else:
        print(f"Waiting for Mary's results at: {mary_results}")
