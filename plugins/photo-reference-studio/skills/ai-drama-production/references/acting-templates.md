# 연기 지시 틀과 예시

`[ ]` 안만 바꿔 쓴다. 이 틀은 영상 지시문의 연기 부분이다. 화면·카메라·참조 설명은 따로 있다. 지시문의 블록 순서가 정해져 있으면 연기·대사 자리에, 없으면 맨 끝에 넣는다.

틀의 칸은 다 채워야 하는 것이 아니다. 대사가 길어 칸이 모자라면 상황 → 대사 앞 반응 → 대사 → 여운만 남긴다. 틀에서는 she라고 썼지만 실제 지시문에서는 화면에서 구별되는 겉모습으로 부른다(the woman behind the counter).

예시는 설명을 위해 새로 쓴 가상의 장면이며 생성 결과가 아니다.

## 틀 가: 초 단위 칸

```text
[방금 무슨 일이 있었는지]. [상대가 누구이고 화면의 어디에 있는지]. [원하는 것 / 숨기는 것].

A restrained, natural performance, like a real person who does not know a camera is there. Small expressions, nothing exaggerated. Emotional intensity [2] → [5] → [7].

0-[a]s: [시작 표정과 시선]. [깜빡임 또는 숨 하나] (intensity [2]).
[a]-[b]s: [눈이 먼저 반응]. [작게 새어 나오는 것] (intensity [5]).
[b]-[c]s: [말하면서 하는 손동작] as she says, [말투 또는 비유], in natural everyday Korean (intensity [7]): "[대사]"
[c]-[N]s: after the line, [여운: 표정을 유지 / 상대를 살핌 / 하던 일로 돌아감 / 대사 뒤에 일어난 일에 대한 반응]. Her mouth stays closed.

Small natural head movements and breathing throughout.
```

## 틀 나: 순서 칸

프로젝트에 초 단위 표정 지시를 피하라는 규칙이 있을 때 쓴다. 내용은 틀 가와 같고 초만 뺀다.

```text
What is going on: [방금 무슨 일이 있었는지]. [상대가 누구이고 어디에 있는지]. [원하는 것 / 숨기는 것].

A restrained, natural performance, like a real person who does not know a camera is there. Small expressions, nothing exaggerated. [She starts calm and the feeling grows only as far as her face / her voice and body. 변화가 거의 없는 인물이면: She stays level the whole time; the only change is in her eyes.]

First: [시작 표정과 시선]. [깜빡임 또는 숨 하나].
Then: [무엇을 듣거나 보고] [눈이 먼저 반응]. [작게 새어 나오는 것].
Then: [말하면서 하는 손동작] as she says, [말투 또는 비유], in natural everyday Korean: "[대사]"
The line is finished by about [대사 앞 반응 시간 + 말하는 시간] seconds.
After the line: [여운, 또는 대사 뒤에 일어난 일과 그 반응]. Her mouth stays closed.

Small natural head movements and breathing throughout.
```

## 길이 계산

1. 대사 글자 수를 센다(띄어쓰기와 문장부호는 빼고).
2. 6으로 나눈다. 말하는 시간이다.
3. 문장 사이, 쉼표, 말줄임마다 0.3~0.5초를 더한다.
4. 대사 앞 반응 약 1초, 대사 뒤 여운 1초 이상을 더한다. 대사 뒤에 반응할 일이 더 있으면 하나에 1~1.5초씩 더한다.
5. 모델이 받는 길이로 올림한다. 받는 길이는 생성 도구에서 확인한다.
6. 사용자가 길이를 이미 정했으면 그 길이에 들어가는지만 확인한다.

예: "어? 언제 왔어?" 5글자 → 말하는 시간 약 0.8초, 물음표 뒤 쉼 0.4초 → 앞 반응 1.2초 + 대사 1.2초 + 뒤 여운 1초 = 약 3.4초 → 4초 또는 5초 컷.

## 예시 1: 대사 한 줄 (초 단위 칸)

장면: 카페. 여자가 커피를 보고 있는데 친구가 예고 없이 나타난다.

