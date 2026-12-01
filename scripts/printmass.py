import mujoco
import numpy as np
from pathlib import Path

# 이 스크립트 위치 기준으로 XML을 찾음 → 어느 폴더에서 실행해도 동작
XML = Path(__file__).resolve().parent.parent / "models" / "leaper.xml"

m = mujoco.MjModel.from_xml_path(str(XML))
d = mujoco.MjData(m)

# ── 질량 ──
print(f"몸통         : {m.body('torso').mass[0]:.2f} kg")
print(f"다리 하나    : {m.body('FL_hip').subtreemass[0]:.2f} kg")
print(f"전체         : {m.body('torso').subtreemass[0]:.2f} kg")

# ── 4초 돌려서 서 있는 상태로 안정시킴 ──
for _ in range(2000):
    mujoco.mj_step(m, d)

# ── 발 접촉력 ──
print()
for leg in ["FL", "FR", "RL", "RR"]:
    total = 0.0
    for i in range(d.ncon):
        c = d.contact[i]
        names = (m.geom(c.geom1).name, m.geom(c.geom2).name)
        if f"{leg}_foot" in names:
            f = np.zeros(6)
            mujoco.mj_contactForce(m, d, i, f)
            total += f[0]          # f[0] = 면에 수직인 힘
    print(f"{leg} 발 접촉력 : {total:.1f} N")

weight = m.body("torso").subtreemass[0] * 9.81
print(f"몸무게 / 4   : {weight / 4:.1f} N")