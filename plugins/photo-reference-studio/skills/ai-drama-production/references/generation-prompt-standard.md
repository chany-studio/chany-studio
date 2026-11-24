# 생성 프롬프트 기준

기준 이미지(키프레임)와 영상 생성 프롬프트를 쓸 때의 기준이다. 프롬프트는 [컷 설계](shot-design-standard.md)를 생성 도구가 읽을 문장으로 옮긴 것이다. 컷 설계가 비어 있으면 프롬프트를 잘 써도 결과가 우연에 맡겨진다. 컷 설계부터 채운다.

이 문서는 작성 수준을 정한다. 모델의 실제 기능·길이·참조 방식·가격은 제출 직전에 연결된 도구의 현재 화면이나 스키마로 확인한다. 아래 예시의 태그 표기(`@인물A` 등)는 설명용이며, 실제 표기는 사용 중인 서비스의 방식을 따른다.

## 1. 공통 원칙

1. **보이는 것만 쓴다.** "긴장한다"가 아니라 "오른손 엄지가 태블릿 모서리를 한 번 민다". "고급스럽다"가 아니라 "무광 월넛 책상, 놋쇠 스탠드, 창으로 들어온 빛이 책상에 긴 사각형을 만든다".
2. **하나의 문장은 하나의 지시.** 카메라·빛·행동을 한 문장에 섞지 않는다.
3. **순서는 고정한다.** 같은 프로젝트의 모든 프롬프트는 같은 블록 순서를 쓴다. 고칠 때 어느 블록을 바꿨는지 추적할 수 있다.
4. **품질 형용사를 쌓지 않는다.** "초고화질, 걸작, 8K, 영화 같은"을 늘려도 빛과 구도가 정해지지 않는다. 그 자리에 광원의 방향과 렌즈 느낌을 쓴다.
5. **참조가 맡은 일은 다시 설명하지 않는다.** 얼굴 참조가 붙어 있으면 얼굴 생김새를 길게 묘사하지 않는다. 묘사와 참조가 어긋나면 얼굴이 바뀐다. 이번 컷에서 달라지는 것(표정, 머리 상태, 의상 상태)만 쓴다.
6. **하지 말 것은 짧게, 대신 할 것을 쓴다.** "카메라를 보지 않는다"보다 "시선은 전경 인물의 얼굴에 둔다"가 잘 지켜진다. 금지문은 실제로 반복된 결함에만 붙인다.
7. **대사는 정본 그대로.** 따옴표 안의 한국어 대사는 대본과 글자 하나까지 같아야 한다. 번역하거나 요약하지 않는다.

## 2. 기준 이미지 프롬프트 — 블록 구성

영상의 첫 프레임이 되거나 인물·공간을 고정하는 이미지다. 아래 9개 블록을 순서대로 쓴다. 한 블록은 1~3문장.

| 블록 | 쓸 내용 | 빠지면 생기는 일 |
|---|---|---|
| 1. 형식 | 실사 사진/영화 스틸, 화면비, 인물 크기 | 일러스트풍, 엉뚱한 비율 |
| 2. 참조 역할 | 각 참조가 맡는 것과 맡지 않는 것 | 참조의 배경·포즈가 딸려 온다 |
| 3. 인물 상태 | 이번 컷의 자세·시선·표정의 정도·손·의상 상태 | 정면 응시, 기본 미소 |
| 4. 공간 | 장소, 전경·중경·배경에 있는 것, 시간대 | 빈 배경, 맥락 없는 스튜디오 |
| 5. 카메라 | 높이, 각도, 거리, 렌즈 느낌, 배경 흐림 정도 | 정면 눈높이 증명사진 구도 |
| 6. 구도 | 인물의 화면 내 위치, 눈높이 위치, 시선 방향 여백 | 한가운데 배치, 자막 자리 없음 |
| 7. 빛 | 주광의 출처·방향·높이·부드러움·색, 명암비, 윤곽광 | 평평한 정면광, 출처 없는 빛 |
| 8. 질감 | 피부·머리카락·옷감·소품 재질의 실제 모습 | 매끈한 플라스틱 피부, 뭉개진 옷감 |
| 9. 유지 | 반드시 지킬 것 2~4개 | 의상·소품이 바뀐다 |