```text
She has been waiting alone and did not expect anyone yet. Her friend has just walked up and stands off-screen, just to the right of the camera. She is glad but does not want to look like she was watching the door.

A restrained, natural performance, like a real person who does not know a camera is there. Small expressions, nothing exaggerated. Emotional intensity 2 → 4 → 6.

0-1.2s: she looks down at her coffee, stirring slowly. She looks up toward the right of the lens and blinks twice (intensity 2).
1.2-1.8s: she recognises her friend and is caught off guard for a moment; gladness shows before she can hide it (intensity 4).
1.8-3.4s: she sets the spoon down on the saucer as she says, warmly, like greeting someone she has missed, in natural everyday Korean (intensity 6): "어? 언제 왔어?"
3.4-4.5s: after the line the smile stays and she tilts her head, waiting for the answer. Her mouth stays closed.

Small natural head movements and breathing throughout.
```

## 예시 2: 감정을 누르는 장면 (순서 칸)

장면: 사무실. 남자가 휴대전화로 결과 통보를 읽는다. 옆자리 동료가 화면 밖 왼쪽에서 지켜본다.

```text
What is going on: he has just opened the message he has been waiting for all week, and it is a rejection. A colleague sits just off-screen to the left and is watching him. He does not want the colleague to see that it hurts.

A restrained, natural performance, like a real person who does not know a camera is there. Small expressions, nothing exaggerated. He starts calm and the feeling never goes past his face.

First: he reads the phone in his right hand with a neutral face. His thumb stops moving.
Then: his blinking stops for a moment, his jaw tightens and he lets a slow breath out through his nose.
Then: he turns the phone face down on the desk as he says, lightly, like it is nothing, in natural everyday Korean: "뭐, 예상했어."
The line is finished by about 4 seconds.
After the line: he glances toward the colleague for a second, gives a small closed-mouth smile that does not reach his eyes, and looks back at his monitor.

Small natural head movements and breathing throughout.
```

말("예상했어")과 몸(턱, 숨, 눈까지 가지 않는 미소)이 어긋나게 한 것이 핵심이다.

## 예시 3: 두 사람이 주고받는 장면 (순서 칸)

장면: 주방. 누나가 냉장고 앞에, 동생이 식탁에 앉아 있다. 누나의 푸딩이 없어졌다.

```text
What is going on: the older sister has just found the empty pudding cup in the fridge. Her younger brother at the table ate it an hour ago and is hoping she will not ask. She already knows.

A restrained, natural performance. Small expressions, nothing exaggerated. It is a quick, natural exchange at normal speaking speed. Each reply begins the moment the other person finishes, with no gap. Only one person speaks at a time; the listener keeps their lips closed and reacts with small glances.

First: the woman at the fridge holds up the empty cup and looks at the young man at the table. He keeps his eyes on his phone a little too carefully.
Then: she says, flat and patient, like asking a question she knows the answer to, in natural everyday Korean: "이거 누가 먹었어?"
Then: he scratches the back of his neck without looking up as he answers, light and a little too fast: "모르는데?"
After the lines: she does not move. He finally glances up at her, and his eyes drop back to the phone. Both mouths stay closed.

Small natural head movements and breathing throughout.
```

## 예시 4: 고치기 전과 후

고치기 전:

```text
She is very surprised and extremely happy. She says excitedly: "진짜? 합격이야?"
```

진단: 감정 이름만 있다(요령 2). 키우는 부사가 둘이다(요령 8). 감정이 놀람과 기쁨 둘인데 순서가 없다(요령 4). 대사 앞 반응과 뒤 여운이 없다(요령 5). 누구에게 말하는지, 어디를 보는지 없다(요령 1, 7). 손이 할 일이 없다(요령 10).

고친 뒤:

```text
She has been refreshing the results page all morning. Her mother has just called out the news from the next room and now stands off-screen to the left of the camera. She is afraid to believe it.

A restrained, natural performance. Small expressions, nothing exaggerated. Emotional intensity 2 → 5 → 8.

0-1s: she sits at her laptop with her shoulders tight. She turns her head toward the left of the lens and stops blinking (intensity 2).
1-2s: the news lands; she cannot quite believe it and draws a quick breath (intensity 5).
2-3.6s: she half rises from the chair, one hand on the desk, as she says, quietly at first and rising at the end, in natural everyday Korean (intensity 7): "진짜? 합격이야?"
3.6-5s: after the line her hand comes up to her mouth and her eyes shine as she keeps looking at her mother (intensity 8). Her mouth stays closed behind her hand.

Small natural head movements and breathing throughout.
```
