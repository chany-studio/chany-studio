# Chany's Studio 설치 및 업데이트

**2.25.0:** 드라마 대본 스킬에 이야기 뼈대 점검을 더했습니다. 대본을 쓰기 전에 주인공과 대표 시청자의 욕망·두려움·장애물을 적고, 다섯 박자로 흐름을 확인하며, 장면마다 시청자의 눈으로 읽습니다. 썸네일과 제목의 역할을 나누는 기준도 넣었습니다.

**2.24.0:** 이미지와 영상 모델의 고정 기본값을 없앴습니다. 작업마다 필요한 조건(제품 원본 유지, 부분 수정, 글자, 인물, 벡터, 길이와 소리 등)을 먼저 정리하고, 그때 연결된 도구가 제공하는 모델 가운데 맞는 것을 골라 이유와 함께 확인 카드에 보여줍니다. 직접 정한 모델과, 이미 승인된 결과물이 있는 묶음(카드 시리즈나 한 페이지처럼 함께 쓰는 것)의 모델은 그대로 둡니다. 정해진 모델에 맞춰 프롬프트를 쓰는 새 스킬 `chany-model-prompting`을 추가했고, 미드저니 V9와 Meta Muse 2(영상·이미지) 안내가 들어 있습니다. 스킬 수는 45개입니다.

**2.23.0:** 영상 제작 현장에서 다듬은 기준을 드라마·캠페인 영상·이미지 수정 스킬에 더했습니다. 유료 생성 전에 콘티의 축·시선·샷 크기를 자동으로 검사하고 블렌더로 구도를 미리 보는 도구, 연기 지시와 컷 사이 일관성을 맞추는 문서, 실제 제작에서 지적받고 고친 규칙 모음, 미드저니 영상 지침이 들어갑니다. 레퍼런스 영상의 호흡과 샷 흐름을 따라 만드는 제작 순서, 수정 회차마다 쓰는 대조·검수 기준과 편집 검사 도구, 글자가 있는 사진을 왜곡 없이 합성하는 방법도 추가했습니다. 스킬 수는 44개 그대로입니다.

