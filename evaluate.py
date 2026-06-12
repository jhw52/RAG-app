import argparse
import re
import time

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
import pandas as pd

from config import EVAL_ANSWERS_FILE, EVAL_FILE, EVAL_SCORES_FILE, GENERATION_MODEL, REPORTS_DIR
from rag_chain import ask_question, ask_question_optimized, generate_with_ollama


NO_RAG_PROMPT_TEMPLATE = """你是一个中文问答助手。
请不使用外部知识库，直接根据你已有的知识回答问题。
如果不确定，请说明不确定，不要编造。

问题：
{question}
"""

TOKEN_PATTERN = re.compile(r"[\u4e00-\u9fff]|[a-zA-Z0-9]+")
SCORING_METHOD = "自动评分：基于参考答案与回答的二元词/字重合度；综合分=准确性45%+覆盖率25%+一致性20%+清晰度10%。"


def generate_no_rag_answer(question: str) -> str:
    prompt = NO_RAG_PROMPT_TEMPLATE.format(question=question)
    return generate_with_ollama(prompt)


def text_units(text: str) -> list[str]:
    return TOKEN_PATTERN.findall(text.lower())


def ngrams(units: list[str], size: int = 2) -> set[tuple[str, ...]]:
    if not units:
        return set()
    if len(units) < size:
        return {(unit,) for unit in units}
    return {tuple(units[index : index + size]) for index in range(len(units) - size + 1)}


def overlap_metrics(answer: str, reference_answer: str) -> dict[str, float]:
    answer_ngrams = ngrams(text_units(answer))
    reference_ngrams = ngrams(text_units(reference_answer))
    if not answer_ngrams or not reference_ngrams:
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0}

    overlap_count = len(answer_ngrams & reference_ngrams)
    precision = overlap_count / len(answer_ngrams)
    recall = overlap_count / len(reference_ngrams)
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
    }


def clarity_score(answer: str, error: str) -> float:
    if error or not answer.strip():
        return 0.0

    length = len(text_units(answer))
    if length < 10:
        return 30.0
    if length < 30:
        return 65.0
    if length <= 500:
        return 100.0
    if length <= 800:
        return 85.0
    return 70.0


def score_answer(answer: str, reference_answer: str, error: str) -> dict[str, float]:
    metrics = overlap_metrics(answer, reference_answer)
    clarity = clarity_score(answer, error)
    accuracy = round(metrics["f1"] * 100, 2)
    coverage = round(metrics["recall"] * 100, 2)
    consistency = round(metrics["precision"] * 100, 2)
    total = round(accuracy * 0.45 + coverage * 0.25 + consistency * 0.20 + clarity * 0.10, 2)
    return {
        "precision": metrics["precision"],
        "recall": metrics["recall"],
        "f1": metrics["f1"],
        "accuracy_score": accuracy,
        "coverage_score": coverage,
        "consistency_score": consistency,
        "clarity_score": clarity,
        "total_score": total,
    }


def compare_winner(no_rag_total: float, rag_total: float, optimized_rag_total: float | None = None) -> str:
    if optimized_rag_total is not None:
        scores = {
            "非RAG": no_rag_total,
            "基础RAG": rag_total,
            "优化RAG": optimized_rag_total,
        }
        best_name = max(scores, key=scores.get)
        best_score = scores[best_name]
        if sum(1 for score in scores.values() if abs(score - best_score) <= 1) >= 2:
            return "持平"
        return best_name

    if rag_total - no_rag_total > 1:
        return "基础RAG"
    if no_rag_total - rag_total > 1:
        return "非RAG"
    return "持平"


def build_answer_row(
    question_id: int,
    question: str,
    reference_answer: str,
    no_rag_answer: str,
    rag_answer: str,
    optimized_rag_answer: str,
) -> dict[str, object]:
    return {
        "question_id": question_id,
        "question": question,
        "reference_answer": reference_answer,
        "no_rag_answer": no_rag_answer,
        "rag_answer": rag_answer,
        "optimized_rag_answer": optimized_rag_answer,
    }


