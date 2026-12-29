"""班級成績計算器"""

def final_score(daily, midterm, final):
    """平時 30%、期中 30%、期末 40%"""
    return daily * 0.3 + midterm * 0.3 + final * 0.4


def grade_level(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def ask_score(label):
    """重複詢問，直到輸入 0 到 100 的數字"""
    while True:
        text = input(f"{label}成績：")
        try:
            score = float(text)
        except ValueError:
            print("請輸入數字。")
            continue
        if 0 <= score <= 100:
            return score
        print("成績必須在 0 到 100 之間。")


def read_student():
    daily = ask_score("平時")
    midterm = ask_score("期中")
    final = ask_score("期末")
    return final_score(daily, midterm, final)


def class_summary(results):
    """results 是 {姓名: 總成績}"""
    scores = list(results.values())
    return {
        "average": sum(scores) / len(scores),
        "highest": max(scores),
        "lowest": min(scores),
    }


def failed_students(results):
    return [name for name, score in results.items() if score < 60]


def pass_rate(results):
    passed = len(results) - len(failed_students(results))
    return passed / len(results) * 100


def main():
    results = {}
    while True:
        name = input("學生姓名（直接按 Enter 結束）：").strip()
        if not name:
            break
        if name in results:
            print("這位學生已經輸入過了。")
            continue
        total = read_student()
        results[name] = total
        print(f"{name} 總成績：{total:.1f}，等第：{grade_level(total)}")

    if not results:
        print("沒有輸入任何學生。")
        return

    summary = class_summary(results)
    print(f"全班平均：{summary['average']:.1f}")
    print(f"最高分：{summary['highest']:.1f}")
    print(f"最低分：{summary['lowest']:.1f}")
    print(f"及格率：{pass_rate(results):.1f}%")
    failed = failed_students(results)
    print("不及格名單：" + ("、".join(failed) if failed else "無"))


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n已中止輸入。")
