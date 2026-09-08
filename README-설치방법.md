# korean-cpa-advisor 스킬 설치 방법

한국 공인회계사 실무용 Claude 스킬입니다. 회계·세무·감사 질문에 대해 근거 조문 인용, 최신 개정사항 반영, 수치 웹 검증을 강제하는 답변 프로토콜을 적용합니다.

## 1. claude.ai 웹/앱에서 사용 (권장)

1. **사전 준비**: claude.ai → 프로필 아이콘 → **Settings** → **Capabilities** 에서
   **"Code execution and file creation"** 을 켭니다 (스킬 사용의 필수 전제조건).
2. Settings → **Capabilities** → **Skills** 섹션 → **Upload skill** 클릭.
3. `korean-cpa-advisor.zip` 파일을 업로드합니다.
4. 업로드 후 스킬 목록에 `korean-cpa-advisor`가 보이면 완료. 새 대화부터 적용됩니다.

### 사용 방법
- 회계·세무·감사 질문을 하면 자동으로 발동됩니다 (질문에 회계 키워드가 있으면 Claude가 스스로 스킬을 로드).
- **자동 발동이 안 될 때**: 질문 앞에 "korean-cpa-advisor 스킬을 사용해서 답해줘" 라고 명시하면 됩니다.
- 웹 검색이 켜져 있어야 수치 검증 기능이 제대로 작동합니다 (Settings → Search 확인).

### 참고
- claude.ai에 업로드한 스킬은 **본인 계정 전용**입니다 (조직 공유 불가).
- 플랜: Pro / Max / Team / Enterprise에서 지원됩니다.

## 2. Claude Code에서 사용 (선택)

`korean-cpa-advisor` 폴더를 통째로 `C:\Users\skaeh\.claude\skills\` 아래에 복사하면
Claude Code에서도 자동 발동 + `/korean-cpa-advisor`로 직접 호출할 수 있습니다.

```powershell
Copy-Item -Recurse "c:\dev\회계사 일\claude가 사용할 회계사 스킬 만들\korean-cpa-advisor" "$env:USERPROFILE\.claude\skills\"
```

## 3. 유지보수 (중요)

이 스킬의 정확성은 `references/recent-changes.md` (최신 변경 화이트리스트, 기준일 2026-08)에 크게 의존합니다.

- **갱신 주기**: 매년 12월 세법 개정안 국회 통과 후 + 큰 제도 변경 시.
- **갱신 방법**: Claude Code에서 "korean-cpa-advisor 스킬의 recent-changes.md를 최신 세법 개정사항으로 업데이트해줘. 웹 리서치해서." 라고 요청 → 갱신된 폴더를 다시 zip → claude.ai에서 기존 스킬 삭제 후 재업로드.
- 나머지 파일(체계·프로토콜)은 제도 대변경이 없는 한 그대로 사용 가능합니다.

## 4. 파일 구성

```
korean-cpa-advisor/
├── SKILL.md                      # 답변 프로토콜 (분기→인용→검증→라벨→형식)
└── references/
    ├── recent-changes.md         # ★최신 변경 화이트리스트 (정기 갱신 대상)
    ├── accounting-standards.md   # 회계기준 3층 체계, K-IFRS 번호, 빈출 이슈
    ├── tax.md                    # 세법 체계, 세율·기한, 세무조정, 유권해석 위계
    ├── audit.md                  # 외감법, 감사기준, KAM, K-SOX, 감리
    ├── sources.md                # 공식 소스 URL 지도, 수치 검증 9단계
    ├── pitfalls.md               # LLM 오류 패턴, 용어 매핑표
    └── templates.md              # 검토메모·의견서·질의서 템플릿
```