def build_score_row(
    question_id: int,
    reference_answer: str,
    no_rag_answer: str,
    rag_answer: str,
    optimized_rag_answer: str,
    no_rag_elapsed: float,
    rag_elapsed: float,
    optimized_rag_elapsed: float,
    no_rag_error: str,
    rag_error: str,
    optimized_rag_error: str,
) -> dict[str, object]:
    no_rag_score = score_answer(no_rag_answer, reference_answer, no_rag_error)
    rag_score = score_answer(rag_answer, reference_answer, rag_error)
    optimized_rag_score = score_answer(optimized_rag_answer, reference_answer, optimized_rag_error)
    score_diff = round(rag_score["total_score"] - no_rag_score["total_score"], 2)
    optimized_score_diff = round(
        optimized_rag_score["total_score"] - rag_score["total_score"],
        2,
    )

    return {
        "question_id": question_id,
        "generation_model": GENERATION_MODEL,
        "reference_answer_length": len(text_units(reference_answer)),
        "no_rag_answer_length": len(text_units(no_rag_answer)),
        "rag_answer_length": len(text_units(rag_answer)),
        "optimized_rag_answer_length": len(text_units(optimized_rag_answer)),
        "no_rag_elapsed_seconds": no_rag_elapsed,
        "rag_elapsed_seconds": rag_elapsed,
        "optimized_rag_elapsed_seconds": optimized_rag_elapsed,
        "no_rag_precision": no_rag_score["precision"],
        "rag_precision": rag_score["precision"],
        "optimized_rag_precision": optimized_rag_score["precision"],
        "no_rag_reference_recall": no_rag_score["recall"],
        "rag_reference_recall": rag_score["recall"],
        "optimized_rag_reference_recall": optimized_rag_score["recall"],
        "no_rag_overlap_f1": no_rag_score["f1"],
        "rag_overlap_f1": rag_score["f1"],
        "optimized_rag_overlap_f1": optimized_rag_score["f1"],
        "no_rag_accuracy_score": no_rag_score["accuracy_score"],
        "rag_accuracy_score": rag_score["accuracy_score"],
        "optimized_rag_accuracy_score": optimized_rag_score["accuracy_score"],
        "no_rag_coverage_score": no_rag_score["coverage_score"],
        "rag_coverage_score": rag_score["coverage_score"],
        "optimized_rag_coverage_score": optimized_rag_score["coverage_score"],
        "no_rag_consistency_score": no_rag_score["consistency_score"],
        "rag_consistency_score": rag_score["consistency_score"],
        "optimized_rag_consistency_score": optimized_rag_score["consistency_score"],
        "no_rag_clarity_score": no_rag_score["clarity_score"],
        "rag_clarity_score": rag_score["clarity_score"],
        "optimized_rag_clarity_score": optimized_rag_score["clarity_score"],
        "no_rag_total_score": no_rag_score["total_score"],
        "rag_total_score": rag_score["total_score"],
        "optimized_rag_total_score": optimized_rag_score["total_score"],
        "score_diff": score_diff,
        "optimized_score_diff": optimized_score_diff,
        "winner": compare_winner(
            no_rag_score["total_score"],
            rag_score["total_score"],
            optimized_rag_score["total_score"],
        ),
        "no_rag_error": no_rag_error,
        "rag_error": rag_error,
        "optimized_rag_error": optimized_rag_error,
        "scoring_method": SCORING_METHOD,
    }


def humanize_column(column: str) -> str:
    names = {
        "question_id": "编号",
        "question": "问题",
        "reference_answer": "示例回答",
        "no_rag_answer": "未经过 RAG 的回答",
        "rag_answer": "基础 RAG 回答",
        "optimized_rag_answer": "优化 Prompt RAG 回答",
        "generation_model": "生成模型",
        "reference_answer_length": "示例回答长度",
        "no_rag_answer_length": "非 RAG 回答长度",
        "rag_answer_length": "基础 RAG 回答长度",
        "optimized_rag_answer_length": "优化 RAG 回答长度",
        "no_rag_elapsed_seconds": "非 RAG 耗时(秒)",
        "rag_elapsed_seconds": "基础 RAG 耗时(秒)",
        "optimized_rag_elapsed_seconds": "优化 RAG 耗时(秒)",
        "no_rag_precision": "非 RAG 精确率",
        "rag_precision": "基础 RAG 精确率",
        "optimized_rag_precision": "优化 RAG 精确率",
        "no_rag_reference_recall": "非 RAG 参考召回率",
        "rag_reference_recall": "基础 RAG 参考召回率",
        "optimized_rag_reference_recall": "优化 RAG 参考召回率",
        "no_rag_overlap_f1": "非 RAG 重合 F1",
        "rag_overlap_f1": "基础 RAG 重合 F1",
        "optimized_rag_overlap_f1": "优化 RAG 重合 F1",
        "no_rag_accuracy_score": "非 RAG 准确性分",
        "rag_accuracy_score": "基础 RAG 准确性分",
        "optimized_rag_accuracy_score": "优化 RAG 准确性分",
        "no_rag_coverage_score": "非 RAG 覆盖率分",
        "rag_coverage_score": "基础 RAG 覆盖率分",
        "optimized_rag_coverage_score": "优化 RAG 覆盖率分",
        "no_rag_consistency_score": "非 RAG 一致性分",
        "rag_consistency_score": "基础 RAG 一致性分",
        "optimized_rag_consistency_score": "优化 RAG 一致性分",
        "no_rag_clarity_score": "非 RAG 清晰度分",
        "rag_clarity_score": "基础 RAG 清晰度分",
        "optimized_rag_clarity_score": "优化 RAG 清晰度分",
        "no_rag_total_score": "非 RAG 综合分",
        "rag_total_score": "基础 RAG 综合分",
        "optimized_rag_total_score": "优化 RAG 综合分",
        "score_diff": "基础 RAG 领先非 RAG",
        "optimized_score_diff": "优化 RAG 领先基础 RAG",
        "winner": "胜出",
        "no_rag_error": "非 RAG 错误",
        "rag_error": "基础 RAG 错误",
        "optimized_rag_error": "优化 RAG 错误",
        "scoring_method": "评分方法",
    }
    return names.get(column, column)


