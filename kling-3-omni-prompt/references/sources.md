# 공식 근거와 작성상 권장 사항

확인일: **2026-09-18**. 대상은 Kling **VIDEO 3.0 Omni**. 아래 공식 지원 설명과 스킬의 판단 요령을 구분한다.

## 공식 문서에서 확인한 지원

| 출처 | 확인한 내용과 적용 범위 |
| --- | --- |
| [VIDEO 3.0 Omni Model User Guide](https://kling.ai/quickstart/klingai-video-3-omni-model-user-guide) — 2026-02-06, Capabilities / Storyboard Narration 3.0 / FAQ | Omni의 Custom Multi-Shot과 한 번의 생성 안에서 여러 샷을 구성하는 기능. 샷별 길이·프레이밍·각도·내용·카메라 움직임 지정. 문서상 단일 생성 최대 15초. Start & End Frames와 Multi-image / Element Reference도 별도 기능으로 열거한다. |
| [VIDEO 3.0 Multi-Shot Guide](https://kling.ai/blog/kling-video-3-multi-shot-guide) — 2026-07-28, Core Multi-Shot Capabilities | 3.0 시리즈의 자동 구성과 Custom 구성을 구별한다. Custom은 사용자가 샷별 계획과 길이를 지정한다. 안내 수치는 생성 길이 3–15초, 최대 6샷이다. 시리즈 안내를 모든 공급사·모드에 동일한 제한으로 적용하지 않는다. |
| [Omni Reference Workflows](https://kling.ai/blog/kling-video-3-omni-reference-workflows-multi-element) — 2026-06-29, Reference Workflows / Multi-Element Reference Workflow Planning | 제품에서 실제로 선택한 자산에 역할을 부여하고, 이미지가 안내할 특징과 요소가 등장할 샷·상호작용을 설명하는 방법. 참고 이미지가 곧 특정 컷의 고정 프레임이라는 설명은 아니다. |
| [VIDEO O1 User Guide](https://kling.ai/quickstart/klingai-video-o1-user-guide) — 2025-12-15, Frames / Transformation | 영상 전체의 시작·끝 프레임을 지정하는 예시와 업로드 슬롯 설명. 3.0 Omni 가이드가 편집·변환 설명으로 연결하는 선행 자료다. O1의 기능 조합이나 길이 제한을 그대로 Omni의 현행 사양으로 옮기지 않는다. |
| [Image-to-Video Guide](https://kling.ai/quickstart/image-to-video-guide) — 2025-11-24 | 입력 이미지가 장면을 제공할 때 주체의 동작을 중심으로 설명하는 공통 작성 원리. Omni 전용 기능 명세는 아니다. |

Omni 가이드의 입력 FAQ는 영상 입력 유무에 따라 이미지/Element 한도가 달라짐을 설명한다. Native Audio 표에도 영상 입력 시의 제한이 있다. 실제 묶음을 정할 때는 현재 사용하는 모드의 길이·샷 수·참조 구성·오디오 조합을 확인한다. 위 날짜의 안내 수치는 영구적인 규칙이 아니다.

## 확인하지 못한 기능

위 공식 자료에서는 **Custom Multi-shot의 각 컷마다 별도 이미지로 시작 프레임을 고정하는 기능**을 확인하지 못했다. 클립의 시작·끝 프레임 지정, 후속 샷용 참고 이미지, 샷별 구도 지시는 서로 다른 개념이다. 자료 미확인을 기능 부재의 단정으로 확대하지 않으며, 새로운 공식 명세가 확인되기 전에는 컷별 프레임 고정을 약속하지 않는다. 참조 일관성도 픽셀 단위 재현의 보장이 아니다.

## 이 스킬의 작성상 권장 사항

- 여러 샷 설계가 있으면 인접 샷의 묶음을 적극 검토하고, 연출 의도·지원 길이·참조 구성·독립 수정 필요성을 비교한다. 이는 공식 필수 절차나 자동 최적화 기능이 아니다.
- 시간·의상 변화나 손·소품 접촉은 표현할 내용이다. 그 사실만으로 무조건 분리하지도, 성공을 보장하며 묶지도 않는다.
- 샷 ID·순서·의도·길이는 기존 설계를 유지한다. 제약을 맞추기 위한 묶음 분리는 가능하지만 임의 시간 압축이나 새 컷 추가는 하지 않는다. ID는 관리 표기이며 Kling의 전용 제어 문법이 아니다.

본문의 9초·3샷 예시는 이 판단을 설명하기 위해 직접 작성했다. **실제 영상 생성으로 검증하지 않았으며**, 모든 샷에서 의도·길이·참조가 정확히 반영된다는 보장은 아니다.
