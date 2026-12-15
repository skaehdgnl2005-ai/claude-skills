# 조사 근거

확인일: 2026-09-17. 대상은 **Nano Banana 2 / Gemini 3.1 Flash Image**.

## 공식 자료

- [Google DeepMind — Nano Banana 2](https://deepmind.google/models/gemini-image/flash/) — 제품명과 모델의 대응, 이미지 생성·편집, 텍스트 현지화, 참조 일관성 기능을 확인했다. Nano Banana Pro와 구별하는 근거다.
- [Google DeepMind — Image prompt guide](https://deepmind.google/models/gemini-image/prompt-guide/) — 주체·배경·행동·스타일·구도, 정확한 문구의 따옴표 표기, 글꼴 설명, 참조 대상의 이름 부여, 후속 편집을 제안한다. 본문의 이미지·문구·참조 표현 요령에 사용했다. 짧은 프롬프트도 가능하다고 안내하므로 모든 세부 항목을 필수화하지 않았다.
- [Gemini API — Image generation](https://ai.google.dev/gemini-api/docs/image-generation) — 부분 편집에서 변경 요소와 유지 요소를 함께 지정하는 예시, 대화형 수정, 의미를 풀어 쓴 제외 조건, 화면비·출력 크기의 별도 설정을 확인했다. 한국어도 안내된 언어에 포함된다. API 예시를 일반 채팅용 필수 문법으로 옮기지 않았다.
- [Google — Introducing Nano Banana 2](https://blog.google/innovation-and-ai/technology/ai/nano-banana-2/) — 2026-02-26. 텍스트 렌더링·다중 참조·연속 장면 예시가 있는 출시 자료. 새로운 스타일을 자동으로 추가해야 한다는 근거로 사용하지 않는다.

## 적용 판단

위치·수량·참조 역할을 명료하게 쓰는 것은 공식 예시를 바탕으로 정리한 작성 요령이다. 프롬프트의 길이, 특정 어순 또는 영어 사용이 언제나 더 우수하다는 주장은 포함하지 않았다. 예시는 직접 작성했으며 실제 생성 성능 실험을 한 것은 아니다.

공식 제품 페이지와 API 문서에는 참조 인물·오브젝트 개수 설명에 차이가 있어, 숫자를 본문 규칙으로 고정하지 않았다. 입력 제한은 사용하는 앱/API의 현재 문서에 맞춘다. 검색 grounding 역시 연결된 도구의 기능이지, “검색해줘”라는 문장만으로 활성화가 보장되는 기능은 아니다.
