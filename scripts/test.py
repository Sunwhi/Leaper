import mujoco
import numpy as np

m = mujoco.MjModel.from_xml_path("models/leaper.xml")
d = mujoco.MjData(m)

print(f"몸통 : {m.body('torso').mass[0]:.2f} kg")
print(f"FL_hip : {m.body('FL_hip').subtreemass[0]:.2f} kg")
print(f"전체 : {m.body('torso').subtreemass[0]:.2f} kg")

r = lambda p: np.hypot(p[0], p[1])

def hip_to_foot():
    hip = d.xanchor[m.joint("FL_pitch").id]
    foot = d.site("FL_foot").xpos
    diff = foot - hip
    return r(diff)

# (1) 아무 계산도 안 한 상태
print(f"\n계산 전        : {hip_to_foot():.3f}")

# (2) 위치만 계산 (관절 0 자세)
mujoco.mj_forward(m, d)
print(f"mj_forward 후  : {hip_to_foot():.3f}")

# (3) 4초 시뮬레이션 → 무게에 눌린 상태
for _ in range(2000):
    mujoco.mj_step(m, d)
print(f"서 있는 상태   : {hip_to_foot():.3f}")

print(d.ncon)
for i in range(d.ncon):
    c = d.contact[i]
    print(f"{i}번째 접촉 1: {m.geom(c.geom1).name}")
    print(f"{i}번째 접촉 2: {m.geom(c.geom2).name}")


# kp 처짐 확인
pitch = d.qpos[m.joint("FL_pitch").qposadr[0]]
tau = d.actuator_force[m.actuator("FL_pitch").id]
kp = m.actuator_gainprm[m.actuator("FL_pitch").id, 0]
print(f"\npitch 토크     : {tau:.2f} Nm")
print(f"예상 처짐 τ/kp : {np.degrees(-tau / kp):.2f}°")
print(f"실제 pitch 각  : {np.degrees(pitch):.2f}°")