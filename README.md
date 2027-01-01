# 크래시 재현·최소화·중복 분류 실습

퍼징으로 크래시를 찾은 뒤의 후처리, 즉 재현 확인, 입력 최소화, 중복 분류를 직접 구현해 연습하는 교육용 프로젝트입니다. [fuzzing-study](https://github.com/kimmingyu6029/fuzzing-study)에서 발견한 `age=00` 크래시를 이어받아 분석합니다.

## 무엇을 구현했나

- **재현 확인(Reproduction)**: 같은 입력을 반복 실행해 매번 같은 크래시 서명(예외 종류, 발생 함수, 줄 번호)이 나오는지 확인
- **입력 최소화(Minimization)**: 문자를 하나씩 지워가며 같은 서명의 크래시가 유지되는 최소 입력을 탐색. `age=00`이 `age=0`으로 줄어듦
- **중복 분류(Deduplication)**: 크래시 서명이 같은 입력들을 한 그룹으로 묶음. `age=0`, `00`, `000`, `-0`, `+0`은 모두 같은 그룹

## 실행

```bash
python crash_reproduction_minimization.py
```

```text
=== 1. Crash Reproduction ===
[REPRODUCE] 'age=00' x 3 -> stable crash
=== 2. Crash Input Minimization ===
[MINIMIZE] 'age=00' -> 'age=0'
=== 3. Crash Deduplication ===
[GROUP 1] signature=('ZeroDivisionError', 'target', 25)
          inputs=['age=0', 'age=00', 'age=000', 'age=-0', 'age=+0']
```

실행 결과 캡처는 `crash_reproduction_result.png`에 있습니다.

## 배운 점

- 크래시 서명은 원인이 같다는 증명이 아니라, 같은 원인일 가능성이 높은 크래시를 빠르게 묶는 도구다
- 최소 재현 입력이 있어야 개발자가 원인을 빠르게 파악하고 수정할 수 있다
- 분류 기준을 어떻게 잡느냐에 따라 서로 다른 크래시가 과도하게 합쳐지거나, 같은 원인이 과도하게 나뉠 수 있다

## 한계

Python 예외 기반의 학습용 구현으로, 실제 프로세스 크래시(세그멘테이션 폴트 등) 수집이나 스택 정규화, 빌드 정보 연동은 포함하지 않습니다.
