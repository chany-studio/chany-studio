# 지시문 뼈대

참조 그림을 여러 장 넣고 한 번에 여러 컷을 만드는 지시문의 블록 순서다. 한 컷만 만들 때도 같은 순서를 쓰고 6번 블록의 컷이 하나가 될 뿐이다. `[ ]` 안을 바꿔 쓴다.

예시는 설명을 위해 새로 쓴 가상의 장면이며 생성 결과가 아니다. 시각과 렌즈 숫자는 출발값이고, 모델이 그대로 지킨다는 보장은 없다.

뼈대와 예시는 참조를 이름으로 부를 수 있는 도구를 기준으로 썼다. 올린 순서로만 부르는 도구에서는 참조 블록에서 `Image reference 3 (char_clerk)`처럼 번호와 이름을 한 번 짝지어 주고, 그 뒤 본문의 이름 자리에는 `Image reference 3`을 쓴다.

차례: 1 뼈대 · 2 블록마다 쓰는 문장 꼴 · 3 예시(여러 컷을 한 번에) · 4 한 컷만 만들 때

## 1. 뼈대

```text
[길이]-second vertical 9:16 clip, [톤 한 구절], [컷 수] shots with cuts at [컷이 바뀌는 시각들]. [장면 한 줄 요약].
Opens mid-situation: [앞 장면의 끝 상태. 어느 상태 프레임에서 가져오는지].   ← 첫 장면이면 뺀다

REFERENCES
Upload order: Image reference 1 = [이름], Image reference 2 = [이름], …
[이름] — [무엇인지]. Use [가져올 것] only; ignore [가져오지 않을 것].
…

LOOK
Match colour, exposure and texture to [장소 참조 이름].

CHARACTERS
ACTING TONE — [연기의 톤. 하지 말 것 한두 개].
[인물 라벨], as on [인물 시트 이름] — [이 장면에서의 역할, 지금 옷과 머리의 상태].
[인물 라벨], as on [인물 시트 이름] — […].
Right now [두 사람이 각자 하려는 일 한 문장].

WHAT IS BEHIND EACH OF THEM
Behind [인물 라벨]: [뒤에 보이는 것], as in [장소 참조 이름].
Behind [인물 라벨]: […], as in [장소 참조 이름].

SHOTS
[시작]–[끝]s — [첫 컷이면 THE FIRST FRAME OF THE CLIP IS THIS SHOT / 아니면 HARD CUT].
[화면 크기] of [인물 라벨], [렌즈 느낌], [고정 또는 움직임 하나].
Frame from [위쪽 끝] down to [아래쪽 끝]; [인물이 화면 왼쪽/오른쪽 어디에 있고 어느 쪽을 보는지]; [다른 인물은 화면 안/밖 어디에].
[행동과 대사를 순서대로. 대사는 시각과 함께 따옴표 안에].
…

SOUND
No music of any kind.
[효과음과 시각].
Voices: [목소리의 거리와 느낌, 인물별 한 구절].
Lines, each spoken exactly once, in full, and nothing else:
[시작]–[끝]s [인물 라벨] "[대사]"
…
Nobody speaks [before / after 시각]. No added words, grunts, interjections, laughter or humming.

KEEP CONSISTENT
- [지킬 것]
- [지킬 것]
- Targeted negatives: [이 장면에서 틀리기 쉬운 것만].
```

## 2. 블록마다 쓰는 문장 꼴

**개요.** 한 문장에 길이, 화면비, 톤, 컷 수, 컷 시각을 담는다. 이어지는 장면이면 둘째 문장에서 "어느 상태에서 시작하는지"를 상태 프레임의 이름으로 짚는다. 첫 화면이 앞 장면의 끝과 이어지지 않으면 편집에서 튄다.

**참조.** 참조 한 장에 한 줄. "쓴다"와 "안 쓴다"를 같은 줄에 적는다.

- 장소: `Use its geometry, colours, light and textures only; not its camera angle; ignore any people.`
- 인물 시트: `Take the face from the close-up panel only. The front and back panels are for build and clothes only. Ignore the grey backdrop and studio light.`
- 소품: `Shape, material and wear only; ignore its background.`
- 상태 프레임: `State and light only: [자세, 손에 든 것, 머리 상태]. Do not carry over the expression or the pose after [시각].`
- 배치도: `Positions only: where the [가구], the [문] and each person are. Never render it as a line drawing; keep the photographed look.`

