"""Crash 재현, 입력 최소화, 중복 분류를 연습하는 교육용 코드."""

import traceback


def target(data: str) -> str:
    """age=<정수>를 처리한다. 0 입력의 결함은 실습을 위해 남겨둔다."""
    if not data.startswith("age="):
        return "형식 오류"

    value = data[4:]
    if len(value) > 12:
        return "너무 긴 입력"

    try:
        age = int(value)
    except ValueError:
        return "숫자가 아님"

    if age < 0:
        return "음수"
    if age > 120:
        return "범위 초과"

    score = 100 / age  # age가 0이면 ZeroDivisionError
    return f"정상: {score:.1f}"


def crash_signature(test_input: str):
    """예외 종류와 마지막 발생 함수/줄을 Crash 서명으로 만든다."""
    try:
        target(test_input)
        return None
    except Exception as error:
        last_frame = traceback.extract_tb(error.__traceback__)[-1]
        return (
            type(error).__name__,
            last_frame.name,
            last_frame.lineno,
        )


def reproduce(test_input: str, attempts: int = 3) -> bool:
    """같은 입력이 모든 시도에서 같은 Crash를 만드는지 확인한다."""
    signatures = [crash_signature(test_input) for _ in range(attempts)]
    stable = signatures[0] is not None and len(set(signatures)) == 1
    status = "stable crash" if stable else "not reproducible"
    print(f"[REPRODUCE] {test_input!r} x {attempts} -> {status}")
    print(f"            signature={signatures[0]}")
    return stable


def minimize(test_input: str) -> str:
    """문자를 하나씩 지우면서 동일 Crash가 유지되는 최소 입력을 찾는다."""
    original_signature = crash_signature(test_input)
    if original_signature is None:
        raise ValueError("Crash가 발생하는 입력이 아닙니다.")

    current = test_input
    changed = True
    while changed:
        changed = False
        for index in range(len(current)):
            candidate = current[:index] + current[index + 1 :]
            if crash_signature(candidate) == original_signature:
                print(f"[MINIMIZE] {current!r} -> {candidate!r}")
                current = candidate
                changed = True
                break
    return current


def group_crashes(test_cases: list[str]):
    """같은 Crash 서명을 가진 입력을 한 그룹으로 묶는다."""
    groups = {}
    for test_input in test_cases:
        signature = crash_signature(test_input)
        if signature is not None:
            groups.setdefault(signature, []).append(test_input)
    return groups


def main():
    crash_input = "age=00"

    print("=== 1. Crash Reproduction ===")
    reproduce(crash_input)

    print("\n=== 2. Crash Input Minimization ===")
    minimized = minimize(crash_input)
    print(f"[RESULT] minimal input: {minimized!r}")

    print("\n=== 3. Crash Deduplication ===")
    test_cases = ["age=0", "age=00", "age=000", "age=-0", "age=+0", "age=abc"]
    groups = group_crashes(test_cases)
    for number, (signature, inputs) in enumerate(groups.items(), start=1):
        print(f"[GROUP {number}] signature={signature}")
        print(f"          inputs={inputs}")

    print("\n[CONCLUSION]")
    print("'age=00' is reproducible; the minimized crashing input is 'age=0'.")
    print("Different zero strings share one signature and therefore one root cause.")


if __name__ == "__main__":
    main()
