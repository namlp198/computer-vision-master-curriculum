#!/usr/bin/env python3
"""Dựng repo từ CURRICULUM.md: README module/luồng/capstone, khung bài học và lab.

    python tools/build_repo.py .

README và tài liệu trích xuất được sinh lại mỗi lần chạy. Bài học và lab chỉ bị
ghi đè khi còn là khung (còn dòng đánh dấu SKELETON); tệp đã viết tay được giữ nguyên.
"""
import re
import sys
from pathlib import Path

SKELETON = "**Trạng thái:** khung"

MODULES = {
    1: "01-math",
    2: "02-image-processing",
    3: "03-camera-imaging",
    4: "04-ml-dl",
    5: "05-2d-perception",
    6: "06-ros2-perception",
    7: "07-3d-vision",
    8: "08-state-estimation-fusion",
    9: "09-robotics-vision",
    10: "10-cuda-edge-ai",
    11: "11-realtime-systems",
    12: "12-advanced-perception",
    13: "13-simulation-synthetic",
    14: "14-automotive-vision",
    15: "15-humanoid-vision",
}

TRACKS = {
    "T1": "t1-software-engineering",
    "T2": "t2-data-research",
    "T3": "t3-testing-safety",
}

CAPSTONES = {
    "A": "a-robot-perception",
    "B": "b-vehicle-perception",
    "C": "c-humanoid-vision",
}

NOTE = "<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->"


def slug(s: str) -> str:
    import unicodedata
    s = s.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s[:50].strip("-")


def block(lines, start_re, stop_re):
    """Các dòng từ dòng khớp start_re đến trước dòng khớp stop_re."""
    start = next((i for i, ln in enumerate(lines) if re.match(start_re, ln)), None)
    if start is None:
        raise SystemExit(f"CURRICULUM.md: không tìm thấy mục khớp {start_re!r}")
    end = next((i for i in range(start + 1, len(lines)) if re.match(stop_re, lines[i])), len(lines))
    out = lines[start:end]
    while out and out[-1].strip() in ("", "---"):
        out = out[:-1]
    return out


def extract(lines, start_re, stop_re):
    """Như block() nhưng bỏ dòng tiêu đề."""
    return "\n".join(block(lines, start_re, stop_re)[1:]).strip()


def bullets(text):
    return [ln[2:].strip() for ln in text.split("\n") if ln.startswith("- ")]


def parse_module(lines, num):
    body = block(lines, rf"^# MODULE {num:02d} ", r"^# ")
    title = body[0].split("–", 1)[1].strip()
    lessons = []
    for ln in body:
        m = re.match(rf"^## ({num}\.\d+)\. (.*)$", ln)
        if m:
            scope = extract(body, rf"^## {re.escape(m.group(1))}\. ", r"^(## |\*\*Thực hành)")
            lessons.append((m.group(1), m.group(2).strip(), scope))
    labs = bullets(extract(body, r"^\*\*Thực hành bắt buộc\*\*", r"^\*\*Deliverable"))
    done = extract(body, r"^\*\*Exit criteria\*\*", r"^\*\*Tài liệu tham khảo")
    refs = extract(body, r"^\*\*Tài liệu tham khảo\*\*", r"^---")
    if not (lessons and labs and done and refs):
        raise SystemExit(f"CURRICULUM.md: M{num:02d} thiếu bài học, lab, exit criteria hoặc tài liệu")
    return title, body, lessons, labs, done, refs


def lesson_skeleton(mid, num, title, scope):
    return f"""# Bài {num} — {title}

> **Module:** {mid} · {SKELETON} (cần viết nội dung chi tiết)
> **Tham chiếu giáo trình:** [CURRICULUM.md](../../CURRICULUM.md), mục {num}

## Phạm vi (lấy từ giáo trình)

{scope}

_Các phần còn lại viết theo [mẫu bài học](../../templates/lesson-template.md)._
"""


def lab_skeleton(mid, lab_id, desc, done):
    return f"""# {lab_id} — {desc.rstrip('.')}

> **Module:** {mid} · {SKELETON} (cần viết chi tiết)
> **Tham chiếu giáo trình:** [CURRICULUM.md](../../CURRICULUM.md), {mid}

## Đề bài (lấy từ giáo trình)

{desc}

## Exit criteria của module

{done}

_Các phần còn lại viết theo [mẫu lab](../../templates/lab-template.md)._
"""


def write(path: Path, content: str, keep_handwritten=False):
    if keep_handwritten and path.exists() and SKELETON not in path.read_text(encoding="utf-8"):
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8", newline="\n")


def handwritten(folder: Path, pattern: str):
    """Tệp đã viết tay cho một bài (giữ tên người viết đặt)."""
    for hit in sorted(folder.glob(pattern)) if folder.is_dir() else []:
        if SKELETON not in hit.read_text(encoding="utf-8"):
            return hit
    return None


