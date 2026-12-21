# game-modeling-pipeline

게임용 원화를 바탕으로 Blender 모델을 제작하고, 애니메이션과 게임용 변환 결과를 점검하는 Codex 스킬입니다. 필요한 단계만 요청할 수 있습니다. 모델링 중에는 편집 가능한 `.blend`를 보존하고, GLB는 내보내기를 요청했을 때 생성합니다.

[스킬 지침](SKILL.md) · [프로젝트용 AGENTS.md 예제](examples/AGENTS.md) · [검증 방법](references/validation.md)

## 1. 설치

Codex와 Git이 필요합니다. 비공개 저장소에 접근할 수 있는 GitHub 계정으로 Git 인증을 먼저 설정하세요. Blender 작업에는 로컬 Blender가, 원화 생성에는 실행 중인 ComfyUI와 사용할 로컬 모델이 필요합니다. 스킬 설치에 이 프로그램이나 모델 파일은 포함되지 않습니다.

### Windows PowerShell에서 신규 설치

저장소 최상위에 `SKILL.md`가 있으므로 저장소 자체를 스킬 폴더로 복제합니다. 아래 예제는 같은 PowerShell 창에서 순서대로 실행합니다.

```powershell
$codexRoot = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$skill = Join-Path $codexRoot 'skills/game-modeling-pipeline'
if (Test-Path -LiteralPath $skill) {
    Write-Host '기존 설치를 확인하세요. 다시 복제하지 않습니다.'
} else {
    git clone https://github.com/slowbro7213/game-modeling-pipeline.git $skill
}
Test-Path -LiteralPath (Join-Path $skill 'SKILL.md')
```

마지막 결과가 `True`인지 확인합니다. Codex에서 새 대화를 열고 `$game-modeling-pipeline`을 선택해 보세요. 목록에 없으면 Codex를 재시작하고 설치 폴더 안에 같은 이름의 하위 폴더가 한 번 더 생기지 않았는지 확인하세요.

### 기존 설치 업데이트

위에서 설정한 `$skill` 폴더가 이 저장소의 Git 복제본인 경우에 사용합니다. 먼저 `git -C $skill status -sb`와 `git -C $skill remote -v`로 로컬 변경과 원격 주소를 확인하세요. 로컬 수정 사항은 먼저 보존하세요.

```powershell
git -C $skill pull --ff-only
```

업데이트는 스킬 폴더에만 적용됩니다. 프로젝트에 복사한 지침은 변경된 예제와 비교하여 필요한 규칙만 반영하세요.

## 2. AGENTS.md 연동

스킬은 공통 제작 절차를 제공합니다. 작업 공간의 `AGENTS.md`는 대상 게임, 모델, 버전 및 저장 위치를 정하고 제작 요청에 이 스킬을 사용하도록 지정합니다. [예제 파일](examples/AGENTS.md)을 프로젝트 루트에 복사하세요. 이미 지침이 있는 프로젝트에서는 기존 경로와 규칙을 유지하고 예제의 **제작 스킬 연동** 부분을 병합하세요.

```powershell
$workspace = Join-Path $HOME 'GameModelingTool'  # 실제 작업 루트로 변경
New-Item -ItemType Directory -Path $workspace -Force | Out-Null
$target = Join-Path $workspace 'AGENTS.md'
if (Test-Path -LiteralPath $target) {
    Write-Host '기존 AGENTS.md를 유지합니다. 예제와 비교해 병합하세요.'
} else {
    [System.IO.File]::Copy((Join-Path $skill 'examples/AGENTS.md'), $target, $false)
}
```

Codex에서 **작업 루트**를 프로젝트로 열고 새 대화를 시작합니다. 예제는 복사된 위치를 기준으로 경로를 계산합니다. 아래는 두 게임에서 같은 이름의 모델을 관리하는 예시입니다. 폴더는 실제 작업 시 필요한 것부터 만듭니다.

```text
GameModelingTool/
├── AGENTS.md
└── projects/
    ├── Europa/
    │   ├── GAME.md
    │   ├── AGENTS.md                 # 게임 전용 규칙이 있을 때
    │   └── assets/Rover/
    │       ├── PROJECT.md
    │       ├── 03_blender/Europa_Rover_R001.blend
    │       └── output/R001/05_export/
    └── Titan/
        └── assets/Rover/
            ├── PROJECT.md
            ├── 03_blender/Titan_Rover_R001.blend
            └── output/R001/05_export/
```

`GAME.md`에는 게임의 엔진과 아트 방향을, `PROJECT.md`에는 모델의 모듈 구성, 원화, 리비전, 사용한 스킬 버전과 검증 결과를 기록합니다. 스킬을 업데이트해도 기존 모델의 리비전은 유지합니다.

## 3. Codex에서 사용하기

아래 요청을 하나씩 실행해 보세요. 먼저 파일을 변경하지 않고 연동 상태를 확인할 수 있습니다.

**연동 확인**

```text
$game-modeling-pipeline 스킬의 버전과 이 작업 공간의 AGENTS.md를 확인하세요.
Europa 게임과 Titan 게임의 Rover R001 결과 경로를 각각 알려주세요.
파일은 생성하거나 수정하지 마세요.
```

두 경로에 각각 `projects/Europa/`와 `projects/Titan/`이 포함되는지 확인합니다.

**원화에서 모델 만들기**

```text
$game-modeling-pipeline 으로 Europa 게임의 Rover를 제작하세요.
첨부한 원화를 기준으로 전장 2m, 모듈은 차체·좌우 바퀴·회전식 센서입니다.
센서의 회전축과 바퀴의 구동축을 독립적으로 설정하세요.
먼저 블록아웃을 .blend로 저장하고 원화와 비례를 비교하세요. GLB는 만들지 마세요.
```

원화나 새 모델의 모듈 구분이 불분명하면 스킬이 작업 전에 설명을 요청합니다. 기존 작업을 이어갈 때는 게임 ID, 모델 ID와 기준 리비전을 명시하세요.

**검사와 내보내기**

```text
$game-modeling-pipeline 으로 Europa/Rover R001의 부모 관계, 피벗, UV와
애니메이션을 점검하고 수정이 필요한 항목만 보고하세요. 원본은 변경하지 마세요.
```

```text
$game-modeling-pipeline 으로 Europa/Rover R001의 게임용 사본에서
모듈별 GLB를 내보내고 빈 Blender 장면에 다시 불러와 조립 위치를 확인하세요.
```

## 4. Blender 파일만 빠르게 검사하기

[검사 도구](scripts/audit_blend.py)는 Blender의 Python 환경에서 실행합니다. 아래 예제는 Blender가 PATH에 등록되어 있고 위 예시의 원본이 이미 있을 때 사용합니다. 필요하면 `$blender`를 실행 파일의 절대 경로로 바꾸세요.

```powershell
$blender = 'blender'
$model = Join-Path $workspace 'projects/Europa/assets/Rover/03_blender/Europa_Rover_R001.blend'
$audit = Join-Path $skill 'scripts/audit_blend.py'
& $blender -b --factory-startup --disable-autoexec $model --python-exit-code 1 -P $audit
```

출력에서 `GMP_AUDIT`로 시작하는 줄에 오브젝트 역할, 모듈별 개수, 액션, NLA 구간과 검토 항목이 JSON으로 표시됩니다. 검사 도구는 파일을 저장하거나 내보내지 않습니다. 정점과 애니메이션의 전후 비교, 게임 엔진 호환성은 별도로 검증해야 합니다.