### 질감 블록에 쓸 수 있는 구체적 표현

- **피부:** 볼과 콧등에 미세한 모공과 고르지 않은 붉은기, 이마의 은은한 유분 반사, 화장은 한 듯 안 한 듯. 모든 인물에 주근깨·주름을 넣지 않는다. 인물 크기가 허리 위보다 작으면 모공을 요구하지 않는다.
- **머리카락:** 가르마 근처의 잔머리, 귀 뒤로 넘긴 몇 가닥, 빛을 받은 쪽의 가는 윤기 띠.
- **옷감:** 울 재킷의 보풀 없는 결과 어깨 봉제선, 실크 블라우스가 접힌 자리의 부드러운 반사, 면 셔츠 팔꿈치의 주름.
- **소품:** 종이 박스 날개의 접힌 자국, 유리컵의 물방울, 화면이 켜진 태블릿의 약한 반사.
- **공간:** 책상 위 사용 흔적(펜, 포스트잇, 반쯤 마신 커피), 창틀의 빛 번짐, 바닥에 떨어진 창살 그림자.

### 예시 — 컷 설계에서 옮긴 기준 이미지

[컷 설계 기준 8절](shot-design-standard.md)의 가상 컷 `EP03_SC02_SH05`를 옮긴 것이다. 설명용 가상 예시이며 생성 결과가 아니다.

```text
[형식] Photorealistic film still, vertical 9:16, medium close-up of one woman, over-the-shoulder framing.

[참조 역할] @인물A sheet: face, hair and build only — ignore its pose and background.
@의상A_v2: jacket and blouse only, jacket buttoned. @공간_창고사무실: room layout, shelf and window positions, materials.

[인물 상태] She holds a tablet against her chest with both hands and looks down at an open
cardboard box in front of her. Lips closed, brows slightly drawn, no smile. Weight on both feet.

[공간] Small stockroom office in late afternoon. Foreground left: the out-of-focus shoulder and
back of the head of a second person in a light grey jacket. Midground: the woman and the open box
on a table. Background: metal shelves with stacked boxes and a window.

[카메라] Camera behind the foreground person's right shoulder, about 10 cm above the woman's eye
level, 35 degrees off her front. Compressed 85mm look; background softly blurred but box shapes
on the shelves still readable.

[구도] Her eyes sit about 35% down from the top of the frame, slightly right of center.
Foreground shoulder fills the left quarter. Lower third kept clear of faces and hands.

[빛] Key light is the window: from her upper left (10 o'clock, about 40 degrees high), large and
soft, neutral-warm daylight around 5000K. Gentle shadow side, roughly 3:1 contrast. A warm desk
lamp on the back shelf draws a thin rim on the left edge of her hair. One small window highlight
in each eye.

[질감] Natural skin with fine texture on cheeks and nose and a faint sheen on the forehead.
A few loose strands near the parting. Wool jacket weave visible at the shoulder seam.
Creased flaps on the cardboard box.

[유지] Jacket buttoned. Tablet in both hands. She is not looking at the camera. No text or logos.
```

## 3. 영상 프롬프트 — 블록 구성

| 블록 | 쓸 내용 |
|---|---|
| 1. 설정 메모(프롬프트 밖) | 모델, 길이, 화면비, 해상도, 음성 유무, 참조 슬롯 — 도구에서 확인한 값 |
| 2. 참조 역할 | 각 참조가 맡는 것·맡지 않는 것·적용 구간 |
| 3. 장면 한 줄 | 이 블록에서 일어나는 변화 한 문장 |
| 4. 시작 상태 | 첫 프레임의 인물 위치·자세·시선·손, 공간, 카메라 구도 |
| 5. 시간 순서 | 행동·대사·반응을 순서대로. 길거나 박자가 중요하면 시간 범위를 붙인다 |
| 6. 카메라 | 컷별 크기, 움직임의 종류·방향·속도·끝 구도, 컷 전환 방식 |
| 7. 연기 | 인물별 얻으려는 것, 판단이 바뀌는 원인, 듣는 동안 하는 일 |
| 8. 빛·색 | 주광의 출처와 방향, 명암, 색조. 기준 이미지와 같게 |
| 9. 소리 | 대사 언어와 말투, 공간음, 효과음 시점, 음악 유무 |
| 10. 끝 상태 | 마지막 프레임의 자세·시선·소품 — 다음 블록의 시작 상태 |
| 11. 유지 | 지킬 것 3~5개 |

