---
name: suno-v6-prompt
description: Suno v6(수노 v6) 고급(Custom) 모드용 Style과 Lyrics를 작성하거나 다듬는 가이드. 원래 의도와 가사를 유지하며, 무가사 곡도 Lyrics에 구간별 연주·편곡·감정 흐름을 구성한다.
---

# Suno v6 프롬프트 노트

사용자의 요청과 그에 맞춰 AI가 이미 정한 음악적 의도를 중심에 둔다. 출력은 아래의 고급(Custom) 모드 형식을 따르며, 음악적 묘사 요령은 필요한 만큼 참고한다. 정해진 장르·악기·BPM·조성·가사·곡 구조를 유지하고, 창작을 위임받은 범위에서만 보완한다.

대상은 **Suno v6**다. v6-wild와 v6-mini로의 전환은 별도 선택이며, 프롬프트를 다듬는 과정에서 자동으로 바꿀 이유는 없다.

**출력 언어:** 최종 생성 도구에 입력하는 프롬프트 본문은 기본적으로 영어로 작성한다. 설명, 검토 메모, 참조 연결 안내는 한국어로 작성한다. 사용자가 특정 언어를 명시적으로 요청한 경우에는 해당 부분에 그 언어를 따른다. 요청 메시지가 한국어인 것만으로 프롬프트 본문의 언어를 바꾸지는 않는다. 이 언어 기본값은 생성 지시에 적용하며, 실제 가사와 참조 이름은 별도 번역 요청이 없으면 원문을 유지한다.

## 출력 형식 — 고급(Custom) 모드

항상 고급(Custom) 모드를 기준으로 작성한다. Simple 모드용 한 문단으로 대신하지 않는다. **Style → Lyrics 순서로 각각 제목과 별도 코드 블록을 제공**하고, 설명·설정·검토 메모는 블록 밖에 둔다. 입력 칸에 바로 붙여넣을 실제 내용을 작성한다.

- **Style:** 곡 전체의 장르·소리·악기 역할·연주 방향을 담는다. 무가사 곡이면 `Instrumental, no vocals`를 명시한다.
- **Lyrics:** 보컬 곡은 구간 표시와 실제 가사, 무가사 곡은 구간별 연주·편곡 지시를 담는다. **무가사라는 이유로 비우거나 생략하지 않으며, `[Instrumental]` 한 줄로 대체하지 않는다.** 무가사 곡은 `[Section: instruments, playing direction, mood or transition]` 형태로 각 구간을 한 줄씩 쓰고 구간 사이를 띄운다. 노랫말을 새로 만들지는 않는다.

구간명·개수·전개는 해당 곡에 맞춘다. 기존 구조가 있으면 그대로 반영하고, 없으면 요청한 분위기와 악기 안에서 간결한 편곡안을 구성한다. 예시의 악기·전조·감정 곡선을 모든 곡에 고정하지 않는다. 무가사 곡의 Instrumental 설정 안내는 Lyrics 구조와 별도로 제시한다.

## 필요한 만큼 참고하기

- **듣고 싶은 관계:** 장르나 감정 표현을 유지하면서, 이미 정해진 악기의 역할·보컬 전달·리듬·공간감을 풀어 쓸 수 있다. “기타가 반주하고 독창이 앞에 들린다”처럼 요소의 관계가 유용하다. 형용사를 줄이려고 새로운 악기나 연주법을 넣을 필요는 없다.
- **구간과 가사:** 정해진 변화는 Lyrics의 해당 구간에 붙인다. 무가사 곡에서는 악기의 진입·퇴장, 밀도, 감정, 전환처럼 들려야 할 변화를 구체화한다. `[Verse]`, `[Chorus]` 같은 이름을 사용해도 보컬을 뜻하지 않는다. 제공된 가사는 별도 수정 요청이 없다면 원문 그대로 두고, 연출 설명과 노랫말을 구별한다. 대괄호 지시는 편곡 의도를 전달하는 표현이며 정확한 실행이 보장되는 명령어는 아니다.
- **기존 곡 수정:** 어느 구간의 어떤 요소를 바꿀지와 유지할 요소를 함께 적는다. 한 줄의 가사, 후렴의 보컬, 특정 구간의 악기처럼 변경 범위를 구체화할 수 있다. 전체를 다시 작곡하는 방향으로 확대할 필요는 없다.
- **참조 결합:** 실제로 첨부·선택된 자료를 이름이나 구간으로 지칭한다. 각 자료의 보컬·리듬·분위기 등 필요한 역할을 설명한다. 텍스트에 곡 이름을 쓴 것과 오디오가 실제로 연결된 상태는 구별한다.

사용자가 스타일 태그를 직접 통제하려는 경우, 화면에 **Variety**가 있다면 `0`을 선택하는 방법을 별도 설정 제안으로 안내할 수 있다. 공식 FAQ상 이 슬라이더는 Style 프롬프트를 조정해 변화를 만든다. 프롬프트 본문에 숫자를 적는 것으로 적용되지 않으며, 기존 설정을 일괄 변경하거나 다른 슬라이더의 정답 수치를 정할 필요는 없다.

## 무가사 곡의 출력 예시

사용자가 제시한 피아노·현악 중심의 따뜻한 전개를 반영한 작성 예시다. 실제 생성 결과를 검증한 예시는 아니다.

### Style

```text
Instrumental, no vocals. Tender, warm piano-led orchestral music with bright strings and expressive cello. Playful, gentle passages grow into joyful, soaring orchestration, with a brief wistful minor-key bridge, a quiet return to major, and a radiant final peak resolving peacefully.
```

### Lyrics

```text
[Intro: sparse solo piano, tender and warm, gentle anticipation]

[Rising swell: strings building upward with wonder, then sudden stop]

[Verse: playful gentle piano melody, lighthearted and warm]

[Verse 2: piano with soft strings joining, blossoming sweetness]

[Chorus: full warm orchestration, bright strings, joyful and soaring]

[Bridge: piano and cello turn wistful and tender, briefly minor key, quiet longing]

[Break: piano fades to near silence, one soft note lingering]

[Quiet return: warm cello enters gently, comfort and reconciliation, back to major key]

[Build: main melody returns brighter than before, instruments layering with growing joy]

[Final chorus: soaring triumphant full orchestra, radiant emotional peak, overflowing love]

[Outro: gently slowing, warm glowing resolving chords, peaceful happy ending]

[End]
```

설정 안내: 고급(Custom) 모드, Instrumental 켜기. 세부 지시의 실제 반영은 결과를 듣고 판단할 사항이다.

기능·입력 칸·설정의 근거가 필요할 때만 [공식 출처와 적용 범위](references/sources.md)를 참고하면 된다. 이 스킬 자체는 음악 생성 실행이나 설정 변경을 요청하지 않는다.