def prune(folder: Path, keep: set):
    """Xóa khung không còn trong giáo trình; không bao giờ xóa tệp đã viết tay."""
    for f in folder.glob("*.md") if folder.is_dir() else []:
        if f not in keep and SKELETON in f.read_text(encoding="utf-8"):
            f.unlink()


def state(path: Path):
    return "khung" if SKELETON in path.read_text(encoding="utf-8") else "đã viết"


def build_module(root, lines, num):
    title, body, lessons, labs, done, refs = parse_module(lines, num)
    mid, mdir = f"M{num:02d}", root / MODULES[num]

    lesson_rows, keep = [], set()
    for lnum, ltitle, scope in lessons:
        path = handwritten(mdir / "lessons", f"{lnum}-*.md") or mdir / "lessons" / f"{lnum}-{slug(ltitle)}.md"
        write(path, lesson_skeleton(mid, lnum, ltitle, scope), keep_handwritten=True)
        lesson_rows.append(f"| [{lnum}](lessons/{path.name}) | {ltitle} | {state(path)} |")
        keep.add(path)

    lab_rows = []
    for i, desc in enumerate(labs, 1):
        lab_id = f"LAB-{num:02d}-{i:02d}"
        path = mdir / "labs" / f"{lab_id}.md"
        write(path, lab_skeleton(mid, lab_id, desc, done), keep_handwritten=True)
        cell = desc.replace("|", "\\|")
        lab_rows.append(f"| [{lab_id}](labs/{lab_id}.md) | {cell} | {state(path)} |")
        keep.add(path)

    prune(mdir / "lessons", keep)
    prune(mdir / "labs", keep)

    impl = mdir / "implementations" / "README.md"
    if not impl.exists():
        write(impl, f"# {mid} — Mã nguồn\n\nMỗi lab một thư mục `lab-{num:02d}-yy/` (mã nền và test); "
                    "lời giải tham khảo để trong `reference/`.")

    write(mdir / "README.md", "\n".join([
        NOTE, "", f"# {mid} — {title}", "",
        "## Bài học", "", "| Bài | Chủ đề | Trạng thái |", "|---|---|---|", *lesson_rows, "",
        "## Lab", "", "| Lab | Đề bài | Trạng thái |", "|---|---|---|", *lab_rows, "",
        "## Đề cương (trích giáo trình)", "", *body[1:],
    ]))
    return f"| {mid} | [{title}]({MODULES[num]}/README.md) |", refs, len(lessons), len(labs)


def build_docs(root: Path, lines, refs):
    write(root / "LEARNING-ROADMAP.md", "\n\n".join([
        NOTE, "# Lộ trình học",
        "## Lộ trình theo phase", extract(lines, r"^# 5\. ", r"^## 5\.1\. "),
        "## Cách học mỗi tuần", extract(lines, r"^## 5\.1\. Cách học", r"^(---|# )"),
        "## Checklist tiến độ", "Sao chép sang `reports/progress.md` rồi đánh dấu.",
        extract(lines, r"^# 12\. ", r"^(---|# )"),
    ]))
    ref_parts = [f"## M{n:02d}\n\n{text}" for n, text in refs]
    write(root / "references" / "README.md",
          "\n\n".join([NOTE, "# Tài liệu tham khảo", "Trích từ từng module; chưa kiểm tra lại link.", *ref_parts]))
    write(root / "datasets" / "README.md",
          "\n\n".join([NOTE, "# Dataset", extract(lines, r"^# 8\. ", r"^(---|# )")]))
    write(root / "env" / "hardware.md",
          "\n\n".join([NOTE, "# Phần cứng", extract(lines, r"^# 7\. ", r"^(---|# )")]))
    write(root / "templates" / "definition-of-done.md",
          "\n\n".join([NOTE, "# Definition of Done", extract(lines, r"^## 9\.1\. Definition of Done", r"^(---|# )")]))


def build(root: Path):
    lines = (root / "CURRICULUM.md").read_text(encoding="utf-8").split("\n")
    refs, n_lessons, n_labs = [], 0, 0
    for num in MODULES:
        _, ref, nl, nb = build_module(root, lines, num)
        refs.append((num, ref))
        n_lessons += nl
        n_labs += nb

    for tid, folder in TRACKS.items():
        body = block(lines, rf"^# LUỒNG {tid} ", r"^# ")
        title = body[0].split("–", 1)[1].strip()
        write(root / "tracks" / folder / "README.md",
              "\n".join([NOTE, "", f"# {tid} — {title}", *body[1:]]))

    for cid, name in CAPSTONES.items():
        body = block(lines, rf"^## CAPSTONE {cid} ", r"^(## CAPSTONE |# )")
        write(root / "capstone" / f"{name}.md", "\n".join([NOTE, "", "#" + body[0][2:], *body[1:]]))

    build_docs(root, lines, refs)
    print(f"{len(MODULES)} module, {n_lessons} bài học, {n_labs} lab, "
          f"{len(TRACKS)} luồng, {len(CAPSTONES)} capstone")


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")  # console Windows mặc định không in được tiếng Việt
    build(Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve())