**2.22.0:** 드라마·이미지·모션·숏폼 재편집·이미지 수정·제품 컷 스킬에 제작 기준 문서 9편을 더했습니다. 컷 설계, 생성 프롬프트, 마감에서 무엇을 정해야 하는지 필수 항목과 점검표로 안내합니다. 제품 사진의 구도·조명은 Behance에서 찾고, 선택한 레퍼런스와 제품 사진을 함께 넣어 제작하도록 연결과 검수를 보강했습니다. 내 제품에 맞는 인스타그램 인기 릴스를 Apify로 찾고, 실제 재생수·좋아요를 비교합니다. 릴스는 실제 영상 본편을 확인한 뒤 추천하며 캡션만 확인한 후보는 제외합니다. 공유수는 요금제와 실제 반환 여부를 확인하며 미확인 값을 만들지 않습니다. [검증 결과와 사용법](https://github.com/chany-studio/chany-studio/blob/main/docs/APIFY-INSTAGRAM-VERIFICATION.md)

**2.18.0 새 기능:** 내 제품·서비스를 선택한 레퍼런스 구도에 넣기, 선별한 참고 사이트와 선택형 Metricool 분석, 최신 모델의 실제 입력 제약을 연결했습니다. [바로 쓰는 요청문과 사용법](REFERENCE-INSERTION-GUIDE.md). 기존 프로젝트의 모델과 승인 자료는 유지합니다.

[공식 설치·사용설명서 (Notion)](https://jolly-phlox-79c.notion.site/Chany-s-Studio-3c783e9464668140b794ee076be24406)

## 공통 마켓플레이스 주소

```text
https://github.com/chany-studio/chany-studio
```

축약형이 필요한 화면에서는 다음 값을 입력합니다.

```text
chany-studio/chany-studio
```

화면 표시명은 **Chany's Studio**입니다. 기존 설치와 업데이트가 끊기지 않도록 내부 마켓플레이스 및 플러그인 식별자는 `photo-reference-studio`를 유지합니다.

## ChatGPT Work: 먼저 계정에 설치하기

처음 쓰는 분은 [Work 설치부터 Apify 연결까지 단계별 안내](https://chany-studio.chanjunpark.chatgpt.site/work-start.html)를 따라 하세요. 계정 권한 확인·입력값·첫 요청문·문제 해결을 한 화면에 정리했습니다.

**Codex에 설치했다고 ChatGPT Work Cloud에도 설치되는 것은 아닙니다.** Work에서는 `chatgpt.com/plugins`의 개인용 목록에서 챠니 스튜디오의 설치 상태를 확인합니다. 로컬 사용자 스킬 연결도 Work Cloud로 전달되지 않습니다.

1. [공식 사이트의 설치·시작하기](https://chany-studio.chanjunpark.chatgpt.site/#start)에서 **ChatGPT Work → Work용 플러그인 내려받기**를 누릅니다. 개발자는 이 저장소에서 `python3 scripts/package-chatgpt-work.py /tmp/chany-studio-work.zip`으로 같은 패키지를 만들 수 있습니다. 이미 같은 파일이 있으면 다른 이름을 지정합니다.
2. ChatGPT의 **플러그인 → 추가 → 플러그인 압축 파일 업로드**에서 파일을 선택합니다.
3. **Chany's Studio → 플러그인 설치**를 누릅니다. 2.25.0·스킬 45개를 확인합니다. ‘데스크톱 앱에서 열기’만 보이면 Work 호환 패키지가 아닙니다.
4. 인스타 지표 검색에는 별도로 **추가 → 사용자 지정 MCP 서버 추가**에서 이름 `Apify`, 서버 URL `https://mcp.apify.com`, 인증 `OAuth`를 선택하고 본인의 Apify 계정 연결을 승인합니다. 비밀키를 대화나 ZIP에 넣지 않습니다. 기존 Work 연결이 있으면 재사용합니다.
5. 새 **Work** 대화에서 제품 설명과 “이 제품에 맞는 인스타 릴스 3개 찾아줘”라고 요청합니다. 도구 이름을 말할 필요는 없습니다. 비용 한도가 없으면 제시된 검색 범위·예상 비용을 확인한 뒤 한도를 승인합니다.

Work용 ZIP은 기존 스킬·참조·비교 스크립트를 유지하고, 데스크톱 MCP 설정은 넣지 않습니다. Apify와 Higgsfield는 ChatGPT에서 연결한 플러그인의 실제 도구를 사용합니다. 로컬 Adobe 작업·브라우저 캡처 등은 해당 환경의 도구가 있어야 실행할 수 있으며, Work 설치가 그 기능까지 모두 제공한다는 뜻은 아닙니다.

[OpenAI 패키지 안내](https://developers.openai.com/plugins/build/plugins) · [Apify의 ChatGPT 연결 안내](https://docs.apify.com/integrations/chatgpt)

## Codex 앱

1. **Plugins → Add marketplace**를 엽니다.
2. 공통 GitHub 주소를 입력합니다.
3. 추가된 **Chany's Studio**를 엽니다.
4. `photo-reference-studio`의 구성 요소와 Higgsfield 연결을 확인합니다.
5. **Install**을 누르고 연결 승인을 완료합니다.
6. 새 대화 또는 새 Codex 작업을 시작합니다.

관리형 워크스페이스에서는 관리자가 플러그인 설치 정책과 Higgsfield 접근을 허용해야 할 수 있습니다.

### Codex에서 설치됐는데 챠니 안내를 못 찾을 때

2026-11-17 새 대화 검증에서 플러그인은 설치·활성화되어 있었지만, 처음 제공된 스킬 목록에 챠니 항목이 빠지는 현상을 확인했습니다. Apify만 실행되는 경우에는 챠니의 제품 적합도·수집량·비용 비교 기준이 적용되지 않을 수 있습니다.

이 경우 이 저장소를 내려받은 폴더에서 다음 명령을 한 번 실행합니다. Node.js와 설치된 Codex CLI가 필요합니다.

```bash
node scripts/install-codex-entry.mjs --install
```

사용자 스킬 폴더 `~/.agents/skills/chany-studio-entry`에 이 저장소의 시작 안내를 연결합니다. 기존 사용자 파일은 덮어쓰지 않으며, 플러그인 본체 44개 스킬을 복사하지 않습니다. 시작할 때마다 공식 플러그인 목록에서 현재 설치·활성화된 버전을 확인하고 그 버전의 안내를 읽습니다. 설치본이 없거나 꺼져 있으면 자동 설치·활성화하지 않고 알려줍니다.

새 대화에서 “챠니 스튜디오로 이 제품에 맞는 인스타 릴스 3개 찾아줘”라고 요청해 확인합니다. Apify를 연결하고 검색 비용 한도를 승인한 상태라면 사용자가 검색기 이름이나 후보 URL을 지정할 필요가 없습니다. 무료 크레딧 사용도 검색 비용에 포함하며, 공유수는 현재 요금제에서 실제로 지원되는 경우만 표시합니다.

이 연결은 저장소 폴더를 옮기거나 삭제하면 끊어집니다. 해제하려면 원래 저장소에서 아래 명령을 실행합니다. 본체 플러그인과 Apify 연결에는 영향을 주지 않습니다.

```bash
node scripts/install-codex-entry.mjs --remove
```

이는 여러 플러그인을 설치한 Codex 환경에서 발견한 누락을 보완하는 선택형 연결입니다. 모든 ChatGPT 웹·클라우드 환경에 자동 적용되는 기능은 아닙니다. [OpenAI의 사용자 스킬·폴더 연결 안내](https://developers.openai.com/codex/skills)를 따릅니다.

## Claude Cowork

대화 안 레퍼런스 이미지 표시에는 Claude Desktop이 실행되는 컴퓨터의 **Node.js 18 이상**이 필요합니다. `node --version`이 동작하지 않으면 [Node.js LTS](https://nodejs.org/en/download)를 설치하고 Claude Desktop을 다시 시작하세요.

Node.js는 컴퓨터에서 작은 도우미 프로그램을 실행해 주는 무료 도구입니다. 여기서는 Pinterest 레퍼런스 이미지를 대화 안에 미리 보여 줄 때만 쓰입니다. `node --version`은 Node.js가 설치됐는지 확인하는 명령인데, 직접 입력하기 어렵다면 건너뛰고 [초보자용 Node.js 설치 순서](TROUBLESHOOTING.md#nodejs가-필요하다고-나와요-claude-cowork-이미지-미리보기)를 따라 하세요. Node.js가 없어도 이미지 생성은 쓸 수 있습니다.

1. **Customize → Plugins → Browse plugins**를 엽니다.
2. **Personal plugins의 `+` → Add marketplace → Add from a repository**를 선택합니다.
3. 공통 GitHub 주소를 입력합니다.
4. `photo-reference-studio`를 선택하고 **Install**을 누릅니다.
5. Higgsfield 인증을 완료합니다.
6. `reference-preview` 연결이 활성화됐는지 확인합니다. 이 연결에는 별도 로그인이 필요하지 않습니다.
7. 새 Cowork 작업을 시작합니다.

## Claude Code

```text
/plugin marketplace add chany-studio/chany-studio
/plugin install photo-reference-studio@photo-reference-studio
/reload-plugins
```

모든 프로젝트에서 개인적으로 사용하려면 설치 범위에서 **User scope**를 선택합니다.

## Higgsfield 연결과 크레딧

- 이미지와 영상을 실제로 만들려면 Higgsfield(이미지·영상 생성 서비스) 계정이 필요합니다.
- 설치 과정이나 앱의 설정 → 커넥터(또는 앱) 화면에서 Higgsfield를 연결하고 로그인합니다.
- 플러그인에는 크레딧이 들어 있지 않습니다. 크레딧 충전과 요금은 Higgsfield에서 확인하세요. 실제 비용과 잔액은 생성 직전 확인 카드에 표시됩니다.
- 프로젝트 설정과 기획은 생성 크레딧을 쓰지 않습니다. Apify로 인스타그램 지표를 조회하면 별도 사용량이 발생할 수 있어 실행 전에 요금과 상한을 확인합니다.

## 인스타그램 인기 사례 검색 연결 (선택)

Apify 공식 플러그인을 설치하고 계정을 연결하면 키워드 검색과 공개 지표 확인에 사용할 수 있습니다. 이미 제공한 레퍼런스를 분석할 때는 설치가 필요하지 않습니다. 앱에 실행 도구가 나타나는지 새 대화에서 확인하세요. 2026-11-17 무료 계정 실검증에서 재생수·좋아요 수집은 성공했고, 공유수는 무료 계정 지원 제한을 확인했습니다. 유료 요금제의 공유수 반환은 이번에 검증하지 않았습니다.

## 설치 확인

플러그인 상세에서 다음을 확인합니다.

- 표시 이름: `Chany's Studio`
- 내부 식별자: `photo-reference-studio`
- 버전: `2.25.0`
- 대표 Skill: `chany-studio`
- 프로젝트 Skill: `chany-project`
- 전문 Skill: 마케팅 브리프, JTBD 고객 분석(`chany-jtbd-persona`), Meta 광고 리서치(`chany-meta-ad-research`), 레퍼런스 보드(사이트 미지정 시 Behance 6장, 특정 사이트 지정 시 기본 6장, 또는 요청 수량), 전문 크리에이티브 디렉션(`chany-creative-direction`), 모델별 프롬프트(`chany-model-prompting`), 브라우저 캡처 영상 레퍼런스 준비(`chany-video-reference-ingest`), 제품 에셋, 키비주얼, 상세페이지, 광고, 편집, 패션, 콘셉트형 캠페인 영상(`chany-campaign-video`), 광고 모션 디자인(`chany-motion-design`), 미디어 생성 실행·재개(`chany-media-production-loop`), 영상 조립·컷 교체(`chany-video-assembly`), 환경 점검(`chany-preflight`), 게시 전 검수(`chany-publication-review`)
- 업종 Skill: 전문 서비스, 교육, 헬스케어, 식당·카페/F&B, 호텔·여행, 공간·인테리어·부동산, 디지털 제품, 자동차·모빌리티, 소비자 기술, 기업·채용, 공연·전시·행사·지역축제
- 연결: Higgsfield
- Claude Cowork 추가 연결: 항상 로드되는 `reference-preview`
- 이미지·영상 모델: 고정 기본값 없음. 작업마다 현재 연결에서 맞는 모델을 고릅니다

명시 호출은 ChatGPT Work에서 `@스킬명`, Codex에서 `$스킬명`을 사용합니다. Claude Cowork에서는 `/project-studio` 슬래시 명령을 제공하며, 나머지 전문 스킬은 자연어 요청에 맞춰 자동 선택합니다. 2.2.0부터는 업종 스킬이 전략·증거·규정 확인 방향을 정하고 공통 제작 스킬이 실제 산출물을 만드는 2축 구조입니다.

새 업종 스킬의 내부 이름은 다음과 같습니다.

```text
chany-professional-services
chany-education-marketing
chany-healthcare-marketing
chany-food-dining
chany-hospitality-travel
chany-space-real-estate
chany-digital-product-marketing
chany-automotive-marketing
chany-consumer-tech-marketing
chany-corporate-employer
chany-live-culture-events
```

새 작업에서 다음 요청으로 확인할 수 있습니다.

```text
Chany's Studio가 지원하는 전문 스킬과 광고 캠페인 제작 순서를 알려줘.
```

업종 호출도 새 작업에서 확인합니다.

```text
Claude Cowork: 신규 호텔 예약 캠페인에 맞는 업종 오버레이와 제작 스킬 체인을 알려줘.
ChatGPT Work: @chany-hospitality-travel로 신규 호텔 예약 캠페인의 방향을 잡아줘.
Codex: $chany-hospitality-travel로 신규 호텔 예약 캠페인의 방향을 잡아줘.
```

플랫폼별 레퍼런스 표시 테스트:

```text
Claude Cowork(자연어 자동 선택): 제품 촬영 레퍼런스 6장을 Pinterest에서만 찾아 링크나 HTML이 아니라 이 대화에 이미지로 보여줘.
ChatGPT Work: @chany-reference-board로 제품 촬영 레퍼런스 6장을 Pinterest에서만 찾아 링크나 HTML이 아니라 이 대화에 이미지로 보여줘.
Codex: $chany-reference-board로 제품 촬영 레퍼런스 6장을 Pinterest에서만 찾아 링크나 HTML이 아니라 이 대화에 이미지로 보여줘.

ChatGPT Work: @chany-commercial-photo-reference로 Production Paradise의 전문 광고사진 레퍼런스 6장을 대화에 보여줘.
Codex: $chany-award-ad-reference로 Ads of the World의 광고 사례 레퍼런스를 비교해줘.
```

프로젝트 설정 테스트:

```text
Claude Cowork: /project-studio 테스트 광고 프로젝트를 설정해줘.
ChatGPT Work: @chany-project로 테스트 광고 프로젝트를 설정해줘.
Codex: $chany-project로 테스트 광고 프로젝트를 설정해줘.
일반 메시지 호환 별칭: /project-studio 테스트 광고 프로젝트를 설정해줘.
```

Claude Cowork에서는 빠진 캠페인 정보가 **Ask your question** 카드로 표시되고, 설계안 뒤에 `승인 후 생성 (권장)`·`설계 수정`·`취소` 카드가 나타나는지 확인합니다. 입력이나 기존 기록에 이미 있는 내용은 재질문하지 않으며, 질문 카드가 노출되지 않거나 빈 응답이면 일반 텍스트 확인으로 안전하게 전환해야 합니다. `취소`는 재질문 없이 Chany 단계를 끝냅니다.

## 유료 생성과 최종 게시 계약 확인

2.24.0부터 생성형 정적 이미지와 부분 편집에는 플러그인이 정해 둔 기본 모델이 없습니다. 작업마다 필요한 조건에 맞춰 현재 도구가 제공하는 모델을 고르고, 고른 모델과 실제로 실행된 모델을 함께 보여줍니다. 확인되지 않은 모델 이름을 표시하지 않습니다. 직접 지정한 모델(예: GPT Image 2.6, `gpt_image_2_6`)과 이미 승인된 결과물이 있는 묶음의 모델은 그대로 유지하며, 중간에 모델을 바꿀 때는 이유와 범위를 승인받습니다. 영상도 컷마다 같은 방식으로 고르며, 음성·클립 조립은 대상이 아닙니다.

유료 미디어 생성 전에는 연결된 서비스의 **현재 도구 스키마와 카탈로그**를 다시 읽습니다. 무료 견적·비용 미리보기·검증 기능이 있으면 먼저 실행하고, 최종 프롬프트, 입력별 역할, 실제 선택된 모델·워크플로와 옵션, 서버 조정값, 생성 수량, 제공자가 반환한 크레딧 정보를 한 번에 보여준 뒤 해당 버전에 대한 승인을 받습니다. 문서에 적힌 모델명·가격표·플랫폼 수치를 현재 값처럼 사용하지 않습니다. 모델이나 공급자 변경은 기존 견적과 승인을 무효화하므로 새 사전검토를 거칩니다.

타임아웃이나 연결 해제로 결제·생성 결과가 불명확하면 같은 요청을 다시 제출하지 않습니다. 원래 작업 영수증과 상태·기록을 먼저 확인해 기존 결과를 이어받고, 요청 의미·입력 역할·모델·옵션·수량·길이·비율·언어·크레딧 한도가 바뀌면 새 견적과 승인을 받습니다.

게시 전에는 정확한 최종 카피, 오퍼, 목적지, 크롭·배치와 렌더 버전을 `chany-publication-review`로 검토합니다. 이 검수는 현재 공식 1차 출처와 날짜, 다섯 검토 레인, 안정적인 버전 식별자와 이름이 지정된 사람 검토자를 사용합니다. 상태는 `blocked`, `draft-only`, `ready-for-named-human-review`, `reviewed-by-named-owner` 중 하나이며, 어느 상태도 법률 자문·법률적 승인이나 자동 게시 권한을 뜻하지 않습니다.

## 기존 사용자 업데이트

### ChatGPT Work

개인용 **Chany's Studio → 추가 작업 → 새 버전 업로드**에서 새 Work용 ZIP을 올리고 새 Work 대화를 시작합니다. Git 저장소를 갱신하거나 Codex 마켓플레이스를 새로고침하는 것만으로 이 클라우드 설치본이 갱신되지는 않습니다.

### Codex 앱

가져온 마켓플레이스 또는 워크스페이스 플러그인에서 **Refresh**를 누른 뒤 새 작업을 시작합니다.

### Claude Cowork

1. **Customize → Plugins**를 엽니다.
2. `photo-reference-studio` 마켓플레이스에서 **Update**를 누릅니다.
3. 버전 `2.25.0`, `chany-project`, `chany-jtbd-persona`, `chany-meta-ad-research`, `chany-creative-direction`, `chany-model-prompting`, `chany-campaign-video`, `chany-viral-product-remake`, `chany-ad-variants`, `chany-shortform-recut`, `chany-product-3d`, `chany-media-production-loop`, 공통 제작 스킬과 11개 업종 스킬 목록을 확인합니다.
4. 새 Cowork 작업을 시작합니다.

### Claude Code

```text
/plugin marketplace update photo-reference-studio
/plugin update photo-reference-studio@photo-reference-studio
/reload-plugins
```

## 예전 버전의 변경 내용

버전별로 바뀐 점은 [변경 이력](../CHANGELOG.md)과 [고급·개발자 안내의 버전별 변경 요약](ADVANCED.md#버전별-변경-요약)에 있습니다.

## 업데이트가 반영되지 않을 때

- 설치 상세의 버전이 `2.25.0`인지 확인합니다.
- Refresh 또는 Update 뒤 반드시 새 대화나 새 작업을 시작합니다.
- Claude Code에서는 `/plugin`의 Errors 탭을 확인합니다.
- Claude Cowork에서 레퍼런스 이미지가 안 보이면 Node.js 18 이상과 `reference-preview` 연결을 확인합니다. Node.js 설치 방법은 [문제 해결의 Node.js 안내](TROUBLESHOOTING.md#nodejs가-필요하다고-나와요-claude-cowork-이미지-미리보기)를 보세요.
- Higgsfield 실행이 안 되면 연결을 해제한 뒤 호스트의 로그인 화면에서 다시 인증합니다.

삭제와 재설치는 [문제 해결 가이드](TROUBLESHOOTING.md)를 먼저 확인한 뒤 최후 수단으로 사용하세요.

## 2.24.0 모델 선택과 모델별 프롬프트 확인

새 스킬 `chany-model-prompting`이 추가되어 스킬은 45개입니다. 업데이트 뒤 새 작업에서 “이 방향을 미드저니 V9 프롬프트로 써줘”, “Muse 2로 대사 있는 영상 프롬프트를 써줘”처럼 요청해 확인합니다. 이미지나 영상을 요청했을 때 확인 카드에 고른 모델과 그 이유가 함께 나오는지도 확인합니다.

- 고정된 기본 모델이 없습니다. 쓰고 싶은 모델이 있으면 이름을 말해 주세요. 말하지 않으면 작업에 맞는 모델을 골라 이유를 보여 드립니다.
- 이전 버전에서 만든 프로젝트에는 `Default still-image model`로 시작하는 줄(옛 기본 모델 표시)이 남아 있을 수 있습니다. 이미 승인된 결과물이 있는 묶음은 그 결과물을 만든 모델을 그대로 쓰고, 새 묶음은 작업에 맞게 다시 고릅니다. 그 줄 자체를 새 문구로 바꾸려면 “프로젝트 설정을 업데이트해줘”라고 요청하세요. 바뀔 내용을 먼저 보여 드린 뒤 고칩니다.
- 미드저니는 이 플러그인과 연결되어 있지 않습니다. 프롬프트와 결과에서 확인할 점까지 써 드리고, 실행은 본인 미드저니 계정에서 직접 하시면 됩니다.
- 모델의 기능·한도·요금은 바뀝니다. 안내 문서에 확인한 날짜가 적혀 있고, 유료 실행 전에 다시 확인합니다.

## 2.23.0 영상 현장 기준 확인

새 스킬은 없습니다. `ai-drama-production`, `chany-campaign-video`, `chany-image-edit` 안에 참고 문서와 도구가 더해졌습니다. 업데이트 뒤 새 작업에서 “이 콘티를 생성 전에 검사해줘”, “연기가 어색한데 연기 지시를 고쳐줘”, “이 레퍼런스 영상의 호흡과 샷 흐름을 따라 만들자”, “자막만 고친 판인데 소리가 그대로인지 검사해줘”, “이 사진 두 장을 왜곡 없이 합쳐줘”처럼 요청해 확인합니다.

- 콘티 검사와 사진 합성 도구는 실행 환경에 Python 3가 있어야 합니다. 사진 합성 도구는 Pillow와 NumPy가, 색 덩어리 안내 그림은 Pillow가 더 필요합니다.
- 레퍼런스 영상에서 가져오는 것은 호흡과 샷 흐름 같은 문법입니다. 장면 순서를 컷마다 그대로 맞추는 방식은 내 영상이거나 허락받은 영상일 때만 씁니다.
- 편집 검사 도구는 편집표 확인과 볼 곳 목록까지는 Python 3만으로 실행됩니다. 실제 영상 검사는 ffmpeg와 ffprobe가, 투명 자막 레이어 검사는 Pillow가 더 필요합니다. 통과는 지정한 기술 항목에 한하며 직접 보고 듣는 확인을 대신하지 않습니다.
- 블렌더 콘티는 블렌더와 ffmpeg가 설치된 컴퓨터에서만 실행됩니다. 없으면 콘티 검사와 색 덩어리 안내 그림까지만 쓰고, 실행하지 않은 확인을 했다고 하지 않습니다.
- 이 문서들은 설계와 검수의 기준입니다. 유료 생성의 승인이나 완성 영상의 합격을 대신하지 않습니다.

## 2.22.0 제작 스킬 확인

업데이트 후 Chany’s Studio의 스킬 목록에서 `adobe-video-pipeline`, `adobe-after-effects-production`, `adobe-premiere-finishing`, `image-asset-production`을 확인하세요. 네 스킬은 플러그인에 포함되어 있으므로 따로 설치할 필요가 없습니다. 로컬 프로젝트의 `.claude/skills/` 변경만으로 Cowork의 설치된 플러그인이 갱신되지는 않습니다.

## 드라마 스킬 확인

2.18.0에는 기존 43개 스킬과 `ai-drama-production`, `cinematic-director`가 포함됩니다. 설치 상세에서 버전과 두 스킬을 확인한 뒤 새 작업에서 “짧은 드라마의 대본과 컷별 콘티를 만들어줘”로 시작합니다. 설치는 실제 영상 생성·편집 실행이나 공개 승인을 뜻하지 않습니다. 제작표 자동 검사는 실행 환경에 Python 3가 있을 때 사용할 수 있습니다.