**화면의 느낌.** 한 줄이면 된다. 색과 노출의 기준을 장소 사진 하나로 정해 컷마다 색이 달라지는 것을 막는다.

**인물.** 인물 라벨은 짧고 서로 헷갈리지 않게 붙인다(`THE CLERK`, `THE GIRL`). 얼굴 생김새는 길게 묘사하지 않는다. 시트가 맡은 일을 글로 다시 쓰면 둘이 어긋날 때 얼굴이 바뀐다. 이 장면에서 달라진 것(젖은 머리, 벗은 재킷)만 쓴다. 연기의 내용은 [연기 지시 블록](acting-direction-block.md)으로 쓴 것을 여기와 컷 블록에 넣는다.

**인물 뒤에 보이는 것.** 서로 마주 보는 두 사람은 뒤 배경이 다르다. 적지 않으면 두 사람 뒤에 같은 벽이 나온다.

**컷.** 컷 머리에 시간 범위와 컷의 종류를 적고, 그 아래 화면 크기·렌즈 느낌·움직임을 한 문장에, 구도를 한 문장에, 행동과 대사를 순서대로 적는다. 한 컷에 카메라 움직임은 하나다. 행동을 0.1초 단위로 잘게 쪼개 얼굴 부위까지 지정하면 연기가 기계처럼 된다. 시각은 **컷이 바뀌는 때와 대사가 나오는 때**에만 쓴다.

**소리.** 대사 목록은 컷 블록에 이미 있어도 여기에 한 번 더 적는다. 한 줄에 시작–끝 시각, 인물 라벨, 대사. 대사 창의 길이는 음절 수 ÷ 6초보다 짧지 않게 잡고, 쉼표와 말줄임마다 0.3~0.5초를 더한다.

**유지할 것.** 보통 서너 줄이고 장면에 필요하면 더 적는다. 인물의 화면 좌우와 시선을 정했으면 여기에 한 번 더 적는다(`In every shot THE CLERK is on the left of frame and looks to frame right.`). 자주 필요한 것:

- `Only one of each person in any frame; no duplicates.`
- `Only the person whose line it is moves their mouth.`
- `The frame does not shake or drift.`
- `No distorted faces: no snarl, no bared gums, no wide-open mouth.`
- `Targeted negatives: no readable text, letters or logos; no subtitles; no other people.`

글자가 있어야 하는 소품이 있으면 예외로 적는다(`except the word on the sleep mask`).

## 3. 예시: 여러 컷을 한 번에

장면: 작은 꽃집. 점원이 포장을 하고 있는데 단골 아이가 뛰어 들어와 엄마 생일 꽃을 찾는다. 앞 장면은 점원이 리본을 자르는 데서 끝났다.

참조 일곱 장: 가게 안쪽을 본 사진, 가게 문 쪽을 본 사진, 점원 시트, 아이 시트, 리본 가위, 앞 장면 끝의 점원 프레임, 가게 배치도.

