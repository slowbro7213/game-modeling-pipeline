---
name: game-modeling-pipeline
description: 게임용 3D 자산의 원화와 4면도 제작, Blender 모듈 모델링·애니메이션, 변경 검증과 게임용 최적화·GLB 변환을 조율한다. 새 게임 모델을 만들거나 기존 모델을 수정·점검·내보낼 때 사용한다.
metadata:
  version: "1.0.0"
---

# 게임용 3D 모델 제작

사용자가 요청한 단계만 수행한다. 점검이나 설명 요청은 원본 변경과 내보내기를 수반하지 않는다. 현재 작업 공간의 AGENTS.md와 대상 게임·모델의 기록에서 입력, 출력 위치, 기준 버전, 엔진 및 제약을 확인한다. 다른 프로젝트의 설정을 추정해 적용하지 않는다.

## 작업별 참조

해당 단계에 필요한 문서만 읽는다. 새 원화나 모델을 만들거나 모듈 경계를 변경할 때는 먼저 원화 지침의 모듈 확인 절차를 적용한다. 모델을 변경한 뒤에는 검증 지침도 적용한다.

- [원화와 설계](references/concept-art.md) — 모듈 설명 확인, ComfyUI 로컬 생성, 전체 원화와 상세도 일치
- [Blender 모델링](references/blender-modeling.md) — 단위, 조립, 이름, 피벗, 재질과 원본 보존
- [애니메이션](references/animation.md) — 개별 Action, 시연과 엔진 동작의 분리
- [검증](references/validation.md) — 전후 비교와 [읽기 전용 검사 도구](scripts/audit_blend.py) 사용 방법
- [게임용 변환](references/game-export.md) — 사본 최적화, UV·PBR, LOD, 충돌체, 셰이더 및 납품

- 작업에 맞는 기존 스킬을 확인하고 필요한 것만 이용한다. 예를 들어 Blender 모델링에는 blender-modeler, 재질에는 materials, 애니메이션에는 animation, 변환에는 export-pipeline과 대상 엔진 스킬을 참고한다. 실제 연결 상태와 설치 버전을 확인한다.

편집 원본은 버전으로 보존한다. GLB는 사용자가 익스포트 또는 시험 변환을 요청한 경우에만 만든다. 완료 보고에서 Blender 확인 결과와 엔진에서 검증한 범위를 구분한다.
