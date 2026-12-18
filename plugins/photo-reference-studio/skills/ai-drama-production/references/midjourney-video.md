# 미드저니 영상 (그림 한 장을 움직이게 할 때)

미드저니로 만든 그림을 미드저니 영상(Animate, 이미지 투 비디오)으로 움직일 때 읽는다. 한 컷의 **어느 부분이 어떻게 움직이고 어디서 멈추는지**를 첫 그림을 보며 정한다. 정지 이미지 전용 지시문이나 다른 영상 모델의 문법에는 쓰지 않는다. 모델 선택과 유료 생성의 승인·기록은 `chany-media-production-loop`가 맡는다.

확인일 2026-12-15. 옵션·길이·요금은 자주 바뀐다. 제출 직전에 [공식 Video 도움말](https://docs.midjourney.com/hc/en-us/articles/37460773864589-Video)과 실제 계정 화면을 다시 대조한다. 여기 적은 문장 순서와 검수 기준은 작업용 제안이다. 방향·시간·인물을 잠그는 공식 기능처럼 설명하지 않는다.

## 1. 첫 그림부터 판단한다

1. 시작 이미지, 콘티의 처음·중간·끝, 이웃 컷을 연다. 목표 길이와 편집 fps, 얼굴·손·의상·소품의 기준, 빛과 자막 여백을 확인한다. 첫 그림이 없으면 구상용이라고 표시하고 필요한 출발 자세를 쓴다.
2. **첫 그림이 어느 시점인지 판별한다.** 컷 끝에서 이미 올린 물건을 첫 화면으로 쓰면 들어 올리는 동작의 앞부분이 사라진다. 원래 시작 자세의 그림을 만들어 쓰거나, 기존 그림에서 가능한 짧은 구간만 시험한다. 같은 얼굴의 다른 포즈도 이 검사를 거친다.
3. 화면의 좌우와 배우의 좌우를 나눈다. 인물이 돌아서면 손은 같아도 화면에서의 쪽은 바뀐다. 눈이 볼 목표, 손과 물체가 닿는 곳, 가려졌다 드러날 순서, 움직이면 안 되는 기준선 하나를 고른다. 글자와 로고의 정확한 형태는 후편집으로 지킨다.

## 2. 동작 문장을 쓴다

- 영어 동작문을 기본으로 쓴다. 주체와 눈에 보이는 동사, 방향과 끝 자세를 먼저 쓴다. 이어서 뜻이 있는 반응 한 가지, 카메라 경로, 마지막 화면에 보일 결과를 쓴다. 그림에 이미 보이는 인물·미술·렌즈 수식을 길게 되풀이하지 않는다.
- 시선을 고정하려면 실제 대상을 가리킨다. 손에 든 물건은 움직이는 방향과 어느 쪽이 멈춰 있는지 함께 쓴다. 막연한 금지어 목록 대신 지킬 상태를 쓴다.
- 카메라가 움직여야 하면 **배경선과 피사체 크기가 어떻게 바뀌는지**도 적는다. 팬과 트래킹, 줌과 이동, 초점 이동과 카메라 이동을 구별한다.
- 한 컷에 주동작 하나를 먼저 둔다. 함께 일어나는 보조 동작은 주동작에 딸리게 쓴다. 시간 순서는 먼저·이어·멈춤으로 쓰고, 정확한 프레임은 편집표로 관리한다.
- 표정·작은 손동작·고정 쇼트는 모션 Low, 큰 전신 이동·큰 카메라 경로는 High를 먼저 시험한다. High는 왜곡이 늘 수 있다. 수동 지시가 더 잘 듣게 하려면 Raw를 고려한다. 모두 경향이고 물리적 잠금이 아니다.
- 서로 다른 두 자세를 잇는다면 끝 프레임의 얼굴·배치·손 개수·조명·화각이 서로 맞는지 확인한다. 제자리로 돌아올 때만 루프를 쓴다. 연장은 끝 자세가 정상이고 다음 동작과 이어질 때 고른다.

### 카메라와 배우 동작을 함께 쓰는 예

입력 그림에 보이는 기준물을 골라 바꿔 쓴다. 옵션은 문장과 따로 정한다.

| 연출 | 영문 예문 | 화면에서 확인할 것 |
|---|---|---|
| 고정과 시선 | She keeps her chin still. Only her eyes turn toward the window at screen left. The camera stays locked, the window bar fixed at the edge. | 창살과 눈 크기가 그대로이고 눈동자가 먼저 움직인다 |
| 팬과 초점 | The camera pans a little left from the orange to her profile. Focus passes from the peel to her eyes as her fingers hold still. | 배경이 오른쪽으로 흐르고 초점이 한 번 넘어간다. 초점만 필요하면 첫 문장을 지운다 |
| 후퇴와 하향 틸트 | The camera glides back and tilts slightly down in one move. Both elbows come into view and the horizontal light rises in the frame. | 팔꿈치와 배경 높이를 각각 본다. 한쪽만 보고 복합 무빙을 인정하지 않는다 |
| 측면 추적 | She walks right. The camera tracks beside her, keeping her eyes at the right third while the near pillars sweep left faster than the far wall. | 걷는 방향, 인물 크기, 가까운 기둥과 먼 벽의 속도 차 |
| 저각 전진 | The camera skims forward just above the floor. Her face grows slightly larger while the tile reflection still fills the lower third. | 바닥 여백과 가까운 줄눈의 변화 |
| 가림과 드러남 | She raises the book until the top edge covers both eyes, her thumbs planted on the lower cover. She pauses there. | 책이 얼굴을 뚫고 지나가거나 표지가 뒤집히는 프레임 |
| 어깨 너머 | With her shoulders facing away, she turns just far enough to meet the lens over her shoulder. Her far eye clears the bridge of her nose. | 두 눈이 보이는 시점과 어깨가 돌아가는 양 |
| 제품 | Her fingertips rotate the bottle a quarter turn until the front label faces the lens. The base stays centered on the tabletop. | 바닥에 닿은 자리, 병 폭, 라벨. 실제 라벨은 원본과 대조한다 |
| 환경 루프 | A light breeze bows the curtain inward. The fabric relaxes back against the window. The frame remains still. | 처음과 끝이 이어지는 곳에서 속도와 그림자까지 이어지는가 |
| 연장 | Starting from her resting palm, the last petals drift out of frame to the left. Her hand slowly settles. | 직전 마지막 프레임에서 사라진 꽃잎이 다시 생기지 않는가 |

### 결과를 보고 한 가지씩 바꾼다

- 카메라가 소품을 따라가 버리면 고정할 배경의 모서리와 물체가 지나갈 방향을 함께 준다.
- 손이 엉키면 움직이는 손 하나와 멈춘 손 하나를 나누고, 시작 그림에서 두 손이 떨어져 있는지 확인한다.
- 인물이 갑자기 렌즈를 보면 동작이 끝날 때까지 볼 목표를 적는다. 이미 맞는 앞부분이 충분하면 그 구간만 잘라 쓴다.
- 도착 구도만 맞고 중간이 깨지면 시작·끝 그림의 손 위치와 카메라 각도 차를 줄이거나 동작을 나눈다.
- 옆으로 이동할 때 얼굴이 달라지면 회전 범위를 줄이고, 카메라가 움직일지 인물이 움직일지 하나만 남겨 비교한다.
- Low에서 몸이 굳어 보이면 뚜렷한 동작의 끝을 먼저 써 본다. 큰 이동이 꼭 필요할 때 High를 비교한다.

## 3. 옵션과 경로

- 웹에서는 생성 작업의 비디오 패널을 열어 시작 그림을 확인한다. 직접 넣으려면 생성창에서 비디오와 SD 또는 HD를 고르고 시작 프레임을 지정한다. 다시 쓸 권리가 있는 그림만 쓴다.
- 그림을 넣고 고를 수 있는 영상 옵션은 `--motion low` 또는 `--motion high`, `--raw`, `--bs 1`·`2`·`4`, 필요하면 `--end`와 끝 그림 또는 `--loop`다. 끝 그림과 루프는 목적에 맞는 하나만 고른다. 이미지용 `--ar`, `--v`, `--s`, `--edit`, `--oref`, `--sref`를 영상 동작문에 옮겨 붙이지 않는다. [공식 매개변수 목록](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameter-List)
- Discord에서 외부 그림을 쓸 때는 첫 이미지 주소와 `--video`로 영상 작업을 시작한다. 웹에서 이미 비디오와 시작 프레임을 골랐다면 이 명령이나 주소를 또 넣지 않는다.
- 자동 생성은 분위기를 탐색할 때 쓰고, 콘티에 동선과 카메라가 정해졌으면 수동 지시를 쓴다. [공식 모델 소개](https://updates.midjourney.com/introducing-our-v1-video-model/)

| 설정 | 한 편 | 두 편 | 네 편 |
|---|---:|---:|---:|
| SD 480p | 2분 | 4분 | 8분 |
| HD 720p | 7분 | 13분 | 26분 |

위 수치는 GPU 사용량이고 실제 대기 시간과 다르다(2026-12-15 공개 문서 기준). 기본 출력은 네 편이다. 같은 문장으로 두 편을 만드는 것과 두 문장에 한 편씩 따로 요청하는 것을 구별한다. 요금제에 따라 쓸 수 있는 속도와 해상도가 다르다. 소요량, 승인 한도, 남은 시간, 추가 결제 가능성을 확인한다. 승인받지 않은 자동 충전이나 다른 서비스로 돌아가지 않는다.

첫 생성은 약 5초다. 한 번 연장하면 약 4초씩 늘고 네 번까지, 모두 21초까지다. 화면비는 첫 그림을 따르고 실제 치수는 달라질 수 있다. 받은 원본의 픽셀, 길이, 프레임 수, 소리 유무를 직접 잰다. 공유용 1080p 내보내기를 생성 해상도로 적지 않는다.

### 제출 화면에서 볼 것

1. 시작 그림의 후보 번호와 썸네일, 끝 그림 또는 루프, 해상도, 모션, Raw, 배치 수. 입력창의 옵션과 설정 패널이 다르면 패널을 맞추고 다시 본다. **엔터를 누르기 전에 화면의 배치 수를 확인한다.**
2. 제출 직후 실제 작업 수와 표시된 옵션. 전송됐는지 분명하지 않으면 다시 누르지 말고 작업 내역을 먼저 본다. 잠깐 바꾼 기본값은 되돌린다.
3. 공개 범위, 실제 비용, 남은 사용량은 본 것만 보고한다. 오래 보관할 때는 원본 파일과 작업 상세 주소를 남기고 임시 다운로드 주소는 남기지 않는다.

## 4. 비교 시험을 하는 법

같은 시작 그림과 옵션으로 **한 변수만** 바꾸고, 결과마다 작업 번호·실제로 넣은 문장·남은 사용량을 적는다. 한 번의 결과를 법칙으로 단정하지 않는다.

사례(2026-12-15, 가상의 성인 인물이 주방에서 과일 두 개를 든 그림 한 장, SD·Low·Raw·1편씩, 끝 그림 없음):

- A, 경로만 적음: `…The camera eases back and tilts down slightly.`
- B, 끝 화면에 남을 변화까지 적음: `…The camera eases back and tilts down slightly, revealing both elbows as the kitchen light strip rises in the frame.`

두 결과 모두 832×464, 24fps, 125프레임이었다. 화면 오른쪽의 고정 구역에서 가장 밝은 가로줄의 높이를 쟀다(화면 위가 0). A는 248에서 251로, B는 248에서 228로 바뀌었다. 1.25초에 A의 눈은 위를 봤고 B는 과일을 보고 있었다. B도 나중에 시선이 벗어났고 팔꿈치가 온전히 드러나지 않았다. 이것은 한 편씩의 관찰이다. 문장 한 구절이 효과를 보장한다는 증거로 쓰지 않는다. 긴 결과에서 본 변화를 짧게 잘라 쓴 구간에 그대로 돌리지도 않는다.

다음 시험은 카메라 경로, 첫 그림, 연기, 모션 세기 가운데 하나만 바꾼다. 기존 그림이 콘티의 끝 자세라면 더 이른 자세의 그림을 구하는 것이 먼저다.

## 5. 검수와 결과 보고

원본과 편집용으로 잘라 낸 것을 나눈다. 재생해서 본 것과 프레임으로 본 것을 나눠 보고한다. 시작·중간·마지막과, 손이 엇갈리거나 시선이 바뀌는 앞뒤를 본다. 표정, 손가락 수와 닿은 곳, 소품이 둘로 늘지 않았는지, 배경 휨, 빛, 방향, 화면 밖으로 나간 것, 앞뒤 컷과의 연결을 대조한다. 정지 화면이 맞는 것만으로 움직임 합격을 주지 않는다.

결과는 바로 쓸 동작문, 따로 정할 화면 설정, 첫 그림과 목표 프레임, 확인할 지점 순으로 짧게 준다. 실제로 생성했을 때만 원본 경로와 길이, 쓸 구간, 탈락 이유를 더한다. 같은 결함이 되풀이되면 다시 만들기를 멈추고 출발 자세나 컷 설계부터 바꾼다.

## 6. 미드저니 영상을 쓸지 정하기 전에

미드저니 그림의 얼굴과 분위기를 그대로 살리고 싶다고 해서 영상까지 미드저니로 만들어야 하는 것은 아니다. 현장에서는 미드저니 영상이 동작 도중 얼굴이 돌아가거나 원본을 받기 어려웠던 일이 있어, 미드저니 그림을 시작 그림으로 다른 영상 모델에 넣는 길을 함께 견줬다. 어려운 컷 하나를 골라 후보 모델로 짧게 만들어 보고 고르는 방법은 `chany-campaign-video`의 [레퍼런스 대응 제작](../../chany-campaign-video/references/reference-matched-production.md) 문서에 있다.

참고한 실무 자료: [Midjourney Compendium의 카메라 동작 사례](https://www.midjourneycompendium.ch/video/theorie/camera-movement)(사용자 제작 자료, 공식 매개변수와 구별), [Future Tech Pilot의 카메라 제어 강의](https://www.youtube.com/watch?v=0TLvesx0Q68&t=91s)(공개 설명과 챕터만 확인, 전체 시청 근거 아님).