```text
8-second vertical 9:16 clip, warm everyday drama, 3 shots with hard cuts at 2.0s and 4.8s. A girl runs into a flower shop and asks the clerk for flowers for her mother.
Opens mid-situation: the clerk is at the counter exactly as in state_s03end_clerk, scissors in her right hand, a half-wrapped bouquet in front of her.

REFERENCES
Upload order: Image reference 1 = loc_shop_in, Image reference 2 = loc_shop_door, Image reference 3 = char_clerk, Image reference 4 = char_girl, Image reference 5 = prop_scissors, Image reference 6 = state_s03end_clerk, Image reference 7 = map_shop.
loc_shop_in — the shop seen from the door toward the counter. Use its geometry, colours, light and textures only; not its camera angle; ignore any people.
loc_shop_door — the same shop seen from the counter toward the glass door. Same limits.
char_clerk — character sheet. Take the face from the close-up panel only; the front and back panels are for build, apron and clothes only. Ignore the grey backdrop and studio light.
char_girl — character sheet. Face from the close-up panel only; front and back panels for build, school uniform and backpack only. Ignore the backdrop.
prop_scissors — ribbon scissors. Shape and material only; ignore its background.
state_s03end_clerk — last frame of the previous scene. State and light only: where she stands, scissors in her right hand, the bouquet on the counter. The first shot keeps the same camera side. Do not carry over her expression; her face comes from char_clerk.
map_shop — overhead layout. Positions only: counter, door, flower buckets and the two people. Never render it as a line drawing; keep the photographed look.

LOOK
Match colour, exposure and texture to loc_shop_in.

CHARACTERS
ACTING TONE — small and real, like people who see each other every week. No mugging, nobody looks at the camera.
THE CLERK, as on char_clerk — behind the counter, apron on, hair tied back.
THE GIRL, as on char_girl — out of breath from running, backpack on both shoulders.
Right now the clerk wants to finish the bouquet before closing, and the girl wants flowers before her mother gets home.

WHAT IS BEHIND EACH OF THEM
Behind THE CLERK: the shelf of vases and the back wall, as in loc_shop_in.
Behind THE GIRL: the glass door and the street, as in loc_shop_door.

SHOTS
0.0–2.0s — THE FIRST FRAME OF THE CLIP IS THIS SHOT.
Waist-up shot of THE CLERK, 50mm look, static.
Frame from just above her head down to the counter top; she stands left of centre and looks to frame right; THE GIRL is off-screen to the right.
She snips the ribbon and looks up toward the right as the door bell rings at 0.8s. Her eyebrows lift and she lowers the scissors.

2.0–4.8s — HARD CUT.
Chest-up shot of THE GIRL, 85mm look, static.
Frame from the top of her head down to her backpack straps; she stands right of centre and looks to frame left; THE CLERK is off-screen to the left.
She stops just inside the door, catches her breath, and from 2.4s to 4.4s says, fast and a little breathless: "언니, 엄마 생일 꽃 있어요?"

4.8–8.0s — HARD CUT.
Waist-up shot of THE CLERK, same framing as the first shot.
She sets the scissors down on the counter as she says, from 5.2s to 6.6s, warmly: "방금 들어온 거 있어."
After the line she tilts her head toward the buckets on her right and keeps smiling.

SOUND
No music of any kind.
0.8s a small door bell. 2.0–2.3s quick footsteps stopping.
Voices: close and dry, no echo. THE GIRL is a bright child's voice; THE CLERK is a calm young woman's voice.
Lines, each spoken exactly once, in full, and nothing else:
2.4–4.4s THE GIRL "언니, 엄마 생일 꽃 있어요?"
5.2–6.6s THE CLERK "방금 들어온 거 있어."
Nobody speaks before 2.4s. No added words, grunts, interjections, laughter or humming.

KEEP CONSISTENT
- In every shot THE CLERK is on the left of frame looking right, and THE GIRL on the right looking left.
- Only one of each person in any frame; no duplicates.
- Only the person whose line it is moves their mouth.
- The scissors stay in the clerk's right hand until she sets them down at about 5.2s.
- Targeted negatives: no readable text, letters or logos; no subtitles; no other people.
```

대사 길이 확인: "언니, 엄마 생일 꽃 있어요?" 10음절 → 1.7초, 쉼표 0.3초 → 창 2.0초(2.4–4.4초). 말이 끝나고 컷까지 0.4초. "방금 들어온 거 있어." 8음절 → 1.3초 → 창 1.4초(5.2–6.6초), 말 뒤 여운 1.4초. 이런 계산을 지시문을 보내기 전에 한다.

## 4. 한 컷만 만들 때

같은 뼈대에서 다음만 바꾼다.

- 개요의 컷 수와 컷 시각을 빼고 `one continuous shot`이라고 쓴다.
- 컷 블록에 한 컷만 둔다. 시작 그림을 따로 넣는 도구라면 `The start image is the first frame`이라고 쓰고, 구도 문장은 시작 그림과 어긋나지 않게 짧게 둔다.
- 화면에 나오지 않는 인물의 시트는 넣지 않는다. 어깨 너머로 일부만 걸리는 인물은 "얼굴은 보이지 않는다"고 적고 옷과 머리 색만 맞춘다.
- 대사 목록은 한 줄이어도 소리 블록에 적는다.