### 움직임을 쓰는 법

동작은 다섯 마디로 쓴다: **시작 자세 → 움직이는 부위 → 방향과 속도 → 닿는 곳·반응 → 끝 자세**.

- 나쁜 예: "그녀가 박스를 연다."
- 좋은 예: "두 손이 박스 양쪽 날개의 가운데를 잡는다. 동시에 바깥으로 젖힌다. 1초쯤 걸린다. 날개가 탁자에 닿으며 멈추고, 두 손은 날개 위에 그대로 놓인다."

카메라 움직임은 네 마디로 쓴다: **종류 → 방향 → 속도 → 끝 구도**.

- 나쁜 예: "카메라가 다가간다."
- 좋은 예: "고정된 가슴 위 구도에서 시작해 2.5초 동안 천천히 밀고 들어가 어깨선 위 얼굴 구도에서 멈춘다. 흔들림 없음."

### 표정의 정도를 쓰는 법

"놀라지 않는다", "과장하지 않는다", "자연스럽게"는 잘 지켜지지 않는다. 시험 생성에서 절제된 판단의 순간이 눈을 크게 뜨고 입을 벌린 놀람으로 나온 사례가 있었다. 감정 이름이나 금지문 대신 얼굴 부위별 상태와 변화의 크기를 쓴다.

| 부위 | 절제된 변화의 예 | 피할 표현 |
|---|---|---|
| 눈 | 평소 크기 그대로. 눈꺼풀이 한 번 느리게 깜빡인다 | 놀란다, 눈이 커진다 |
| 눈썹 | 움직이지 않는다. 또는 미간이 아주 조금 모인다 | 찡그린다, 당황한다 |
| 입 | 다문 채로 있다가 2~3mm만 열렸다 닫힌다. 이가 보이지 않는다 | 입을 벌린다, 숨을 들이쉰다 |
| 고개 | 움직이지 않는다. 시선만 옮긴다 | 고개를 든다, 끄덕인다 |
| 숨·어깨 | 어깨가 한 번 작게 내려간다 | 한숨을 쉰다 |

- 변화는 한 부위에서 한 번만 일어나게 쓴다. 여러 부위를 동시에 움직이면 과장으로 읽힌다.
- 변화의 크기를 말로 고정한다: "아주 조금", "한 번", "2~3mm", "0.5초에 걸쳐".
- 변화가 없는 부위도 "그대로"라고 적는다. 적지 않은 부위는 모델이 채운다.
- 글로 두 번 고쳐도 과장되면 문장을 더 보태지 않는다. 승인된 연기 참조 영상이나 원하는 표정의 기준 이미지를 붙이는 쪽으로 바꾸고, 그것도 없으면 얼굴이 작게 보이는 크기의 컷으로 바꾼다.

### 대사를 쓰는 법

```text
B (off-screen, standing behind camera-left, flat and quiet, to A): “이게 다예요?”
A hears it, eyes still on the box. After the line ends she looks up at B.
A (on-screen, low voice, slower than B, after a half-second pause): “…어제 들어온 건 이게 전부예요.”
```

화자, 화면 안/밖, 위치, 말투, 누구에게 하는 말인지, 따옴표 안의 정확한 대사, 듣는 사람의 반응 순서로 쓴다. 대사 음절 수 ÷ 낭독 속도가 그 구간에 들어가는지 계산한 뒤 넣는다. 들어가지 않으면 블록을 나눈다.

