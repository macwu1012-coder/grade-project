"""班級成績計算器"""

def final_score(daily, midterm, final):
    """平時 30%、期中 30%、期末 40%"""
    return daily * 0.3 + midterm * 0.3 + final * 0.4


def ask_score(label):
    return float(input(f"{label}成績："))


def read_student():
    daily = ask_score("平時")
    midterm = ask_score("期中")
    final = ask_score("期末")
    return final_score(daily, midterm, final)


def main():
    total = read_student()
    print(f"總成績：{total:.1f}")


if __name__ == "__main__":
    main()