def estimate_row_height(values: list[object], column_widths: dict[str, int], fieldnames: list[str]) -> float:
    max_lines = 1
    for column, value in zip(fieldnames, values):
        text = "" if value is None else str(value)
        width = max(column_widths.get(column, 14), 8)
        line_count = 0
        for segment in text.splitlines() or [""]:
            visual_length = sum(2 if "\u4e00" <= char <= "\u9fff" else 1 for char in segment)
            line_count += max(1, visual_length // max(width - 2, 8) + 1)
        max_lines = max(max_lines, line_count)
    return min(260, max(24, max_lines * 18))


def workbook_column_widths(fieldnames: list[str], rows: list[dict[str, object]], long_text_columns: set[str]) -> dict[str, int]:
    fixed_widths = {
        "question_id": 8,
        "question": 34,
        "reference_answer": 44,
        "no_rag_answer": 54,
        "rag_answer": 54,
        "optimized_rag_answer": 54,
        "scoring_method": 42,
    }
    widths = {}
    for column in fieldnames:
        if column in fixed_widths:
            widths[column] = fixed_widths[column]
            continue
        max_length = len(humanize_column(column))
        for row in rows:
            value = "" if row.get(column) is None else str(row.get(column))
            max_length = max(max_length, min(len(value), 24))
        widths[column] = min(24, max(12, max_length + 2))
    for column in long_text_columns:
        if column in fieldnames:
            widths[column] = fixed_widths.get(column, 42)
    return widths


def write_excel(
    path,
    sheet_title: str,
    fieldnames: list[str],
    rows: list[dict[str, object]],
    long_text_columns: set[str],
) -> None:
    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = sheet_title[:31]

    headers = [humanize_column(column) for column in fieldnames]
    worksheet.append(headers)
    for row in rows:
        worksheet.append([row.get(column, "") for column in fieldnames])

    header_fill = PatternFill(fill_type="solid", fgColor="D9EAF7")
    even_fill = PatternFill(fill_type="solid", fgColor="F8FAFC")
    thin_border = Border(
        left=Side(style="thin", color="D1D5DB"),
        right=Side(style="thin", color="D1D5DB"),
        top=Side(style="thin", color="D1D5DB"),
        bottom=Side(style="thin", color="D1D5DB"),
    )

    column_widths = workbook_column_widths(fieldnames, rows, long_text_columns)
    for column_index, column in enumerate(fieldnames, start=1):
        worksheet.column_dimensions[get_column_letter(column_index)].width = column_widths[column]

    for cell in worksheet[1]:
        cell.font = Font(name="Microsoft YaHei", bold=True, color="111827")
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border
    worksheet.row_dimensions[1].height = 28

    for row_index, row in enumerate(worksheet.iter_rows(min_row=2), start=2):
        values = [cell.value for cell in row]
        worksheet.row_dimensions[row_index].height = estimate_row_height(values, column_widths, fieldnames)
        for cell in row:
            cell.font = Font(name="Microsoft YaHei", size=10)
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = thin_border
            if row_index % 2 == 0:
                cell.fill = even_fill

    worksheet.freeze_panes = "A2"
    worksheet.auto_filter.ref = worksheet.dimensions
    workbook.save(path)


def run_evaluation(limit: int | None = None) -> None:
    if not EVAL_FILE.exists():
        raise FileNotFoundError(f"未找到评测文件：{EVAL_FILE}")

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    rows = pd.read_csv(EVAL_FILE).fillna("")
    if limit is not None:
        rows = rows.head(limit)

    answer_rows = []
    score_rows = []
    for question_id, (_, row) in enumerate(rows.iterrows(), start=1):
        question = str(row["question"]).strip()
        reference_answer = str(row.get("reference_answer", "")).strip()
        if not question:
            continue

        no_rag_start = time.perf_counter()
        try:
            no_rag_answer = generate_no_rag_answer(question)
            no_rag_error = ""
        except Exception as exc:
            no_rag_answer = ""
            no_rag_error = str(exc)
        no_rag_elapsed = round(time.perf_counter() - no_rag_start, 2)

        rag_start = time.perf_counter()
        try:
            rag_result = ask_question(question)
            rag_answer = rag_result["answer"]
            rag_error = ""
        except Exception as exc:
            rag_answer = ""
            rag_error = str(exc)
        rag_elapsed = round(time.perf_counter() - rag_start, 2)

        optimized_rag_start = time.perf_counter()
        try:
            optimized_rag_result = ask_question_optimized(question)
            optimized_rag_answer = optimized_rag_result["answer"]
            optimized_rag_error = ""
        except Exception as exc:
            optimized_rag_answer = ""
            optimized_rag_error = str(exc)
        optimized_rag_elapsed = round(time.perf_counter() - optimized_rag_start, 2)

        answer_rows.append(
            build_answer_row(
                question_id,
                question,
                reference_answer,
                no_rag_answer,
                rag_answer,
                optimized_rag_answer,
            )
        )
        score_rows.append(
            build_score_row(
                question_id,
                reference_answer,
                no_rag_answer,
                rag_answer,
                optimized_rag_answer,
                no_rag_elapsed,
                rag_elapsed,
                optimized_rag_elapsed,
                no_rag_error,
                rag_error,
                optimized_rag_error,
            )
        )

    write_excel(
        EVAL_ANSWERS_FILE,
        "问答结果",
        [
            "question_id",
            "question",
            "reference_answer",
            "no_rag_answer",
            "rag_answer",
            "optimized_rag_answer",
        ],
        answer_rows,
        {"question", "reference_answer", "no_rag_answer", "rag_answer", "optimized_rag_answer"},
    )
    write_excel(
        EVAL_SCORES_FILE,
        "实验数据",
        [
            "question_id",
            "generation_model",
            "reference_answer_length",
            "no_rag_answer_length",
            "rag_answer_length",
            "optimized_rag_answer_length",
            "no_rag_elapsed_seconds",
            "rag_elapsed_seconds",
            "optimized_rag_elapsed_seconds",
            "no_rag_precision",
            "rag_precision",
            "optimized_rag_precision",
            "no_rag_reference_recall",
            "rag_reference_recall",
            "optimized_rag_reference_recall",
            "no_rag_overlap_f1",
            "rag_overlap_f1",
            "optimized_rag_overlap_f1",
            "no_rag_accuracy_score",
            "rag_accuracy_score",
            "optimized_rag_accuracy_score",
            "no_rag_coverage_score",
            "rag_coverage_score",
            "optimized_rag_coverage_score",
            "no_rag_consistency_score",
            "rag_consistency_score",
            "optimized_rag_consistency_score",
            "no_rag_clarity_score",
            "rag_clarity_score",
            "optimized_rag_clarity_score",
            "no_rag_total_score",
            "rag_total_score",
            "optimized_rag_total_score",
            "score_diff",
            "optimized_score_diff",
            "winner",
            "no_rag_error",
            "rag_error",
            "optimized_rag_error",
            "scoring_method",
        ],
        score_rows,
        {"scoring_method", "no_rag_error", "rag_error", "optimized_rag_error"},
    )

    print(f"评测完成：{len(answer_rows)} 条记录")
    print(f"问答结果已保存到 {EVAL_ANSWERS_FILE}")
    print(f"实验数据与评分已保存到 {EVAL_SCORES_FILE}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="对比非 RAG 回答和 RAG 回答，输出问答表和自动评分表。")
    parser.add_argument("--limit", type=int, default=None, help="只评测前 N 条问题，便于快速自测。")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    run_evaluation(limit=args.limit)