### 예시 — 두 컷이 든 대화 블록

같은 가상 장면이다. 설명용이며 생성 결과가 아니다.

```text
[설정 메모 — 도구에서 확인] 길이 8초 / 9:16 / 음성 포함 / 참조: 인물 2, 의상 1, 공간 1, 시작 프레임 1

[참조 역할] @인물A, @인물B: face and build. @의상A_v2: A's jacket and blouse.
@공간_창고사무실: layout, shelves, window. Start frame: the approved still for SH04.
References control appearance only; all action follows the text below.

[장면 한 줄] B opens the box, finds it nearly empty, and A decides to tell the truth.

[시작 상태] Stockroom office, late afternoon. B (grey jacket) stands at the table, camera-left,
both hands on the closed flaps of a cardboard box. A stands opposite, camera-right, tablet held
against her chest with both hands, watching B's hands. Waist-up two-shot, camera at chest height,
static.

[시간 순서]
0–2s    B folds both flaps outward in one motion and looks into the box. The box holds only three
        small product cartons. B's shoulders stop moving.
2–3.2s  B, still looking into the box, flat and quiet: “이게 다예요?”   (5 syllables)
3.2–5s  Cut to A, medium close-up over B's right shoulder. A's eyes rise from the box to B's face.
        Her eyes stay their normal size and her brows do not move. Her lips part two or three
        millimeters, then close; no teeth show. Her head stays still. Her right thumb pushes once
        along the tablet's edge.
5–8s    A, low and a little slower: “…어제 들어온 건 이게 전부예요.”   (12 syllables, about 2.5s)
        B does not answer.

[카메라] Shot 1 (0–3.2s): static waist-up two-shot, both faces visible in three-quarter view.
Shot 2 (3.2–8s): hard cut to over-the-shoulder medium close-up of A, compressed look; slow push-in
from chest framing to shoulder framing by 8s. Of B only the right shoulder and the back of the
head are in frame, out of focus; B's face is not visible. Camera stays on the same side of the two characters
in both shots: B is always screen-left, A always screen-right.

[연기] B wants a straight answer and has already seen the box. A wants time to speak first;
when B asks, she drops the excuse she was preparing. While B speaks, A is deciding, not waiting.
Neither character smiles.

[빛·색] Soft window daylight from A's upper left (screen-left in shot 2), neutral-warm; gentle
3:1 contrast on faces; warm desk lamp on the back shelf as a small rim on A's hair. Natural skin
tones, no heavy grade.

[소리] Korean dialogue only, exactly as written, conversational pace. Quiet air-conditioning hum.
Cardboard flaps hitting the table at about 1s. No music. No subtitles or on-screen text.

[끝 상태] A looks at B, tablet still against her chest, mouth closed after the line. B's hands
rest on the box flaps.

[유지] Same faces and clothes throughout. Tablet stays held against A's chest with both hands. Three cartons in the box.
Screen sides do not swap. No extra people.
```

## 4. 결함에서 프롬프트 수정으로

재생성 전에 결함이 어느 블록의 문제인지 정하고 그 블록만 고친다. 한 번에 한 블록.

