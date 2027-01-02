"""另外用數值算一遍講義裡的主要式子。python3 lessons/gate-line/verify.py"""

import numpy as np

q, eps0, VT = 1.602e-19, 8.854e-14, 0.02585  # 庫侖、F/cm、伏特
es, eox = 11.7 * eps0, 3.9 * eps0
NA, ni, dox, mu, W_L = 1e17, 1e10, 2e-7, 400.0, 10.0
Vp = VT * np.log(NA / ni)
np0 = ni**2 / NA
Cox = eox / dox


def Qs(v):
    """講義裡寫出來的表面電荷"""
    f = (VT * np.exp(-v / VT) + v - VT) + np.exp(-2 * Vp / VT) * (
        VT * np.exp(v / VT) - v - VT
    )
    return -np.sign(v) * np.sqrt(2 * q * es * NA * f)


def Qdep(v):
    return -np.sqrt(2 * q * es * NA * v)


def near(a, b, tol):
    return bool(abs(a - b) <= tol * max(abs(a), abs(b)))


def results():
    """(名稱, 有沒有過)"""
    out = []
    for vs in (-0.1, 0.3, 2 * Vp, 2 * Vp + 0.1):
        # 直接積 Poisson 方程式，和寫出來的式子比
        v = np.linspace(0, vs, 400001)
        rho = q * (NA * np.exp(-v / VT) - np0 * np.exp(v / VT) - NA + np0)
        E2 = -2 / es * np.sum((rho[1:] + rho[:-1]) / 2 * np.diff(v))
        out.append((f"表面電荷 Vs={vs:.2f}", near(es * np.sqrt(E2), abs(Qs(vs)), 1e-4)))
        ps, ns = NA * np.exp(-vs / VT), np0 * np.exp(vs / VT)
        push = q * VT * (ps - NA) + q * (NA - np0) * vs + q * VT * (ns - np0)
        out.append((f"拉力等於支撐力 Vs={vs:.2f}", near(Qs(vs) ** 2 / 2 / es, push, 1e-9)))
    out.append(("強反轉時 ns=NA", near(np0 * np.exp(2 * Vp / VT), NA, 1e-9)))

    vs, h = Vp, 1e-5
    Wd = np.sqrt(2 * es * vs / q / NA)
    Cs = -(Qdep(vs + h) - Qdep(vs - h)) / 2 / h
    out.append(("空乏電容 = 介電係數 / 寬度", near(Cs, es / Wd, 1e-6)))
    LD = np.sqrt(es * VT / q / NA)
    out.append(("平帶電容用 Debye 長度", near(-Qs(1e-5) / 1e-5, es / LD, 2e-3)))

    # 簡化基體電荷近似，和完整積分比
    Vth = 2 * Vp - Qdep(2 * Vp) / Cox
    m = 1 + np.sqrt(q * es * NA / 4 / Vp) / Cox
    VG = Vth + 0.5
    v = np.linspace(0, 0.5 / m, 20001)
    Qn = Cox * (VG - Vth - v) + Qdep(2 * Vp + v) - Qdep(2 * Vp)
    full = np.sum((Qn[1:] + Qn[:-1]) / 2 * np.diff(v))
    out.append(("m 比 1 大一點", bool(1 < m < 1.4)))
    out.append(("飽和電流的近似差不到 5%", near(full, Cox * 0.25 / 2 / m, 0.05)))
    vd = np.linspace(0, 1, 100001)
    top = vd[np.argmax(0.5 * vd - m / 2 * vd**2)]
    out.append(("拋物線的頂點就是夾止點", near(top, 0.5 / m, 1e-4)))

    out.append(("反轉層 26 nm 到 0.26 nm", near(VT / 1e4 * 1e7, 26, 0.02)
                and near(VT / 1e6 * 1e7, 0.26, 0.02)))
    out.append(("每十倍 60 mV", near(VT * np.log(10) * 1e3, 60, 0.02)))
    dV = np.sqrt(2 * q * es * NA) / Cox * (np.sqrt(2 * Vp + 1) - np.sqrt(2 * Vp))
    out.append(("基體反偏讓臨界電壓變大",
                near(dV, (Qdep(2 * Vp) - Qdep(2 * Vp + 1)) / Cox, 1e-9) and bool(dV > 0)))
    return out


if __name__ == "__main__":
    rows = results()
    for name, ok in rows:
        print("過  " if ok else "不過", name)
    raise SystemExit(0 if all(ok for _, ok in rows) else 1)
