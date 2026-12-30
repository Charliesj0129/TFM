#!/usr/bin/env python3
"""匯入私人教材到 work/。PDF 頁碼從 1 起算，範圍可用 3 或 3-12。"""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def ingest(file, pages=None, *, parent=None):
    file = Path(file)
    if not file.is_file():
        raise ValueError("找不到教材")
    ext = file.suffix.lower()
    if ext not in (".pdf", ".pptx", ".docx", ".md", ".txt"):
        raise ValueError("支援 pdf、pptx、docx、md、txt。其他格式請先轉成 PDF。")
    if pages and (ext != ".pdf" or not re.fullmatch(r"[1-9]\d*(-[1-9]\d*)?", pages)):
        raise ValueError("選頁只適用於 PDF，從 1 開始，例如 3 或 3-12")
    stem = re.sub(r"[^\w-]+", "_", file.stem)[:60]
    parent = parent or ROOT / "work"
    output = parent / stem
    # 同名原稿或前一輪匯入結果都保留，避免圖表混在一起。
    suffix = 1
    while output.exists():
        suffix += 1
        output = parent / f"{stem}-{suffix}"
    result, inspect = [], []
    if ext == ".pdf":
        import pymupdf

        with pymupdf.open(file) as doc:
            if doc.needs_pass:
                raise ValueError("PDF 需解鎖，請提供可讀取的副本")
            a, b = map(int, (pages.split("-") * 2)[:2]) if pages else (1, len(doc))
            if a > b or b > len(doc):
                raise ValueError(f"頁碼範圍不在此 PDF 的 1 到 {len(doc)} 頁內")
            output.mkdir(parents=True)
            for i in range(a, b + 1):
                page = doc[i - 1]
                body = page.get_text().strip()
                page.get_pixmap(dpi=110).save(output / f"p{i:03}.png")
                if (
                    len(body) < 80
                    or page.get_images()
                    or page.get_drawings()
                    or "\ufffd" in body
                ):
                    inspect.append(i)
                result.append((i, body))
    else:
        output.mkdir(parents=True)
        if ext == ".pptx":
            from pptx import Presentation

            for i, slide in enumerate(Presentation(str(file)).slides, 1):
                parts = []
                for j, shape in enumerate(slide.shapes):
                    if shape.has_text_frame:
                        parts.append(shape.text_frame.text)
                    if shape.has_table:
                        parts.extend(
                            " | ".join(c.text for c in row.cells)
                            for row in shape.table.rows
                        )
                    if shape.shape_type == 13:
                        image = shape.image
                        (output / f"p{i:03}_{j}.{image.ext}").write_bytes(image.blob)
                    if not shape.has_text_frame or shape.has_table:
                        inspect.append(i)
                if slide.has_notes_slide:
                    parts.append("[備忘稿] " + slide.notes_slide.notes_text_frame.text)
                body = "\n".join(parts)
                if len(body) < 40:
                    inspect.append(i)
                result.append((i, body))
        elif ext == ".docx":
            from docx import Document

            doc = Document(str(file))
            parts = [p.text for p in doc.paragraphs]
            parts.extend(
                " | ".join(c.text for c in row.cells)
                for t in doc.tables
                for row in t.rows
            )
            for i, rel in enumerate(doc.part.rels.values()):
                if rel.reltype.endswith("/image") and not rel.is_external:
                    image = rel.target_part
                    (output / f"image-{i}{Path(image.partname).suffix}").write_bytes(
                        image.blob
                    )
            result.append((1, "\n".join(parts)))
            inspect.append(1)
        else:
            result.append((1, file.read_text("utf-8-sig")))
    if ext in (".pdf", ".pptx"):
        heading = "PDF 檔案第 {} 頁" if ext == ".pdf" else "第 {} 張投影片"
        body = "\n\n".join(
            f"## {heading.format(i)}\n\n{t or '（沒有文字，請看圖）'}"
            for i, t in result
        )
    else:
        # 純文字與文件沒有可靠的換頁資訊。保留作者原本的段落定位。
        body = result[0][1]
    (output / "pages.md").write_text(body, "utf8")
    print(f"{len(result)} 個單位 → {output}")
    if ext == ".pdf":
        print("PDF 檔案順序與印刷頁碼可能不同，請核對圖片。")
    elif ext in (".docx", ".pptx"):
        print(
            "原稿的公式、物件與版面要另外核對。DOCX 整份算一單位，PPTX 每張算一單位。"
        )
    print("優先看圖或核對原稿的單位", ", ".join(map(str, sorted(set(inspect)))) or "無")
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("pages", nargs="?")
    args = parser.parse_args()
    try:
        ingest(args.file, args.pages)
    except ValueError as e:
        parser.error(str(e))