| 관찰한 결함 | 고칠 블록 | 수정 방향 |
|---|---|---|
| 인물이 카메라를 본다 | 시작 상태·연기 | 시선의 대상을 화면 속 사물·인물로 명시 |
| 내내 웃는다 | 연기·유지 | 표정의 정도를 쓰고(입을 다문 채, 미간이 약간 모임) 장면에 웃음이 없다고 한 줄 |
| 얼굴이 다른 사람이 된다 | 참조 역할 | 얼굴 묘사 문장을 지우고 참조에 맡긴다. 동시에 바꾸는 요소를 줄인다 |
| 좌우가 바뀐다 | 카메라·유지 | 컷마다 누가 화면 왼쪽인지 적고 전환 지점에서 다시 적는다 |
| 대사가 빨라지거나 잘린다 | 시간 순서 | 음절 수를 다시 계산해 블록을 나눈다. 대사를 줄이지 않는다 |
| 반응이 대사보다 먼저 나온다 | 시간 순서 | "대사가 끝난 뒤"를 원인과 함께 적는다 |
| 손에 든 물건이 사라진다 | 시작·끝 상태·유지 | 어느 손인지, 끝 상태에서도 들고 있음을 적는다. 반복되면 손이 안 보이는 크기로 바꾼다 |
| 물건을 드는 방식이 다르다 | 시작 상태·유지 | 드는 방식(가슴에 붙여 안음, 한 손으로 옆구리에 낌)을 시작 상태와 유지 블록 두 곳에 같은 말로 적는다 |
| 표정이 과장된다 | 연기·시간 순서 | 감정 이름과 금지문을 지우고 부위별 상태와 변화의 크기로 바꾼다. 두 번 반복되면 연기 참조나 기준 이미지를 붙인다 |
| 어깨 너머 컷에 앞사람 얼굴이 들어온다 | 카메라 | 앞사람은 어깨와 뒤통수만, 얼굴은 보이지 않고 초점 밖이라고 적는다 |
| 빛이 컷마다 다르다 | 빛·색 | 광원의 공간상 위치를 한 문장으로 고정하고 모든 블록에 같은 문장을 쓴다 |
| 움직임이 과장된다 | 시간 순서 | 속도와 범위를 적는다(한 번, 천천히, 손목만) |
| 배경이 엉뚱하다 | 참조 역할·시작 상태 | 공간 참조가 구조를 맡는다고 적고 전경·중경·배경을 다시 쓴다 |
| 원치 않는 컷 전환 | 카메라 | "한 컷, 전환 없음"을 쓰거나 전환 지점을 시간으로 지정 |
| 원치 않는 음악·자막 | 소리 | 허용하는 소리 층을 나열하고 나머지는 없다고 쓴다 |

같은 결함이 두 번 반복되면 문장을 더 보태지 않는다. 컷 설계로 돌아가 구도를 바꾸거나 블록을 나눈다.

## 5. 제출 전 점검

기준 이미지와 영상 프롬프트 모두 해당한다.

| 항목 | 통과 기준 |
|---|---|
| 블록 | 필요한 블록이 순서대로 있고 빈 블록이 없다 |
| 시선 | 모든 인물의 시선 대상이 적혀 있다 |
| 손 | 화면에 보이는 손마다 무엇을 하는지 적혀 있다 |
| 소품 | 든 물건마다 드는 방식이 시작 상태와 유지 블록 두 곳에 같은 말로 적혀 있다 |
| 표정 | 감정 이름만 있는 문장이 없다. 변하는 부위·크기·횟수와 변하지 않는 부위가 적혀 있다 |
| 어깨 너머 | 앞사람이 어디까지 보이는지(어깨와 뒤통수만, 얼굴 없음, 초점 밖)가 적혀 있다 |
| 빛 | 주광의 출처·방향·성질이 있고 같은 장면의 다른 프롬프트와 문장이 같다 |
| 카메라 | 크기·높이·각도·움직임(또는 고정)이 있다 |
| 좌우 | 두 사람 이상이면 화면 좌우가 적혀 있다 |
| 대사 | 정본과 글자가 같고, 음절 수가 구간 길이에 들어간다 |
| 시작·끝 | 시작 상태가 앞 블록의 끝 상태와 같다 |
| 참조 | 이름만 있고 실제로 붙지 않은 참조가 없다. 참조마다 역할이 있다 |
| 형용사 | "아름다운, 영화 같은, 고급스러운"만 있고 구체 묘사가 없는 문장이 없다 |
| 길이 | 지정한 행동이 그 시간 안에 실제로 가능하다(소리 내어 읽고 몸으로 해 본다) |

이 점검은 프롬프트의 완성도만 본다. 결과물의 합격은 실제 재생과 [품질 판정](quality-gates.md)으로 따로 판단한다. 유료 생성은 이 점검을 통과했다는 이유로 시작하지 않는다. 승인 범위와 비용 확인은 기존 절차를 따른다.
