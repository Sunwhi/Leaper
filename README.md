# Leaper — 물리 기반 사족 캐릭터 (MuJoCo)

ARC Raiders의 사족 로봇 Leaper를 참고해 직접 설계한 MuJoCo 모델입니다.
강화학습으로 보행을 학습시킨 뒤 Unreal Engine으로 옮기는 것이 목표이며, 현재는 **몸 설계 단계(Phase 0)** 입니다.

![Leaper 서 있는 모습](media/leaper_standing.png)

## 설계

| 항목 | 값 | 이유 |
|---|---|---|
| 다리 | 4개 × 3관절 (yaw, pitch, knee) | Ant(다리당 2관절)보다 다양한 동작이 가능하고, 실제 사족 로봇의 표준 구성 |
| 구동기 | position 액추에이터 (PD, kp 2000 / kv 200, ±400 Nm) | 정책이 토크 대신 목표 각도를 출력하게 하기 위함. 이후 레퍼런스 애니메이션(관절 각도)·Unreal Physics Constraint와 같은 형식 |
| 질량 | 몸통 95 kg, 다리 11.7 kg × 4, 전체 141.8 kg | 민첩하기보다 묵직하게 움직이는 캐릭터를 의도 |
| 형상 | 캡슐·구 프리미티브 | 몸 비율과 물리가 확정되기 전까지 단순하게 유지 |

## 검증

[`scripts/printmass.py`](scripts/printmass.py): 4초간 시뮬레이션해 자세를 안정시킨 뒤, 질량과 발별 접촉력을 출력합니다.

```
몸통         : 95.00 kg
다리 하나    : 11.70 kg
전체         : 141.80 kg

FL 발 접촉력 : 347.8 N
FR 발 접촉력 : 347.8 N
RL 발 접촉력 : 347.8 N
RR 발 접촉력 : 347.8 N
몸무게 / 4   : 347.8 N
```

네 발이 체중을 정확히 균등하게 나눠 지탱하므로, 무게중심이 몸 중앙에 있고 PD 게인이 체중을 버티기에 충분합니다.

## Phase 0 완료 기준

- [x] 정지 상태에서 다리가 접히지 않고 스스로 서 있다
- [ ] 관절이 자기 몸을 관통하지 않는다
- [ ] 어설프게나마 앞으로 간다 (학습 필요)
- [ ] 원하는 실루엣이 나온다

## 실행

```bash
pip install mujoco
python -m mujoco.viewer --mjcf models/leaper.xml   # 뷰어
python scripts/printmass.py                        # 질량·접촉력 확인
```

## 다음 단계

1. PD 목표 각도를 행동으로 쓰는 보행 학습 (평지, 전진 보상)
2. 목표 지점 추종 → 완만한 험지
3. Unreal Engine 이식 (ONNX → NNE)
4. 레퍼런스 애니메이션을 직접 제작해 적대적 모방 학습(AMP)으로 걸음걸이 스타일 개선

이전 단계인 Ant 보상 설계 실험은 [FirstAnt](https://github.com/Sunwhi/FirstAnt)에 정리되어 있습니다.
