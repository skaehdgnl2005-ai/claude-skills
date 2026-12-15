# 조사 근거

v6 자료 확인일: 2026-09-17. Custom 모드 안내 재확인 및 사용자 형식 반영일: 2026-09-19. **Suno v6는 2026-09-09 공식 출시**됐으며, 아래에서는 v6 자료와 기존 일반 사용법, 사용자 지정 출력 방식을 구분했다.

## v6 공식 자료

- [Introducing v6 — Release notes](https://suno.com/release-notes/introducing-v6) — 2026-09-09. 자연어 부분 편집, 여러 자료의 조합, 특정 가사 수정, 텍스트·오디오·이미지·영상 입력을 확인했다. 본문의 기존 곡 수정 요령의 근거다.
- [v6 FAQ](https://help.suno.com/en/articles/13924481) — 2026-09-09 수정. Simple 모드의 복합 지시, 참조 역할 설명, 음악적 구성 요소를 자연어로 전달하는 방식을 확인했다. Variety는 Style 프롬프트를 바꿔 변화를 주며, 태그 통제를 원하면 0으로 낮추라고 안내한다. 해당 조언은 목적이 맞을 때 선택하는 설정이며 보편적인 최적값으로 쓰지 않는다.
- [Current Models: v6](https://help.suno.com/en/articles/13924737) — v6, v6-wild, v6-mini의 구별을 확인했다. 사용자가 고른 모델을 프롬프트 가이드가 대신 변경하지 않는다.
- [Introducing v6 — Blog](https://suno.com/blog/introducing-v6) — 보컬·악기·구조뿐 아니라 분위기와 전체 느낌도 이해 대상으로 설명한다. “v6에서는 감정·장르 단어가 더 이상 작동하지 않는다”는 규칙의 근거는 없다.

## 일반 사용법과 작성상 제안

- [Custom Mode](https://help.suno.com/en/articles/3726721) — 2025-12-19. Styles, 직접 입력하는 가사, Instrumental 선택을 설명한다. v6 전용 구문 명세가 아닌 기존 UI 안내이므로 현재 화면에 해당 입력 칸이 있을 때 적용한다.
- [Better Prompts in Lyrics — v4.5](https://help.suno.com/en/articles/5782977) — 2025-05-02. 2026-09-17 조사에서 확인한 Lyrics 맥락 입력의 선행 예시이며, 2026-09-19 재조회에서는 본문을 가져오지 못했다. 이 문서로 v6의 태그 인식률이나 필수 문법을 주장하지 않는다.

항상 고급(Custom) 모드를 사용하고 Style과 Lyrics를 별도 블록으로 출력하며, 무가사 곡에도 Lyrics 편곡 구조를 작성하는 것은 **사용자가 지정한 작업 방식**이다. Suno가 모든 무가사 생성에 요구하는 필수 조건이라는 뜻은 아니다. 공식 Custom 안내는 Style·가사 입력과 Instrumental 선택을 설명하지만, 모든 구간 태그의 인식이나 Instrumental 선택 시 모든 UI에서 Lyrics 입력이 유지됨을 보장하지는 않는다.

본문의 `[Section: instruments, playing direction, mood or transition]` 형식과 무가사 Lyrics 예시는 사용자가 제공한 구성 방식을 반영했다. Style은 그 예시에 맞춰 작성했다. 공식 v6 자료에서 대괄호 태그의 완전한 명령어 목록이나 실행 보장은 확인하지 못했으며, 이 예시도 실제 생성으로 검증하지 않았다.

“반드시 긴 프로듀서 브리프”, “정해진 7단 구성”, 특정 Weirdness·Style Influence 수치, 숨겨진 엔진 규칙은 이 스킬에 채택하지 않았다. 예시의 구간 수·악기·감정 곡선도 보편 규칙이 아니다. 본문은 공식 기능과 사용자 지정 출력 형식을 정리한 것이며, 실제 음악을 생성해 우월한 프롬프트를 검증한 성능 실험은 아니다.
