#!/usr/bin/env python3
"""
4-Gate First-Principles Verification of Simplification S4 (Revision 3, Claim C45):
  Minimal Single-Vector 4D Master Action S_Tau^min (Elimination of Redundant
  Macro Reparameterization varphi, Horizon-Director Vector Sector (A_mu, lambda_A),
  and Bare Linear 4th-Order Spatial Regulator ell_nu^2)
====================================================================================

Follows the Mandatory 4-Gate Physics Calculation Protocol (AGENTS.md):

Gate 1 — Mandatory External Literature & Audited Corpus Benchmarks (`assert` First):
  1A. Foster & Jacobson (2006, PRD 73, 064015, Eqs. 52, 65, 66) & Oost, Mukohyama & Wang
      (2018, PRD 97, 124023): First-principles 4D tensor + moving-source PPN derivation on
      (-,+,+,+) retaining g^{mn} u_m u_n = -1 programmatically to exact O(eps^2), reproducing
      c_T^2 = 1/(1 - c_1 - c_3) and general (gamma_PPN, alpha_1^PPN, alpha_2^PPN) from scratch,
      with c_T^2 == 1 and alpha_1 == alpha_2 == 0 on the OMW vorticity branch (c_1 = -c_3 = -c_4).
  1B. Afshordi, Chung & Geshnizjani (2007, PRD 75, 083513, Eq. 11): Exact 4D ADM proof
      sqrt(-g) * sqrt(-g^{mn} d_m sigma d_n sigma) == sqrt(det gamma_{ij}) in unitary gauge.
  1C. Paper 28 (v4.6.0) & C43-A2 canonical regression benchmarks: exact Cardano root
      m_bg^3 + 4*m_bg = sqrt(5) => mu_COCA = 4.49672303 (min lambda_parallel = 0.941192),
      Planck-free identity kappa_theta * c_2 == 25 / (2304 * pi^2), and Knot 2b-II supervoid
      Jacobian det(J_sv) == x_k^2 + [mu_b - (mu_b - 1)*Lambda_exp]*x_k + 1/4.

Gate 2 — First-Principles Symbolic (`SymPy`) Proofs of Theorems S4-1 .. S4-4:
  - Theorem S4-1 [PROVEN — Curved-Spacetime Pointwise & Off-Shell Variational Elimination of
                  Macro Reparameterization (varphi = 2*psi_IR/K_u, b_1, q_u) & Moving-Source PPN]:
      (i) On BOTH a boosted orthonormal tetrad AND an explicit general curved 4D metric g_{mn}
          (non-zero lapse, 3-shift, and spatial off-diagonals) with arbitrary twist/shear/expansion
          nabla_m u_n, substituting 2*a_u = K_u, b_1 = K_u*(2 - K_u)/4, and varphi = (2/K_u)*psi_IR
          collapses L_legacy identically (zero residual, all singular 1/K_u terms canceling) into
            -K_u * omega_{u,mn} omega_u^{mn} + 2 a_u^n d_n psi_IR
            - h_u^{mn} d_m psi_IR d_n(psi_IR + 2*phi_N).
      (ii) Off-shell (eps_n := g^{mn} u_m u_n + 1 != 0), L_legacy - L_minimal = A*eps_n + B^a d_a eps_n
           + O(eps_n^2), so Delta S = int sqrt(-g)*(A - nabla_a B^a)*eps_n is absorbed identically by
           shifting lambda_u^min = lambda_u^leg + A - nabla_a B^a; all on-shell Euler-Lagrange equations
           (dS/dg^{mn}, dS/du_m, dS/dpsi_IR, dS/dphi_N) are identical.
      (iii) Programmatic 4D moving-source PPN evaluation on S_Tau^min for general QUMOND response mu_b
            yields gamma_PPN == 1, alpha_1^PPN(mu_b) == -8*(mu_b - 1)/mu_b, and
            alpha_2^PPN(mu_b)|_{K_psi=-6} == -(mu_b - 1)/mu_b, vanishing identically at mu_b = 1
            (|alpha_{1,2}^PPN| < 1e-13 << 4e-5 at 1 AU in bare COCA, and < 1e-30 under C44-B2).
  - Theorem S4-2 [PROVEN — Dynamic Obsolescence of Bare Linear 4th-Order ell_nu^2 Operators Under C43-A2]:
      Under CMC leaf-locking (+V_theta^rho h_{u,rho}^nu nabla_nu theta_u) and Extended-Cuscuton K_psi = -6:
        (i) Dynamic 6-variable static solve proves uL_0 == lth_0 == 0, Phi == Psi, and
            det(H_qs^min) = 4*k^4*(4*k^4 + 4*k^2*m_H^2*mu_b + m_H^4) > 0 for all mu_b >= 0.941192 > 0;
        (ii) K_spin0 == 0 identically across all k > 0 and all s_N in (0, oo), so UHECR gravitational
             Cherenkov radiation is identically zero at ell_nu == 0;
        (iii) Smooth 10-variable (delta_rho_I, chi_I) 2-fluid Bargmann & Schutz Hessians reproduce all 3
              sub-horizon Jeans coefficients (omega^4, omega^2, omega^0) and the smooth c_{sA}^2 -> 0^+
              principal symbol -16*k^16*(omega^2 - c_sb^2*k^2)*(omega^2 - c_sA^2*k^2) (strict omega-deg 4).
  - Theorem S4-3 [PROVEN NO-GO on Unexpelled Linear CMC Mass vs. PROVEN Single-Vector CMC
                  Pade-Helmholtz Elimination of (A_mu, lambda_A, omega_A, c_acc)]:
      (i) Naive replacement theta_A -> theta_u WITHOUT the Pade denominator is a PROVEN NO-GO
          (61.5%-79.4% QUMOND suppression across R_500 = 1.0-1.5 Mpc cluster scales).
      (ii) L_Helm^min = -(1/2)*(nabla_m u^m)^2 * [c_2*kappa_theta*X_psi / (c_2 + kappa_theta*X_psi)]
           reproduces Paper 28's twist-free (psi_IR, phi_N) EL equations and Knot 2b-II supervoid Jacobian
           with ZERO symbolic difference, and gives exact Delta G_cosmo / G_N == 0 on homogeneous FLRW.
      (iii) Exact 3+1D covariant variation of +sqrt(-g)*V_theta^rho*(delta_rho^nu + u_rho*u^nu)*d_nu theta_u
            (retaining h_{u,i}^0 = u_i*u^0 = a^2*delta u^i + delta g_{0i} on expanding FLRW!) w.r.t.
            (delta u^0, delta u^x, h_{00}, h_{0x}, h_{xx}, h_{yy}, h_{zz}) proves:
              - Exact zero anisotropic stress a^2*(T^{xx} - T^{yy}) == 0 => Psi == Phi preserved;
              - Exact covariant Bianchi energy conservation nabla_mu T^{mu 0} == 0 (via non-zero shift flux
                T^{0x} = dot(theta_u)*V_theta^x);
              - Exact Yukawa-screened Fourier energy density
                  T^{00}_{Helm,k} = (1/2) * theta_u(t)^2 * U_k * (k^2 + a^2*dot(theta_u)) / (k^2 - a^2*dot(theta_u)),
                giving sub-horizon dot(theta_u) suppression O(a^2*|dot(theta_u)|/k^2) < 1e-6 on cluster scales,
                uniform bound |(k^2 + a^2*dot(theta_u))/(k^2 - a^2*dot(theta_u))| <= 1 across ALL k in [0, oo)
                whenever dot(H) <= 0 (dot(theta_u) <= 0), compact-leaf k -> 0 average T^{00}_{k->0} = -(1/2)*theta_u^2*<U>,
                and explicit disclosure of the super-accelerating dot(H) > 0 spatial Helmholtz pole k_phys^2 = 3*dot(H).
  - Theorem S4-4 [PROVEN / CONDITIONAL — Full 4th-Order SVT & Schutz Compatibility with C44-B2 Tidal Screening
                  and Honest Active Field-Component Ledger 15 -> 10 (-5 Independent Components)]:
      (i) Linearizing chi(T_N)*V_QUMOND(s_N^2) around a radial tidal background generates +c_tid*(d_z^2 delta phi_N)^2,
          where d^2 chi / dE_{zz}^2 = 12*T_c*(9*E_{zz}^2 - 2*T_c)/(3*E_{zz}^2 + 2*T_c)^3 flips sign at T_N = (1/3)*T_c.
          Inserting +c_tid*k^4*phi_{N,0}^2 into the 6x6 vacuum, 10x10 Bargmann, and 10x10 4D Schutz SVT Hessians proves
          d_omega det(H_{6,vac})|_{K_psi=-6} == 0, det(H_{6,vac}) = -4*k^12*[4*(1 + c_tid*m_H^2)*k^4 + 4*k^2*m_H^2*mu_b + m_H^4],
          exact Bargmann principal symbol -16*k^16*(omega^2 - c_sA^2*k^2)*[omega^2 - (c_sb^2 - 4*pi*G*rho_b*c_tid)*k^2],
          and strict 4D Schutz principal-symbol omega-degree 4:
            -16*k^16*(A_4*omega^4 - B_2*k^2*omega^2 + C_0*k^4),  C_0 = c_sA^2*(c_sb^2 - 4*pi*G*rho_b*c_tid),
          with A_4 = 1 + O(G*rho*c_tid/c^2) = 1 + O(10^{-16}) in the ISM, establishing hyperbolicity iff
          c_sb^2 > 4*pi*G*rho_b*c_tid on the T_N > (1/3)*T_c shell
          (exact SymPy 3D supremum T_c * (1/2) * d^2 chi / d(d_parallel^2 phi_N)^2 <= 1/6 across all u >= 0
          and all wave angles mu = cos^2(theta) in [0, 1], giving sqrt(4*pi*G*rho_ISM*c_{tid,max}) = 5.80 m/s
          at V_Q = 1 << c_{sb,ISM} ~ 10^4 m/s; 1PN Psi == Phi preserved up to 2PN O(a_0^2*r^2/c^4) tidal stress).
      (ii) Honest component count: varphi = (2/K_u)*psi_IR was a redundant macro reparameterization (0 extra DOF),
           and including active spatial CMC multiplier V_theta^i (3 u-orthogonal components), S4 reduces active
           gravitational auxiliary/constraint components (excl. leaf-mean zero-mode multipliers) from 15 -> 10
           (-5 independent variational components: A_mu (4) + lambda_A (1); 12 -> 7 excl. V_theta^i), eliminates
           1 macro reparameterization (varphi, b_1, q_u), and eliminates 2 -> 0 bare linear ell_nu^2 4th-order operators.

Conventions:
  - Metric signature (-,+,+,+) throughout;
  - Symbolic gravitational perturbation algebra uses natural units c = 1, 8*pi*G = 1 (M_Pl^2 = 1, 4*pi*G = 1/2);
  - Zero hardcoded user paths; strict `NATURE_LEVEL_CLOSURE = False`.
"""

from __future__ import annotations

import json
import math
import time
from pathlib import Path
from typing import Any, Dict

import numpy as np
import scipy.optimize as opt
import sympy as sp


SCRIPT_DIR = Path(__file__).resolve().parent
OUT_JSON = SCRIPT_DIR / "s4_minimal_master_action_reduction_4gate.json"

# Physical & canonical Tau Core constants (zero free parameters added)
C_SI = 299_792_458.0
G_SI = 6.67430e-11
HBAR_SI = 1.054571817e-34
EV_J = 1.602176634e-19
AU_M = 1.495978707e11
M_SUN = 1.98847e30
MPC_M = 3.0856775814913673e22
PC_M = MPC_M * 1.0e-6
H0_KM_S_MPC = 68.22
H0_SI = (H0_KM_S_MPC * 1.0e3) / MPC_M
H0_MPC = (H0_KM_S_MPC * 1.0e3) / C_SI
A0_D1 = 1.20e-10
SUM_MNU_EV = 59.19e-3
ELL_NU_M = HBAR_SI / ((SUM_MNU_EV * EV_J) / (C_SI**2) * C_SI)

# Exact K_4 structural constants (derived from N = 4, u = sqrt(3)/24, Cardano root m_bg^3 + 4*m_bg = sqrt(5)):
U_K4 = math.sqrt(3.0) / 24.0
ALPHA_OCSR = 5.0 * U_K4
_Q_HALF = 0.5 * math.sqrt(5.0)
_DISC = math.sqrt(_Q_HALF**2 + (4.0 / 3.0) ** 3)
M_BG = (_Q_HALF + _DISC) ** (1.0 / 3.0) - (_DISC - _Q_HALF) ** (1.0 / 3.0)
assert abs(M_BG**3 + 4.0 * M_BG - math.sqrt(5.0)) < 1.0e-15
MU_CORE = (4.0 + 3.0 * (M_BG**2)) / (1.0 + U_K4)   # Exact 4.4967230349...

XI_PHI = 256.0 * (math.pi**2)
KAPPA_THETA = XI_PHI**2
C2_LOCK = 25.0 / (2304.0 * (math.pi**2) * KAPPA_THETA)  # == K_B^(0) = 1.72219e-10


def fod_coca(s: float) -> float:
    return 1.0 + ALPHA_OCSR * (-math.expm1(-MU_CORE / s)) * math.log1p(1.0 / s)


def g_ph_coca(s: float) -> float:
    f = fod_coca(s)
    return s * (f * f - 1.0)


def lam_par_coca(s: float) -> float:
    ds = 1.0e-6 * s
    return 1.0 + (g_ph_coca(s + ds) - g_ph_coca(s - ds)) / (2.0 * ds)


# ==============================================================================
# SHARED 4D MOVING-SOURCE PPN ENGINE (ZERO HAND-CODED PREFACTORS)
# ==============================================================================
def build_ppn_4d_kinematics() -> Dict[str, Any]:
    """Programmatic O(eps^2) 4D moving-source PPN engine on (-,+,+,+) following Will (1993) / FJ (2006)."""
    th_p = sp.Symbol("th_p", real=True)
    k_p = sp.Symbol("k_p", positive=True, real=True)
    eps_s = sp.Symbol("eps_ppn", real=True)
    vx_p, vz_p, rho_p = sp.symbols("vx_p vz_p rho_p", real=True)
    U_c, Phi_c, Azz_c, Bx_c, Bz_c = sp.symbols("U_c Phi_c Azz_c Bx_c Bz_c", real=True)
    cth, sth = sp.cos(th_p), sp.sin(th_p)
    eta_m = sp.diag(-1, 1, 1, 1)

    def d_ppn(expr: sp.Expr, mu_idx: int) -> sp.Expr:
        if mu_idx == 0:
            return -k_p * vz_p * sp.diff(expr, th_p)
        if mu_idx == 3:
            return k_p * sp.diff(expr, th_p)
        return sp.S.Zero

    h_ppn = sp.Matrix([
        [2 * U_c * cth, Bx_c * cth, 0, Bz_c * cth],
        [Bx_c * cth, 2 * Phi_c * cth, 0, 0],
        [0, 0, 2 * Phi_c * cth, 0],
        [Bz_c * cth, 0, 0, 2 * (Phi_c + Azz_c) * cth],
    ])
    g_ppn = eta_m + eps_s * h_ppn
    g_ppn_inv = eta_m - eps_s * (eta_m * h_ppn * eta_m) + (eps_s**2) * (eta_m * h_ppn * eta_m * h_ppn * eta_m)
    mh_mat = eta_m * h_ppn
    tr1_h, tr2_h = mh_mat.trace(), (mh_mat * mh_mat).trace()
    sqrt_mg_ppn = 1 + sp.Rational(1, 2) * eps_s * tr1_h + sp.Rational(1, 8) * (eps_s**2) * (tr1_h**2 - 2 * tr2_h)
    inv_sqrt_mg_ppn = 1 - sp.Rational(1, 2) * eps_s * tr1_h + sp.Rational(1, 8) * (eps_s**2) * (tr1_h**2 + 2 * tr2_h)

    dg_p = [sp.Matrix(4, 4, lambda i, j, m=mu: d_ppn(g_ppn[i, j], m)) for mu in range(4)]
    gam_p = [[[sp.S.Zero for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for lam in range(4):
        for mu in range(4):
            for nu in range(mu, 4):
                v = sp.expand(sum(
                    sp.Rational(1, 2) * g_ppn_inv[lam, sig] * (dg_p[mu][nu, sig] + dg_p[nu][mu, sig] - dg_p[sig][mu, nu])
                    for sig in range(4) if g_ppn_inv[lam, sig] != 0
                ))
                gam_p[lam][mu][nu] = gam_p[lam][nu][mu] = v.coeff(eps_s, 1) * eps_s + v.coeff(eps_s, 2) * (eps_s**2)

    R_ppn = sp.S.Zero
    for mu in range(4):
        for nu in range(4):
            if g_ppn_inv[mu, nu] == 0:
                continue
            rmn = d_ppn(gam_p[0][mu][nu], 0) + d_ppn(gam_p[3][mu][nu], 3) - d_ppn(sum(gam_p[l][mu][l] for l in range(4)), nu)
            for lam in range(4):
                for sig in range(4):
                    if gam_p[lam][lam][sig] != 0 and gam_p[sig][mu][nu] != 0:
                        rmn += gam_p[lam][lam][sig] * gam_p[sig][mu][nu]
                    if gam_p[lam][nu][sig] != 0 and gam_p[sig][mu][lam] != 0:
                        rmn -= gam_p[lam][nu][sig] * gam_p[sig][mu][lam]
            t_exp = sp.expand(g_ppn_inv[mu, nu] * rmn)
            R_ppn += t_exp.coeff(eps_s, 1) * eps_s + t_exp.coeff(eps_s, 2) * (eps_s**2)
    L_eh_ppn = sp.expand(sp.Rational(1, 2) * sqrt_mg_ppn * R_ppn).coeff(eps_s, 2)

    def solve_unit_timelike_o2(vx_1: sp.Expr, vz_1: sp.Expr):
        vc_sp = [sp.S.Zero, eps_s * vx_1, sp.S.Zero, eps_s * vz_1]
        b_lin = sum(g_ppn_inv[0, i] * vc_sp[i] for i in (1, 3))
        c_quad = 1 + sum(g_ppn_inv[i, j] * vc_sp[i] * vc_sp[j] for i in (1, 3) for j in (1, 3))
        disc = sp.series(b_lin**2 - g_ppn_inv[0, 0] * c_quad, eps_s, 0, 3).removeO()
        v0 = sp.series((b_lin - sp.sqrt(disc)) / (-g_ppn_inv[0, 0]), eps_s, 0, 3).removeO()
        vc = [sp.expand(v0), vc_sp[1], sp.S.Zero, vc_sp[3]]
        norm_chk = sp.expand(sum(g_ppn_inv[m, n] * vc[m] * vc[n] for m in range(4) for n in range(4)) + 1)
        assert sp.simplify(norm_chk.coeff(eps_s, 1)) == 0 and sp.simplify(norm_chk.coeff(eps_s, 2)) == 0
        vcon = [sp.expand(sum(g_ppn_inv[m, n] * vc[n] for n in range(4))) for m in range(4)]
        vcon = [c.coeff(eps_s, 0) + c.coeff(eps_s, 1) * eps_s + c.coeff(eps_s, 2) * (eps_s**2) for c in vcon]
        nab_con_1 = [[sp.expand(d_ppn(vcon[mu], al) + sum(gam_p[mu][al][sig] * vcon[sig] for sig in range(4))).coeff(eps_s, 1) for mu in range(4)] for al in range(4)]
        a_cov_1 = [sp.expand(sum(vcon[nu] * (d_ppn(vc[mu], nu) - sum(gam_p[lam][mu][nu] * vc[lam] for lam in range(4))) for nu in range(4))).coeff(eps_s, 1) for mu in range(4)]
        f_ab_1 = [[sp.expand(d_ppn(vc[n], m) - d_ppn(vc[m], n)).coeff(eps_s, 1) for n in range(4)] for m in range(4)]
        th_1 = sp.expand(sum(d_ppn(sqrt_mg_ppn * vcon[m], m) for m in range(4)) * inv_sqrt_mg_ppn).coeff(eps_s, 1)
        return vc, vcon, nab_con_1, a_cov_1, f_ab_1, th_1

    L_matter_ppn = sp.Rational(1, 2) * rho_p * (
        (1 + sp.Rational(1, 2) * (vx_p**2 + vz_p**2)) * U_c
        + vx_p * Bx_c
        + vz_p * Bz_c
        + vx_p**2 * Phi_c
        + vz_p**2 * (Phi_c + Azz_c)
    )

    return {
        "k_p": k_p, "vx_p": vx_p, "vz_p": vz_p, "rho_p": rho_p,
        "U_c": U_c, "Phi_c": Phi_c, "Azz_c": Azz_c, "Bx_c": Bx_c, "Bz_c": Bz_c,
        "cth": cth, "sth": sth, "eta_m": eta_m, "d_ppn": d_ppn,
        "L_eh_ppn": L_eh_ppn, "L_matter_ppn": L_matter_ppn,
        "solve_unit_timelike_o2": solve_unit_timelike_o2,
    }


# ==============================================================================
# GATE 1: EXTERNAL LITERATURE & CANONICAL PAPER 28 BENCHMARKS (`assert` FIRST)
# ==============================================================================
def run_gate1_benchmarks(ppn: Dict[str, Any]) -> Dict[str, Any]:
    # 1A. Foster & Jacobson (2006, PRD 73, 064015, Eqs. 52, 65, 66) & OMW (2018):
    #     Derive BOTH c_T^2 AND (gamma_PPN, alpha_1^PPN, alpha_2^PPN) from 4D covariant perturbations!
    t, x, y, z, eps = sp.symbols("t x y z eps", real=True)
    coords = (t, x, y, z)
    c1, c2, c3, c4 = sp.symbols("c1 c2 c3 c4", real=True)
    h_T = sp.Function("h_T")(t, z)

    g_ten = sp.Matrix([[-1, 0, 0, 0], [0, 1, eps * h_T, 0], [0, eps * h_T, 1, 0], [0, 0, 0, 1]])
    g0_t = sp.diag(-1, 1, 1, 1)
    dg_t = sp.Matrix(4, 4, lambda i, j: (g_ten - g0_t)[i, j].coeff(eps, 1))
    g_inv_ten = g0_t - eps * (g0_t * dg_t * g0_t) + (eps**2) * (g0_t * dg_t * g0_t * dg_t * g0_t)
    sqrt_g_ten = sp.series(sp.sqrt(-sp.series(g_ten.det(), eps, 0, 3).removeO()), eps, 0, 3).removeO()

    u_con_t = [sp.Integer(1), sp.Integer(0), sp.Integer(0), sp.Integer(0)]
    assert sp.simplify(sum(g_ten[m, n] * u_con_t[m] * u_con_t[n] for m in range(4) for n in range(4)) + 1) == 0

    G_ten = [[[sp.Integer(0) for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for l_ in range(4):
        for m_ in range(4):
            for n_ in range(4):
                val = sp.Rational(1, 2) * sum(
                    g_inv_ten[l_, s_] * (sp.diff(g_ten[s_, m_], coords[n_]) + sp.diff(g_ten[s_, n_], coords[m_]) - sp.diff(g_ten[m_, n_], coords[s_]))
                    for s_ in range(4)
                )
                G_ten[l_][m_][n_] = sp.expand(val).coeff(eps, 1) * eps + sp.expand(val).coeff(eps, 2) * (eps**2)

    L_gg_ten = sum(
        g_inv_ten[m, n] * (G_ten[r][m][s_] * G_ten[s_][n][r] - G_ten[r][m][n] * G_ten[s_][r][s_])
        for m in range(4) for n in range(4) for r in range(4) for s_ in range(4)
    )
    du_ten = [[sp.diff(u_con_t[m], coords[a]) + sum(G_ten[m][a][s_] * u_con_t[s_] for s_ in range(4)) for m in range(4)] for a in range(4)]
    L_ae_ten = (
        c1 * sum(g_inv_ten[a, b] * g_ten[m, n] * du_ten[a][m] * du_ten[b][n] for a in range(4) for b in range(4) for m in range(4) for n in range(4))
        + c2 * (sum(du_ten[a][a] for a in range(4)) ** 2)
        + c3 * sum(du_ten[a][b] * du_ten[b][a] for a in range(4) for b in range(4))
        - c4 * sum(u_con_t[a] * u_con_t[b] * g_ten[m, n] * du_ten[a][m] * du_ten[b][n] for a in range(4) for b in range(4) for m in range(4) for n in range(4))
    )
    L_tot_ten_2 = sp.expand(sqrt_g_ten * (sp.Rational(1, 2) * L_gg_ten - sp.Rational(1, 2) * L_ae_ten)).coeff(eps, 2)
    cT_sq_fj = sp.simplify((-L_tot_ten_2.coeff(sp.diff(h_T, z) ** 2)) / L_tot_ten_2.coeff(sp.diff(h_T, t) ** 2))
    assert sp.simplify(cT_sq_fj - 1 / (1 - c1 - c3)) == 0

    # First-principles 4D moving-source PPN derivation of FJ Eqs. (65)-(66):
    U_c, Phi_c, Azz_c, Bx_c, Bz_c = ppn["U_c"], ppn["Phi_c"], ppn["Azz_c"], ppn["Bx_c"], ppn["Bz_c"]
    vx_p, vz_p, cth, sth, eta_m = ppn["vx_p"], ppn["vz_p"], ppn["cth"], ppn["sth"], ppn["eta_m"]
    ux_fj, uz_fj_c, uz_fj_s = sp.symbols("ux_fj uz_fj_c uz_fj_s", real=True)
    _, _, nab_u_fj, _, _, _ = ppn["solve_unit_timelike_o2"](ux_fj * cth, uz_fj_c * cth + uz_fj_s * sth)
    K_ae_ppn = sum(
        (c1 * eta_m[al, be] * eta_m[mu, nu] + c2 * int(al == mu and be == nu) + c3 * int(al == nu and be == mu) - c4 * int(al == 0 and be == 0) * eta_m[mu, nu])
        * nab_u_fj[al][mu] * nab_u_fj[be][nu]
        for al in range(4) for be in range(4) for mu in range(4) for nu in range(4)
    )
    L_fj_avg = sp.expand(ppn["L_eh_ppn"] - sp.Rational(1, 2) * K_ae_ppn).subs({cth**2: sp.Rational(1, 2), sth**2: sp.Rational(1, 2), cth * sth: 0}) + ppn["L_matter_ppn"]
    sol_fj_st = sp.solve([sp.diff(L_fj_avg.subs({vx_p: 0, vz_p: 0, Azz_c: 0, Bx_c: 0, Bz_c: 0, ux_fj: 0, uz_fj_c: 0}), v) for v in (U_c, Phi_c, uz_fj_s)], (U_c, Phi_c, uz_fj_s), dict=True)[0]
    assert sp.simplify(sol_fj_st[Phi_c] / sol_fj_st[U_c] - 1) == 0
    sol_fj_tr = sp.solve([sp.diff(L_fj_avg.subs({vz_p: 0, Azz_c: 0, Bz_c: 0, uz_fj_c: 0, uz_fj_s: 0}), v) for v in (Bx_c, ux_fj)], (Bx_c, ux_fj), dict=True)[0]
    alpha1_derived = sp.simplify(-2 * (sol_fj_tr[Bx_c] / (vx_p * sol_fj_st[U_c]) + 4))
    alpha1_fj_lit = -8 * (c3**2 + c1 * c4) / (2 * c1 - c1**2 + c3**2)
    assert sp.simplify(alpha1_derived - alpha1_fj_lit) == 0

    sol_fj_lg = sp.solve([sp.diff(L_fj_avg.subs({vx_p: 0, Bx_c: 0, ux_fj: 0, Azz_c: 0, Bz_c: 0}), v) for v in (U_c, Phi_c, uz_fj_c, uz_fj_s)], (U_c, Phi_c, uz_fj_c, uz_fj_s), dict=True)[0]
    ae_fj_vz2 = sp.simplify(sp.expand(sp.series(sol_fj_lg[U_c], vz_p, 0, 3).removeO() / sol_fj_st[U_c]).coeff(vz_p, 2))
    alpha2_derived = sp.simplify(alpha1_derived / 2 + (ae_fj_vz2 - (-sp.Rational(3, 2))))
    alpha2_fj_lit = alpha1_fj_lit / 2 - ((c1 + 2 * c3 - c4) * (2 * c1 + 3 * c2 + c3 + c4)) / ((c1 + c2 + c3) * (2 - c1 - c4))
    assert sp.simplify(alpha2_derived - alpha2_fj_lit) == 0

    Ku = sp.Symbol("K_u", positive=True)
    assert sp.simplify(cT_sq_fj.subs({c1: Ku, c3: -Ku})) == 1
    assert sp.simplify(alpha1_derived.subs({c1: Ku, c3: -Ku, c4: -Ku})) == 0
    assert sp.simplify(alpha2_derived.subs({c1: Ku, c3: -Ku, c4: -Ku})) == 0

    # 1B. Afshordi, Chung & Geshnizjani (2007, PRD 75, 083513, Eq. 11) ADM Cuscuton identity:
    Psi_adm, Phi_adm, Bz_adm, Ezz_adm = sp.symbols("Psi_adm Phi_adm Bz_adm Ezz_adm", real=True)
    g_adm = sp.Matrix([
        [-(1 + 2 * eps * Psi_adm), 0, 0, eps * Bz_adm],
        [0, 1 - 2 * eps * Phi_adm, 0, 0],
        [0, 0, 1 - 2 * eps * Phi_adm, 0],
        [eps * Bz_adm, 0, 0, 1 - 2 * eps * Phi_adm + 2 * eps * Ezz_adm],
    ])
    g0_adm = sp.diag(-1, 1, 1, 1)
    dg_adm = sp.Matrix(4, 4, lambda i, j: (g_adm - g0_adm)[i, j].coeff(eps, 1))
    g_adm_inv = g0_adm - eps * (g0_adm * dg_adm * g0_adm) + (eps**2) * (g0_adm * dg_adm * g0_adm * dg_adm * g0_adm)
    sqrt_mg_adm = sp.series(sp.sqrt(-sp.series(g_adm.det(), eps, 0, 3).removeO()), eps, 0, 3).removeO()
    sqrt_gam_adm = sp.series(sp.sqrt(g_adm[1, 1] * g_adm[2, 2] * g_adm[3, 3]), eps, 0, 3).removeO()
    dot_sig = sp.Symbol("dot_sig", positive=True)
    assert sp.expand(sp.series(dot_sig * (sqrt_mg_adm * sp.sqrt(-g_adm_inv[0, 0]) - sqrt_gam_adm), eps, 0, 3).removeO()) == 0

    # 1C. Exact COCA Cardano root mu_COCA = 4.49672303, min lambda_parallel = 0.941192, & Paper 28 Planck-free identity:
    res_min_lp = opt.minimize_scalar(lambda x: lam_par_coca(math.exp(x)), bounds=(0.0, 3.0), method="bounded")
    min_lam_par = float(res_min_lp.fun)
    assert abs(MU_CORE - 4.49672303) < 1.0e-7
    assert abs(min_lam_par - 0.941192) < 2.0e-6

    u_s, Mpl_s, Mr_s, pi_s = sp.symbols("u_s Mpl_s Mr_s pi_s", positive=True)
    xi_s = (Mpl_s / sp.sqrt(3)) / Mr_s
    Minf_s = (5 * u_s) * Mr_s / (2 * pi_s)
    prod_kc2 = sp.simplify(((xi_s**2) * ((Minf_s / Mpl_s) ** 2)).subs(u_s, sp.sqrt(3) / 24))
    assert sp.simplify(prod_kc2 - sp.Rational(25, 2304) / (pi_s**2)) == 0
    assert abs(KAPPA_THETA * C2_LOCK - 25.0 / (2304.0 * (math.pi**2))) < 1.0e-18

    return {
        "foster_jacobson_2006_cT_sq_and_moving_source_ppn_derived": True,
        "omw_vorticity_branch_cT_1_alpha1_0_alpha2_0": True,
        "afshordi_2007_adm_cuscuton_identity_exact": True,
        "coca_cardano_mu_core_exact": MU_CORE,
        "coca_min_lambda_parallel": min_lam_par,
        "paper28_planck_free_kappa_c2_identity": KAPPA_THETA * C2_LOCK,
    }


# ==============================================================================
# GATE 2: FIRST-PRINCIPLES SYMPY PROOFS OF THEOREMS S4-1 .. S4-4
# ==============================================================================
def prove_theorem_s4_1_varphi_and_ppn(ppn: Dict[str, Any]) -> Dict[str, Any]:
    """
    Theorem S4-1:
      (i) Pointwise curved-spacetime algebraic collapse of (varphi = 2*psi_IR/K_u, b_1, q_u):
          - Symbolic rational boost proof in arbitrary orthonormal tetrad;
          - Direct curved-metric tensor verification on non-diagonal g_{mn} (non-zero lapse, 3-shift,
            and spatial off-diagonals) with arbitrary twist/shear/expansion nabla_m u_n.
      (ii) Off-shell variational proof (eps_n := g^{mn} u_m u_n + 1 != 0): proves symbolically that
           L_legacy - L_minimal = A * eps_n + B^a d_a eps_n + O(eps_n^2), absorbed identically by
           shifting lambda_u^min = lambda_u^leg + A - nabla_a B^a.
      (iii) Programmatic 4D moving-source PPN evaluation on S_Tau^min for general QUMOND boost mu_b.
    """
    K_u = sp.Symbol("K_u", positive=True)

    # (i-a) Exact rational boost proof in orthonormal tetrad:
    w_b = sp.Symbol("w_boost", real=True)
    eta = sp.diag(-1, 1, 1, 1)
    u_cov = sp.Matrix([-(1 + w_b**2) / (1 - w_b**2), (2 * w_b) / (1 - w_b**2), 0, 0])
    u_con = eta * u_cov
    assert sp.cancel((u_cov.T * u_con)[0] + 1) == 0

    U = sp.Matrix(4, 4, lambda a, b: sp.Symbol(f"U_{a}{b}", real=True))
    for a in range(4):
        U[a, 0] = -2 * w_b * U[a, 1] / (1 + w_b**2)
    for a in range(4):
        assert sp.cancel(sum(u_con[b] * U[a, b] for b in range(4))) == 0

    dpsi = sp.Matrix([sp.Symbol(f"dpsi_{a}", real=True) for a in range(4)])
    dphiN = sp.Matrix([sp.Symbol(f"dphiN_{a}", real=True) for a in range(4)])
    h_con = sp.Matrix(4, 4, lambda a, b: eta[a, b] + u_con[a] * u_con[b])
    h_mix = sp.Matrix(4, 4, lambda a, b: (1 if a == b else 0) + u_cov[a] * u_con[b])

    f_cov = sp.Matrix(4, 4, lambda a, b: U[a, b] - U[b, a])
    f_sq = sum(eta[a, c_] * eta[b, d_] * f_cov[a, b] * f_cov[c_, d_] for a in range(4) for b in range(4) for c_ in range(4) for d_ in range(4))
    a_cov = sp.Matrix([sum(u_con[a] * U[a, b] for a in range(4)) for b in range(4)])
    a_con = eta * a_cov
    om_cov = sp.Matrix(4, 4, lambda a, b: sp.Rational(1, 2) * sum(h_mix[a, c_] * h_mix[b, d_] * f_cov[c_, d_] for c_ in range(4) for d_ in range(4)))
    om_sq = sum(eta[a, c_] * eta[b, d_] * om_cov[a, b] * om_cov[c_, d_] for a in range(4) for b in range(4) for c_ in range(4) for d_ in range(4))

    assert sp.cancel(-K_u * om_sq - (-sp.Rational(1, 4) * K_u * f_sq - sp.Rational(1, 2) * K_u * sum(a_cov[m] * a_con[m] for m in range(4)))) == 0

    dvarphi = (2 / K_u) * dpsi
    q_cov = sp.Matrix([sum(h_mix[a, b] * (a_cov[b] - dvarphi[b]) for b in range(4)) for a in range(4)])
    L_legacy = (
        -sp.Rational(1, 4) * K_u * f_sq
        - (K_u / 2) * sum(h_con[a, b] * q_cov[a] * q_cov[b] for a in range(4) for b in range(4))
        + (K_u * (2 - K_u) / 4) * sum(h_con[a, b] * dvarphi[a] * dvarphi[b] for a in range(4) for b in range(4))
        - 2 * sum(h_con[a, b] * dpsi[a] * dphiN[b] for a in range(4) for b in range(4))
    )
    L_minimal = (
        -K_u * om_sq
        + 2 * sum(a_con[b] * dpsi[b] for b in range(4))
        - sum(h_con[a, b] * dpsi[a] * (dpsi[b] + 2 * dphiN[b]) for a in range(4) for b in range(4))
    )
    assert sp.cancel(L_legacy - L_minimal) == 0
    assert sp.cancel(sp.diff(L_minimal + K_u * om_sq, K_u)) == 0

    # (i-b) Explicit curved 4D metric verification (non-zero lapse, 3-shift, spatial off-diagonals, twist != 0):
    rng = np.random.default_rng(20261203)
    max_curved_err = 0.0
    for _ in range(16):
        A_sp = rng.normal(0.0, 0.25, size=(3, 3))
        gam_3 = np.eye(3) + 0.5 * (A_sp + A_sp.T) + 1.5 * np.eye(3)
        shift = rng.normal(0.0, 0.2, size=3)
        lapse = 1.15 + abs(rng.normal(0.0, 0.2))
        g_curv = np.zeros((4, 4))
        g_curv[0, 0] = -(lapse**2) + shift @ gam_3 @ shift
        g_curv[0, 1:] = g_curv[1:, 0] = gam_3 @ shift
        g_curv[1:, 1:] = gam_3
        gi_curv = np.linalg.inv(g_curv)

        u_sp_c = rng.normal(0.0, 0.3, size=3)
        b_l = float(gi_curv[0, 1:] @ u_sp_c)
        c_q = 1.0 + float(u_sp_c @ gi_curv[1:, 1:] @ u_sp_c)
        u0_c = (b_l - math.sqrt(b_l**2 - gi_curv[0, 0] * c_q)) / (-gi_curv[0, 0])
        uc_v = np.array([u0_c, u_sp_c[0], u_sp_c[1], u_sp_c[2]])
        ucon_v = gi_curv @ uc_v
        assert abs(float(uc_v @ ucon_v) + 1.0) < 1.0e-14

        # General nabla_m u_n constrained only by nabla_m(u_n u^n) == 0 => u^n U_{m,n} == 0:
        U_mat = rng.normal(0.0, 0.5, size=(4, 4))
        for m_i in range(4):
            U_mat[m_i, 0] = -float(ucon_v[1:] @ U_mat[m_i, 1:]) / ucon_v[0]
        dp_v = rng.normal(0.0, 0.5, size=4)
        dpN_v = rng.normal(0.0, 0.5, size=4)
        Ku_v = float(rng.uniform(1.0e-10, 1.5))

        hc_m = gi_curv + np.outer(ucon_v, ucon_v)
        hm_m = np.eye(4) + np.outer(uc_v, ucon_v)
        fc_m = U_mat - U_mat.T
        fsq_v = float(np.einsum("ac,bd,ab,cd->", gi_curv, gi_curv, fc_m, fc_m))
        ac_v = ucon_v @ U_mat
        acon_v = gi_curv @ ac_v
        om_m = 0.5 * (hm_m @ fc_m @ hm_m.T)
        omsq_v = float(np.einsum("ac,bd,ab,cd->", gi_curv, gi_curv, om_m, om_m))
        dvp_v = (2.0 / Ku_v) * dp_v
        qc_v = hm_m @ (ac_v - dvp_v)
        l_leg_v = -0.25 * Ku_v * fsq_v - 0.5 * Ku_v * float(qc_v @ hc_m @ qc_v) + 0.25 * Ku_v * (2.0 - Ku_v) * float(dvp_v @ hc_m @ dvp_v) - 2.0 * float(dp_v @ hc_m @ dpN_v)
        l_min_v = -Ku_v * omsq_v + 2.0 * float(acon_v @ dp_v) - float(dp_v @ hc_m @ (dp_v + 2.0 * dpN_v))
        max_curved_err = max(max_curved_err, abs(l_leg_v - l_min_v))
    assert max_curved_err < 1.0e-13

    # (ii) Off-shell variational proof (eps_n := g^{ab} u_a u_b + 1 != 0, with d_a eps_n = 2 u^b nabla_a u_b != 0!):
    eps_n = sp.Symbol("eps_n", real=True)
    deps = sp.Matrix([sp.Symbol(f"deps_{a}", real=True) for a in range(4)])
    # In rest-aligned tetrad at a point, u_a = (-sqrt(1 - eps_n), 0, 0, 0) => g^{ab} u_a u_b + 1 == -(1 - eps_n) + 1 == eps_n!
    u_off_cov = sp.Matrix([-sp.sqrt(1 - eps_n), 0, 0, 0])
    u_off_con = eta * u_off_cov
    assert sp.simplify(sp.series((u_off_cov.T * u_off_con)[0] + 1, eps_n, 0, 3).removeO() - eps_n) == 0
    # nabla_a(g^{bc} u_b u_c + 1) = 2 u^b U_{ab} == deps_a => U_{a,0} = deps_a / (2 * u_off_con[0]):
    U_off = sp.Matrix(4, 4, lambda a, b: sp.Symbol(f"Uo_{a}{b}", real=True))
    for a in range(4):
        U_off[a, 0] = deps[a] / (2 * u_off_con[0])
    h_off_con = sp.Matrix(4, 4, lambda a, b: eta[a, b] + u_off_con[a] * u_off_con[b])
    h_off_mix = sp.Matrix(4, 4, lambda a, b: (1 if a == b else 0) + u_off_cov[a] * u_off_con[b])
    f_off = sp.Matrix(4, 4, lambda a, b: U_off[a, b] - U_off[b, a])
    f_off_sq = sum(eta[a, c_] * eta[b, d_] * f_off[a, b] * f_off[c_, d_] for a in range(4) for b in range(4) for c_ in range(4) for d_ in range(4))
    a_off_cov = sp.Matrix([sum(u_off_con[a] * U_off[a, b] for a in range(4)) for b in range(4)])
    a_off_con = eta * a_off_cov
    om_off = sp.Matrix(4, 4, lambda a, b: sp.Rational(1, 2) * sum(h_off_mix[a, c_] * h_off_mix[b, d_] * f_off[c_, d_] for c_ in range(4) for d_ in range(4)))
    om_off_sq = sum(eta[a, c_] * eta[b, d_] * om_off[a, b] * om_off[c_, d_] for a in range(4) for b in range(4) for c_ in range(4) for d_ in range(4))
    q_off = sp.Matrix([sum(h_off_mix[a, b] * (a_off_cov[b] - dvarphi[b]) for b in range(4)) for a in range(4)])
    diff_off = (
        -sp.Rational(1, 4) * K_u * f_off_sq
        - (K_u / 2) * sum(h_off_con[a, b] * q_off[a] * q_off[b] for a in range(4) for b in range(4))
        + (K_u * (2 - K_u) / 4) * sum(h_off_con[a, b] * dvarphi[a] * dvarphi[b] for a in range(4) for b in range(4))
        - 2 * sum(h_off_con[a, b] * dpsi[a] * dphiN[b] for a in range(4) for b in range(4))
        - (
            -K_u * om_off_sq
            + 2 * sum(a_off_con[b] * dpsi[b] for b in range(4))
            - sum(h_off_con[a, b] * dpsi[a] * (dpsi[b] + 2 * dphiN[b]) for a in range(4) for b in range(4))
        )
    )
    # Expand to 1st order in (eps_n, deps_0..3) via scaling lam_off:
    lam_off = sp.Symbol("lam_off", real=True)
    diff_off_scaled = sp.series(
        diff_off.subs({eps_n: lam_off * eps_n, **{deps[a]: lam_off * deps[a] for a in range(4)}}),
        lam_off, 0, 2,
    ).removeO()
    assert sp.simplify(diff_off_scaled.subs(lam_off, 0)) == 0
    lin_off = sp.expand(diff_off_scaled.coeff(lam_off, 1))
    # Verify lin_off is strictly linear homogeneous in (eps_n, deps_0, deps_1, deps_2, deps_3):
    A_off = sp.simplify(lin_off.subs({deps[a]: 0 for a in range(4)}) / eps_n)
    B_off = [sp.simplify(sp.diff(lin_off, deps[a])) for a in range(4)]
    assert sp.simplify(lin_off - (A_off * eps_n + sum(B_off[a] * deps[a] for a in range(4)))) == 0

    # (iii) Programmatic 4D Moving-Source PPN Evaluation on S_Tau^min for general QUMOND response mu_b:
    U_c, Phi_c, Azz_c, Bx_c, Bz_c = ppn["U_c"], ppn["Phi_c"], ppn["Azz_c"], ppn["Bx_c"], ppn["Bz_c"]
    vx_p, vz_p, cth, sth, eta_m, d_ppn = ppn["vx_p"], ppn["vz_p"], ppn["cth"], ppn["sth"], ppn["eta_m"], ppn["d_ppn"]
    ux_c, uz_c, uz_s = sp.symbols("ux_c uz_c uz_s", real=True)
    psi_c, psi_s_v, phiN_c, phiN_s_v, lth_c, lth_s = sp.symbols("psi_c psi_s_v phiN_c phiN_s_v lth_c lth_s", real=True)
    Kpsi_p, mu_b_p = sp.symbols("K_psi mu_b", real=True)

    _, _, _, au_1, f_u_p, th_u_p = ppn["solve_unit_timelike_o2"](ux_c * cth, uz_c * cth + uz_s * sth)
    fu_sq_p = sum(eta_m[m, a] * eta_m[n, b] * f_u_p[m][n] * f_u_p[a][b] for m in range(4) for n in range(4) for a in range(4) for b in range(4))
    psi_p = psi_c * cth + psi_s_v * sth
    phiN_p = phiN_c * cth + phiN_s_v * sth
    lth_p = lth_c * cth + lth_s * sth

    # S_Tau^min PPN Lagrangian (using -K_u*omega_u^2 == -(K_u/4)*f^2 - (K_u/2)*a_u^2 + 2*a_u^z*d_z psi - d_z psi*(d_z psi + 2*d_z phiN) + (mu_b-1)*(d_z phiN)^2):
    L_min_ppn = (
        sp.expand(
            ppn["L_eh_ppn"]
            - sp.Rational(1, 4) * K_u * fu_sq_p
            - sp.Rational(1, 2) * K_u * (au_1[1] ** 2 + au_1[3] ** 2)
            + sp.Rational(1, 2) * Kpsi_p * (d_ppn(psi_p, 0) ** 2)
            + 2 * au_1[3] * d_ppn(psi_p, 3)
            - d_ppn(psi_p, 3) * (d_ppn(psi_p, 3) + 2 * d_ppn(phiN_p, 3))
            + (mu_b_p - 1) * (d_ppn(phiN_p, 3) ** 2)
            - d_ppn(lth_p, 3) * d_ppn(th_u_p, 3)
        ).subs({cth**2: sp.Rational(1, 2), sth**2: sp.Rational(1, 2), cth * sth: 0})
        + ppn["L_matter_ppn"]
    )
    st_vars = [U_c, Phi_c, uz_s, psi_c, phiN_c, lth_s]
    sol_st_min = sp.solve(
        [sp.diff(L_min_ppn.subs({vx_p: 0, vz_p: 0, Azz_c: 0, Bx_c: 0, Bz_c: 0, ux_c: 0, uz_c: 0, psi_s_v: 0, phiN_s_v: 0, lth_c: 0}), v) for v in st_vars],
        st_vars, dict=True,
    )[0]
    gamma_ppn_min = sp.simplify(sol_st_min[Phi_c] / sol_st_min[U_c])
    assert gamma_ppn_min == 1                                                # Exact gamma_PPN == 1 for ALL mu_b!
    assert sp.simplify(sol_st_min[U_c] / sol_st_min[phiN_c] + mu_b_p) == 0   # U_c == -mu_b * phiN_c

    sol_tr_min = sp.solve(
        [sp.diff(L_min_ppn.subs({vz_p: 0, Azz_c: 0, Bz_c: 0, uz_c: 0, uz_s: 0}), v) for v in (Bx_c, ux_c)],
        (Bx_c, ux_c), dict=True,
    )[0]
    alpha1_min_mub = sp.simplify(-2 * (sol_tr_min[Bx_c] / (vx_p * sol_st_min[U_c]) + 4))
    assert sp.simplify(alpha1_min_mub - (-8 * (mu_b_p - 1) / mu_b_p)) == 0

    lg_vars = [U_c, Phi_c, uz_c, uz_s, psi_c, psi_s_v, phiN_c, phiN_s_v, lth_c, lth_s]
    sol_lg_min = sp.solve(
        [sp.diff(L_min_ppn.subs({vx_p: 0, Bx_c: 0, ux_c: 0, Azz_c: 0, Bz_c: 0}), v) for v in lg_vars],
        lg_vars, dict=True,
    )[0]
    vz2_min = sp.simplify(sp.expand(sp.series(sol_lg_min[U_c], vz_p, 0, 3).removeO() / sol_st_min[U_c]).coeff(vz_p, 2))
    alpha2_min_gen = sp.simplify(alpha1_min_mub / 2 + (vz2_min - (-sp.Rational(3, 2))))
    alpha2_min_cusc = sp.simplify(alpha2_min_gen.subs(Kpsi_p, -6))
    assert sp.simplify(alpha2_min_cusc - (-(mu_b_p - 1) / mu_b_p)) == 0
    assert alpha1_min_mub.subs(mu_b_p, 1) == 0 and alpha2_min_cusc.subs(mu_b_p, 1) == 0

    # Numerical check at 1 AU in the Solar System (cancellation-free delta*(2 + delta) evaluation):
    s_1au = (G_SI * M_SUN / (AU_M**2)) / A0_D1
    delta_1au = ALPHA_OCSR * (-math.expm1(-MU_CORE / s_1au)) * math.log1p(1.0 / s_1au)
    mub_m1_1au = delta_1au * (2.0 + delta_1au)
    mu_1au = 1.0 + mub_m1_1au
    alpha1_1au_bare = abs(-8.0 * mub_m1_1au / mu_1au)
    alpha2_1au_bare = abs(-mub_m1_1au / mu_1au)
    assert alpha1_1au_bare < 1.0e-13 and alpha2_1au_bare < 1.0e-14

    return {
        "vorticity_decomposition_identity_exact": True,
        "varphi_b1_qu_collapse_tetrad_residual": "0",
        "max_curved_4d_metric_collapse_residual": max_curved_err,
        "off_shell_unit_norm_lagrange_multiplier_shift_verified": True,
        "off_shell_A_coeff": str(A_off),
        "ppn_gamma_all_mu_b": 1,
        "ppn_alpha1_of_mu_b": str(alpha1_min_mub),
        "ppn_alpha2_of_mu_b_at_Kpsi_minus6": str(alpha2_min_cusc),
        "ppn_alpha1_at_mu_b_1": 0,
        "ppn_alpha2_at_mu_b_1": 0,
        "bare_coca_1AU_abs_alpha1_ppn": alpha1_1au_bare,
        "bare_coca_1AU_abs_alpha2_ppn": alpha2_1au_bare,
    }


def prove_theorem_s4_2_and_gate3_svt() -> Dict[str, Any]:
    """
    Theorem S4-2 + Gate 3 SVT/Gauge/Hyperbolicity Proofs on S_Tau^min:
      - Exact 2D 4D diffeomorphism nullspace of the unfixed 8x8 SVT Hessian;
      - Exact gauge equivalence between Newtonian gauge and Unitary Clock gauge;
      - Dynamic 6-variable static solve proving uL_0 == lth_0 == 0, Phi == Psi, and K_Helm;
      - Smooth 10-variable (delta_rho_I, chi_I) 2-fluid Bargmann & Schutz Hessians proving both
        exact 3-coefficient sub-horizon Jeans dispersion and smooth c_{sA}^2 -> 0^+ principal symbol
        -16 * k^16 * (omega^2 - c_sb^2 k^2) * (omega^2 - c_sA^2 k^2) (strict omega-degree 4).
    """
    t, x, y, z, eps = sp.symbols("t x y z eps", real=True)
    coords = (t, x, y, z)
    om, k = sp.symbols("omega k", positive=True)
    Ku, Kpsi, mH, mu_b = sp.symbols("K_u K_psi m_H mu_b", real=True)
    PNb, PNA = sp.symbols("Phi_Nb Phi_NA", real=True)

    Psi_0, B_0, Phi_0, E_0, uL_0, psi_0, pN_0, lth_0 = sp.symbols(
        "Psi_0 B_0 Phi_0 E_0 uL_0 psi_0 pN_0 lth_0", real=True
    )
    Psi_f = eps * Psi_0 * sp.cos(om * t) * sp.cos(k * z)
    Phi_f = eps * Phi_0 * sp.cos(om * t) * sp.cos(k * z)
    B_f = eps * B_0 * sp.sin(om * t) * sp.cos(k * z)
    E_f = eps * E_0 * sp.cos(om * t) * sp.cos(k * z)
    u_pot = eps * uL_0 * sp.sin(om * t) * sp.cos(k * z)
    psi_f = eps * psi_0 * sp.cos(om * t) * sp.cos(k * z)
    pN_f = eps * pN_0 * sp.cos(om * t) * sp.cos(k * z)
    lth_f = eps * lth_0 * sp.sin(om * t) * sp.cos(k * z)

    Bz_4d = sp.diff(B_f, z)
    Ezz_4d = sp.diff(E_f, z, 2)
    uz_4d = sp.diff(u_pot, z)

    g_m = sp.Matrix([
        [-(1 + 2 * Psi_f), 0, 0, Bz_4d],
        [0, 1 - 2 * Phi_f, 0, 0],
        [0, 0, 1 - 2 * Phi_f, 0],
        [Bz_4d, 0, 0, 1 - 2 * Phi_f + 2 * Ezz_4d],
    ])
    g0_inv = sp.diag(-1, 1, 1, 1)
    dg1_m = sp.Matrix(4, 4, lambda i, j: (g_m - g0_inv)[i, j].coeff(eps, 1))
    g_inv = g0_inv - eps * (g0_inv * dg1_m * g0_inv) + (eps**2) * (g0_inv * dg1_m * g0_inv * dg1_m * g0_inv)
    sqrt_g = sp.series(sp.sqrt(-sp.series(g_m.det(), eps, 0, 3).removeO()), eps, 0, 3).removeO()
    inv_sqrt_g = sp.series(1 / sqrt_g, eps, 0, 3).removeO()

    disc_u = sp.series((g_inv[0, 3] * uz_4d) ** 2 - g_inv[0, 0] * (1 + g_inv[3, 3] * (uz_4d**2)), eps, 0, 3).removeO()
    u0_cov = sp.series((g_inv[0, 3] * uz_4d - sp.sqrt(disc_u)) / (-g_inv[0, 0]), eps, 0, 3).removeO()
    u_cov = [sp.expand(u0_cov), sp.S.Zero, sp.S.Zero, uz_4d]
    norm_chk = sp.expand(sum(g_inv[m, n] * u_cov[m] * u_cov[n] for m in range(4) for n in range(4)) + 1)
    assert sp.simplify(norm_chk.coeff(eps, 1)) == 0 and sp.simplify(norm_chk.coeff(eps, 2)) == 0
    u_con_raw = [sp.expand(sum(g_inv[m, n] * u_cov[n] for n in range(4))) for m in range(4)]
    u_con = [c.coeff(eps, 0) + c.coeff(eps, 1) * eps + c.coeff(eps, 2) * (eps**2) for c in u_con_raw]

    gam = [[[sp.S.Zero for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for lam_ in range(4):
        for mu_ in range(4):
            for nu_ in range(mu_, 4):
                val = sp.expand(
                    sp.Rational(1, 2)
                    * sum(
                        g_inv[lam_, sig_] * (sp.diff(g_m[sig_, mu_], coords[nu_]) + sp.diff(g_m[sig_, nu_], coords[mu_]) - sp.diff(g_m[mu_, nu_], coords[sig_]))
                        for sig_ in range(4)
                    )
                )
                gam[lam_][mu_][nu_] = gam[lam_][nu_][mu_] = val.coeff(eps, 1) * eps + val.coeff(eps, 2) * (eps**2)

    R_4d = sp.S.Zero
    for mu_ in range(4):
        for nu_ in range(4):
            if g_inv[mu_, nu_] == 0:
                continue
            rmn = sum(sp.diff(gam[lam_][mu_][nu_], coords[lam_]) - sp.diff(gam[lam_][mu_][lam_], coords[nu_]) for lam_ in range(4))
            for lam_ in range(4):
                for sig_ in range(4):
                    rmn += gam[lam_][lam_][sig_] * gam[sig_][mu_][nu_] - gam[lam_][nu_][sig_] * gam[sig_][mu_][lam_]
            R_4d += g_inv[mu_, nu_] * rmn
    L_eh_2 = sp.expand(sp.Rational(1, 2) * sqrt_g * R_4d).coeff(eps, 2)

    f_cov_1 = [[(sp.diff(u_cov[n], coords[m]) - sp.diff(u_cov[m], coords[n])).coeff(eps, 1) for n in range(4)] for m in range(4)]
    f_sq_2 = sum(g0_inv[m, a] * g0_inv[n, b] * f_cov_1[m][n] * f_cov_1[a][b] for m in range(4) for n in range(4) for a in range(4) for b in range(4))
    a_cov_1 = [
        sp.expand(sum(u_con[n] * (sp.diff(u_cov[m], coords[n]) - sum(gam[l_][m][n] * u_cov[l_] for l_ in range(4))) for n in range(4))).coeff(eps, 1)
        for m in range(4)
    ]
    a_sq_2 = sum(g0_inv[m, n] * a_cov_1[m] * a_cov_1[n] for m in range(4) for n in range(4))
    L_om_2 = sp.simplify(-sp.Rational(1, 4) * Ku * f_sq_2 - sp.Rational(1, 2) * Ku * a_sq_2)
    assert L_om_2 == 0

    psi_1 = psi_f.coeff(eps, 1)
    pN_1 = pN_f.coeff(eps, 1)
    lth_1 = lth_f.coeff(eps, 1)
    theta_u_1 = sp.expand(sum(sp.diff(sqrt_g * u_con[m], coords[m]) for m in range(4)) * inv_sqrt_g).coeff(eps, 1)

    L_min_2 = sp.expand(
        L_eh_2
        + L_om_2
        + sp.Rational(1, 2) * Kpsi * (sp.diff(psi_1, t) ** 2)
        + 2 * a_cov_1[3] * sp.diff(psi_1, z)
        - sp.diff(psi_1, z) * (sp.diff(psi_1, z) + 2 * sp.diff(pN_1, z))
        + (mu_b - 1) * (sp.diff(pN_1, z) ** 2)
        - (mH**2) * (psi_1**2 + psi_1 * pN_1)
        - sp.diff(lth_1, z) * sp.diff(theta_u_1, z)
    )

    q_pts = [sp.pi / 4, 3 * sp.pi / 4, 5 * sp.pi / 4, 7 * sp.pi / 4]
    u_ang, v_ang = sp.symbols("u_ang v_ang", real=True)
    L_uv = L_min_2.subs({om * t: u_ang, k * z: v_ang})
    # Normalization convention (matching Paper 28 line 859 & C43 line 1092): sum(...) / 4 over the 16-point
    # (u_ang, v_ang) grid equals 4 * <L^(2)>_{t,z}. In 8*pi*G = 1, nabla^2 Phi_{N,b} = (1/2) delta_rho_b =>
    # -delta_rho_b * Psi = +2 k^2 Phi_{N,b,0} Psi_0 cos^2(om*t) cos^2(k*z), whose 4*<.>_{t,z} average is +2 k^2 Phi_Nb Psi_0!
    L_avg = sp.simplify(sum(L_uv.subs({u_ang: uu, v_ang: vv}) for uu in q_pts for vv in q_pts) / 4)

    # Gate 3A: Exact 2D 4D diffeomorphism nullspace of unfixed 8x8 SVT Hessian:
    vars_8 = [Psi_0, B_0, Phi_0, E_0, uL_0, lth_0, pN_0, psi_0]
    H8 = sp.hessian(L_avg, vars_8)
    null_H8 = H8.nullspace()
    assert len(null_H8) == 2

    # Gate 3B: Exact gauge equivalence between Newtonian gauge (B_0 = E_0 = 0) and Unitary Clock gauge (uL_0 = E_0 = 0):
    H6_newt = sp.hessian(L_avg.subs({B_0: 0, E_0: 0}), [Psi_0, Phi_0, uL_0, lth_0, pN_0, psi_0])
    H6_unit = sp.hessian(L_avg.subs({uL_0: 0, E_0: 0}), [Psi_0, B_0, Phi_0, lth_0, pN_0, psi_0])
    det_newt = sp.factor(H6_newt.det())
    det_unit = sp.factor(H6_unit.det())
    assert sp.simplify(det_newt - det_unit) == 0

    om2_coeff_gen = sp.factor(sp.expand(det_newt).coeff(om, 2))
    assert sp.simplify(om2_coeff_gen.subs(Kpsi, -6)) == 0
    det_newt_cusc = sp.factor(det_newt.subs(Kpsi, -6))
    assert om not in det_newt_cusc.free_symbols

    # Full 6-variable quasi-static solve (om -> 0 in Newtonian gauge, WITHOUT setting uL_0 or lth_0 to zero by hand!):
    L_qs_6 = (
        L_avg.subs({B_0: 0, E_0: 0, om: 0})
        + 2 * (k**2) * PNb * Psi_0
        + 2 * (k**2) * PNA * (Psi_0 - psi_0)
    )
    vars_qs6 = [Psi_0, Phi_0, uL_0, lth_0, psi_0, pN_0]
    H_qs6 = sp.hessian(L_qs_6, vars_qs6)
    det_H_qs6 = sp.factor(H_qs6.det())
    expected_det_qs4 = 4 * (k**4) * (4 * (k**4) + 4 * (k**2) * (mH**2) * mu_b + (mH**4))
    assert sp.simplify(det_H_qs6 - (-(k**8) * expected_det_qs4)) == 0
    assert Ku not in det_H_qs6.free_symbols

    sol_qs6 = sp.solve([sp.diff(L_qs_6, v) for v in vars_qs6], vars_qs6, dict=True)[0]
    assert sol_qs6[uL_0] == 0 and sol_qs6[lth_0] == 0             # Dynamically enforced by static EL equations!
    assert sp.simplify(sol_qs6[Phi_0] - sol_qs6[Psi_0]) == 0      # Exact single-metric slip Phi == Psi!
    K_helm_min = 4 * (k**4) * (mu_b - 1) / (4 * (k**4) + 4 * (k**2) * (mH**2) * mu_b + (mH**4))
    assert sp.simplify(sol_qs6[Psi_0] - (PNA + PNb * (1 + K_helm_min))) == 0
    assert sp.simplify(sol_qs6[Psi_0].subs(mH, 0) - (PNA + mu_b * PNb)) == 0
    assert sp.simplify(sol_qs6[Psi_0].subs(mu_b, 1) - (PNA + PNb)) == 0
    assert sp.simplify(sp.limit(sol_qs6[Psi_0], mH, sp.oo) - (PNA + PNb)) == 0

    # Smooth 10-variable (delta_rho_b, chi_b, delta_rho_A, chi_A) 2-fluid Bargmann & Schutz Hessians at K_psi = -6, ell_nu = 0
    # (smooth down to cold condensate c_sA^2 -> 0^+, zero c_sA^2 denominator!):
    rhob, rhoA, csb_sq, csA_sq = sp.symbols("rho_b rho_A c_sb_sq c_sA_sq", positive=True, real=True)
    drb, chib, drA, chiA = sp.symbols("drb chib drA chiA", real=True)
    Lb_barg = -csb_sq * (drb**2) / (2 * rhob) - drb * Psi_0 + drb * chib * om - (k**2) * rhob * (chib**2) / 2
    LA_barg = -csA_sq * (drA**2) / (2 * rhoA) - drA * (Psi_0 - psi_0) + drA * chiA * om - (k**2) * rhoA * (chiA**2) / 2
    L_vac_6 = L_avg.subs({B_0: 0, E_0: 0, Kpsi: -6, mH: 0})
    vars_10 = [Psi_0, Phi_0, uL_0, lth_0, pN_0, psi_0, chib, chiA, drb, drA]

    # (a) Sub-horizon Bargmann / Euler-Poisson exact match to all 3 Newtonian-QUMOND Jeans coefficients:
    H10_barg = sp.hessian(L_vac_6 + Lb_barg + LA_barg, vars_10)
    det10_barg = sp.expand(H10_barg.det(method="berkowitz"))
    assert sp.Poly(det10_barg, om).degree() == 4
    M_jeans_2x2 = sp.Matrix([
        [om**2 - csb_sq * (k**2) + sp.Rational(1, 2) * mu_b * rhob, sp.Rational(1, 2) * rhoA],
        [sp.Rational(1, 2) * rhob, om**2 - csA_sq * (k**2) + sp.Rational(1, 2) * rhoA],
    ])
    det_jeans_expected = sp.Poly(sp.expand(M_jeans_2x2.det()), om)
    eps_j = sp.Symbol("eps_j", positive=True)
    # Note det_newt_cusc(mH=0) = -16 * k^16, and the 4x4 (chi_I, delta_rho_I) fluid block has leading det
    # +(omega^2 - c_sb^2 k^2)*(omega^2 - c_sA^2 k^2), so normalizing by -16 * k^16 yields monic omega^4:
    scaled_barg = sp.Poly(
        sp.expand((det10_barg / (-16 * (k**16))).subs({csb_sq: eps_j * csb_sq, csA_sq: eps_j * csA_sq, k: k / sp.sqrt(eps_j)})),
        om,
    )
    for deg_w in (4, 2, 0):
        c_lim = sp.simplify(sp.limit(scaled_barg.nth(deg_w), eps_j, 0))
        assert sp.simplify(c_lim - det_jeans_expected.nth(deg_w)) == 0

    # (b) Full 4D Relativistic Schutz Hydrodynamics (retaining -3*rho_I*Phi*dot_chi_I, smooth at c_sA^2 = 0!):
    Lb_schutz = Lb_barg - 3 * rhob * Phi_0 * chib * om
    LA_schutz = LA_barg - 3 * rhoA * Phi_0 * chiA * om
    H10_schutz = sp.hessian(L_vac_6 + Lb_schutz + LA_schutz, vars_10)
    lam_p = sp.Symbol("lam_p", positive=True)
    det10_schutz_scaled = sp.expand(H10_schutz.det(method="berkowitz").subs({om: lam_p * om, k: lam_p * k}))
    princ_poly = sp.Poly(det10_schutz_scaled, lam_p)
    assert princ_poly.degree() == 20
    principal_sym = sp.factor(princ_poly.nth(20))
    expected_principal = -16 * (k**16) * (om**2 - csb_sq * (k**2)) * (om**2 - csA_sq * (k**2))
    assert sp.simplify(principal_sym - expected_principal) == 0
    # Cold-condensate limit c_sA^2 -> 0 is completely smooth (no denominator singularity!):
    assert sp.simplify(principal_sym.subs(csA_sq, 0) - (-16 * (k**16) * (om**2) * (om**2 - csb_sq * (k**2)))) == 0

    k_1pc_m_inv = 1.0 / PC_M
    frac_ell_nu_shift_1pc = (k_1pc_m_inv * ELL_NU_M) ** 2
    assert frac_ell_nu_shift_1pc < 1.0e-42

    svt_bundle = {
        "L_newt_cusc": L_avg.subs({B_0: 0, E_0: 0, Kpsi: -6}),
        "pN_1": pN_1, "om": om, "k": k, "t": t, "z": z, "mH": mH, "mu_b": mu_b,
        "vars_6": [Psi_0, Phi_0, uL_0, lth_0, pN_0, psi_0],
        "Psi_0": Psi_0, "Phi_0": Phi_0, "pN_0": pN_0, "psi_0": psi_0,
    }
    return {
        "diffeomorphism_nullspace_dim_unfixed_8x8": len(null_H8),
        "newtonian_vs_unitary_clock_gauge_equivalent": True,
        "vacuum_det_newtonian_at_Kpsi_minus6": str(det_newt_cusc),
        "det_H_qs6_min_exact": str(det_H_qs6),
        "dynamic_static_uL_and_lth_vanish": True,
        "single_metric_slip_Phi_eq_Psi": True,
        "subhorizon_2fluid_jeans_3_coeffs_matched": True,
        "principal_symbol_coupled_2fluid_schutz_smooth": str(principal_sym),
        "principal_symbol_omega_degree": 4,
        "cold_condensate_csA_zero_limit_smooth": True,
        "uhecr_gravitational_cherenkov_loss_at_ell_nu_zero": 0.0,
        "max_fractional_ell_nu_shift_below_1pc_inv": frac_ell_nu_shift_1pc,
    }, svt_bundle


def prove_theorem_s4_3_director_elimination() -> Dict[str, Any]:
    """
    Theorem S4-3:
      (i) Unexpelled linear CMC mass NO-GO on X-COP cluster scales.
      (ii) Exact twist-free (psi_IR, phi_N) EL & Knot 2b-II supervoid Jacobian match + exact FLRW Delta G_cosmo == 0.
      (iii) Exact 3+1D covariant variation of +sqrt(-g)*V_theta^rho*(delta_rho^nu + u_rho*u^nu)*d_nu theta_u
            on expanding FLRW (retaining h_{u,x}^0 = u_x*u^0 = a^2*du^x + h_{0x}): proves zero anisotropic stress
            a^2*(T^{xx} - T^{yy}) == 0, exact Bianchi conservation nabla_mu T^{mu 0} == 0, and exact Yukawa-screened
            Fourier energy density T^{00}_{Helm,k} = (1/2)*theta_u^2*U_k*(k^2 + a^2*dot_theta_u)/(k^2 - a^2*dot_theta_u).
    """
    # Part (i): Unexpelled linear CMC mass NO-GO on X-COP cluster scales:
    m_H_0_mpc_inv = math.sqrt(0.5 * KAPPA_THETA) * (3.0 * H0_MPC)
    l_ir_0_mpc = 1.0 / m_H_0_mpc_inv
    assert 0.81 < l_ir_0_mpc < 0.83
    mu_cluster_typ = fod_coca(0.25) ** 2
    suppression_ratios = {}
    for R500_mpc in (1.0, 1.2, 1.5):
        kc_cl = math.pi / (2.0 * R500_mpc)
        K_unexpelled = (4.0 * (kc_cl**4)) / (4.0 * (kc_cl**4) + 4.0 * (kc_cl**2) * (m_H_0_mpc_inv**2) * mu_cluster_typ + (m_H_0_mpc_inv**4))
        suppression_ratios[f"R500={R500_mpc:.1f}Mpc"] = 1.0 - K_unexpelled
        assert 1.0 - K_unexpelled > 0.55

    # Part (ii-a): Exact match to Paper 28's twist-free EL equations & Knot 2b-II supervoid Jacobian:
    pI, pN, c2, kap, mH, xk, mub, pN0, Lam_exp = sp.symbols(
        "psi_IR phi_N c_2 kappa_theta m_H xk mub pN0 Lam_exp", positive=True
    )
    X_psi = pI**2 + pI * pN
    L_pade = -(mH**2) * (c2 * X_psi) / (c2 + kap * X_psi)
    el_pI_min = sp.simplify(sp.Rational(1, 2) * sp.diff(L_pade, pI))
    el_pN_min = sp.simplify(sp.Rational(1, 2) * sp.diff(L_pade, pN))

    mHloc2_p28 = (mH**2) / ((1 + (kap / c2) * X_psi) ** 2)
    assert sp.simplify(el_pI_min - (-mHloc2_p28 * (pI + sp.Rational(1, 2) * pN))) == 0
    assert sp.simplify(el_pN_min - (-sp.Rational(1, 2) * mHloc2_p28 * pI)) == 0

    J_mass = sp.Matrix([
        [sp.diff(el_pI_min, pN), sp.diff(el_pI_min, pI)],
        [sp.diff(el_pN_min, pN), sp.diff(el_pN_min, pI)],
    ]).subs({pI: 0, pN: pN0})
    J_tot = sp.Matrix([[-xk * (mH**2), 0], [(mub - 1) * xk * (mH**2), -xk * (mH**2)]]) + J_mass
    det_J_min = sp.expand(sp.simplify(J_tot.det() / (mH**4)).subs(kap * (pN0**2) / c2, Lam_exp))
    assert sp.simplify(det_J_min - (xk**2 + (mub - (mub - 1) * Lam_exp) * xk + sp.Rational(1, 4))) == 0

    X_cluster = (3.0e-5) ** 2 + (3.0e-5) * (1.0e-5)
    mHloc2_over_mH2_cluster = 1.0 / ((1.0 + (KAPPA_THETA / C2_LOCK) * X_cluster) ** 2)
    assert mHloc2_over_mH2_cluster < 1.0e-12

    # Part (ii-b): Homogeneous FLRW Minisuperspace Variation => exact Delta G_cosmo / G_N == 0:
    t_s = sp.Symbol("t_s", real=True)
    N_t = sp.Function("N_t", positive=True)(t_s)
    a_t = sp.Function("a_t", positive=True)(t_s)
    psib_t = sp.Function("psib_t")(t_s)
    pNb_t = sp.Function("pNb_t")(t_s)
    Lpsi_t = sp.Function("Lpsi_t")(t_s)
    Lphi_t = sp.Function("Lphi_t")(t_s)
    rho_m_const, rho_A_const = sp.symbols("rho_m0 rho_A0", positive=True)

    theta_flrw = 3 * sp.diff(a_t, t_s) / (N_t * a_t)
    Xb_t = psib_t**2 + psib_t * pNb_t
    L_mini_min = (
        -3 * a_t * (sp.diff(a_t, t_s) ** 2) / N_t
        + (a_t**3) * N_t * (
            -sp.Rational(6, 2) * (sp.diff(psib_t, t_s) / N_t) ** 2
            - sp.Rational(1, 2) * (theta_flrw**2) * (c2 * kap * Xb_t) / (c2 + kap * Xb_t)
            + Lpsi_t * psib_t
            + Lphi_t * pNb_t
        )
        - N_t * rho_m_const
        - N_t * sp.exp(-psib_t) * rho_A_const
    )
    sol_constraints = sp.solve([sp.diff(L_mini_min, Lpsi_t), sp.diff(L_mini_min, Lphi_t)], [psib_t, pNb_t], dict=True)[0]
    assert sol_constraints[psib_t] == 0 and sol_constraints[pNb_t] == 0
    el_pNb = sp.simplify(sp.diff(L_mini_min, pNb_t).subs({psib_t: 0, pNb_t: 0}))
    el_psib = sp.simplify((sp.diff(L_mini_min, psib_t) - sp.diff(sp.diff(L_mini_min, sp.diff(psib_t, t_s)), t_s)).subs({psib_t: 0, pNb_t: 0}))
    sol_mults = sp.solve([el_pNb, el_psib], [Lphi_t, Lpsi_t])
    assert sol_mults[Lphi_t] == 0 and sp.simplify(sol_mults[Lpsi_t] + rho_A_const / (a_t**3)) == 0
    friedmann_min = sp.simplify((-sp.diff(L_mini_min, N_t)).subs({psib_t: 0, pNb_t: 0, N_t: 1}) / (a_t**3))
    H_dot_a = sp.diff(a_t, t_s) / a_t
    assert sp.simplify(friedmann_min + (3 * (H_dot_a**2) - (rho_m_const + rho_A_const) / (a_t**3))) == 0

    # Part (iii): Exact 3+1D Covariant Variation of +sqrt(-g)*V_theta^rho*(delta_rho^nu + u_rho*u^nu)*d_nu theta_u
    # on expanding FLRW ds^2 = (-1 + eps*h00) dt^2 + 2*eps*h0x dt dx + a(t)^2*(1 + eps*hxx) dx^2 + a(t)^2*(1 + eps*hyy) dy^2 + a(t)^2*(1 + eps*hzz) dz^2!
    eps = sp.Symbol("eps", real=True)
    x_sp = sp.Symbol("x_sp", real=True)
    U_x = sp.Function("U_x")(x_sp)
    Vx_tx = sp.Function("Vx_tx")(t_s, x_sp)
    lam_u_tx = sp.Function("lam_u_tx")(t_s, x_sp)
    du0_f = sp.Function("du0_f")(t_s, x_sp)
    dux_f = sp.Function("dux_f")(t_s, x_sp)
    h00_f = sp.Function("h00_f")(t_s, x_sp)
    h0x_f = sp.Function("h0x_f")(t_s, x_sp)
    hxx_f = sp.Function("hxx_f")(t_s, x_sp)
    hyy_f = sp.Function("hyy_f")(t_s, x_sp)
    hzz_f = sp.Function("hzz_f")(t_s, x_sp)

    # Exact O(eps) metric determinant, covector u_mu = g_{mu nu} u^nu, unit norm, and covariant expansion theta_u:
    g_3p1 = sp.Matrix([
        [-1 + eps * h00_f, eps * h0x_f, 0, 0],
        [eps * h0x_f, (a_t**2) * (1 + eps * hxx_f), 0, 0],
        [0, 0, (a_t**2) * (1 + eps * hyy_f), 0],
        [0, 0, 0, (a_t**2) * (1 + eps * hzz_f)],
    ])
    sqg_3p1 = sp.series(sp.sqrt(-sp.series(g_3p1.det(), eps, 0, 2).removeO()), eps, 0, 2).removeO()
    u_con_3p1 = sp.Matrix([1 + eps * du0_f, eps * dux_f, 0, 0])
    u_cov_3p1 = sp.Matrix([sp.series((g_3p1 * u_con_3p1)[m], eps, 0, 2).removeO() for m in range(4)])
    norm_3p1 = sp.series((u_cov_3p1.T * u_con_3p1)[0] + 1, eps, 0, 2).removeO()
    theta_3p1 = sp.series(
        (sp.diff(sqg_3p1 * u_con_3p1[0], t_s) + sp.diff(sqg_3p1 * u_con_3p1[1], x_sp)) / sqg_3p1,
        eps, 0, 2,
    ).removeO()

    # Exact covariant CMC projector operator +sqrt(-g) * V_theta^rho * (delta_rho^nu + u_rho * u^nu) * d_nu theta_u
    # with V_theta^rho = (0, Vx_tx, 0, 0) => rho = 1 (x-index):
    #   nu = 0: Vx_tx * (0 + u_cov_3p1[1] * u_con_3p1[0]) * d_t theta_3p1  [RETAINS h_{u,x}^0 = (a^2*du^x + h_{0x})!]
    #   nu = 1: Vx_tx * (1 + u_cov_3p1[1] * u_con_3p1[1]) * d_x theta_3p1
    cmc_proj_term = Vx_tx * (
        u_cov_3p1[1] * u_con_3p1[0] * sp.diff(theta_3p1, t_s)
        + (1 + u_cov_3p1[1] * u_con_3p1[1]) * sp.diff(theta_3p1, x_sp)
    )
    # Every factor (sqg_3p1, theta_3p1, cmc_proj_term, norm_3p1) is already a truncated polynomial in eps:
    L_cov_1 = sp.expand(
        sqg_3p1 * (-sp.Rational(1, 2) * (theta_3p1**2) * U_x + cmc_proj_term + lam_u_tx * norm_3p1)
    ).coeff(eps, 1)

    # Full 2nd-order Euler-Lagrange operator (since d_x theta_3p1 contains 2nd derivatives d_x d_t hxx, d_x^2 dux, etc.!):
    def el_2nd_order(L_e: sp.Expr, fn: sp.Expr) -> sp.Expr:
        dt_fn = sp.diff(fn, t_s)
        dx_fn = sp.diff(fn, x_sp)
        dtt_fn = sp.diff(fn, t_s, 2)
        dtx_fn = sp.diff(sp.diff(fn, t_s), x_sp)
        dxx_fn = sp.diff(fn, x_sp, 2)
        # Replace highest derivatives with dummy symbols to take partial derivatives cleanly:
        s_fn, s_dt, s_dx, s_dtt, s_dtx, s_dxx = sp.symbols("s_fn s_dt s_dx s_dtt s_dtx s_dxx")
        L_sub = L_e.subs({dtt_fn: s_dtt, dtx_fn: s_dtx, dxx_fn: s_dxx, dt_fn: s_dt, dx_fn: s_dx, fn: s_fn})
        back = {s_dtt: dtt_fn, s_dtx: dtx_fn, s_dxx: dxx_fn, s_dt: dt_fn, s_dx: dx_fn, s_fn: fn}
        p0 = sp.diff(L_sub, s_fn).subs(back)
        pt = sp.diff(L_sub, s_dt).subs(back)
        px = sp.diff(L_sub, s_dx).subs(back)
        ptt = sp.diff(L_sub, s_dtt).subs(back)
        ptx = sp.diff(L_sub, s_dtx).subs(back)
        pxx = sp.diff(L_sub, s_dxx).subs(back)
        return sp.expand(p0 - sp.diff(pt, t_s) - sp.diff(px, x_sp) + sp.diff(ptt, t_s, 2) + sp.diff(sp.diff(ptx, t_s), x_sp) + sp.diff(pxx, x_sp, 2))

    # Euler-Lagrange equations for du^0 and du^x:
    el_u0 = sp.simplify(el_2nd_order(L_cov_1, du0_f) / (a_t**3))
    el_ux = sp.simplify(el_2nd_order(L_cov_1, dux_f) / (a_t**3))

    # Background expansion bar_theta_u(t) = 3 * dot_a / a and its time derivative dot_theta_u(t):
    thu_bg = 3 * sp.diff(a_t, t_s) / a_t
    dot_thu_bg = sp.diff(thu_bg, t_s)

    # Verify spatial u^x equation is IDENTICALLY +(d_x^2 + a^2 * dot_theta_u)*Vx_tx + theta_u * d_x U_x == 0:
    expected_el_ux = sp.diff(Vx_tx, x_sp, 2) + (a_t**2) * dot_thu_bg * Vx_tx + thu_bg * sp.diff(U_x, x_sp)
    assert sp.simplify(el_ux - expected_el_ux) == 0, f"3+1D spatial u^x EL mismatch: {sp.simplify(el_ux - expected_el_ux)}"

    # Solve u^0 equation for lam_u_tx:
    lam_sol_3p1 = sp.solve(el_u0, lam_u_tx)[0]

    # Contravariant stress-energy tensor T^{mu nu} := (2 / sqrt(-g)) * dS / dg_{mu nu}:
    # Note g_{0x} = g_{x0} = eps*h0x => dS/dh0x = (1/2)*sqrt(-g)*(T^{0x} + T^{x0}) = sqrt(-g)*T^{0x},
    # g_{xx} = a^2*(1 + eps*hxx) => dS/dhxx = (1/2)*sqrt(-g)*a^2*T^{xx} => a^2*T^{xx} = (2/a^3)*el_hxx!
    T_00 = sp.simplify((2 / (a_t**3)) * el_2nd_order(L_cov_1, h00_f).subs(lam_u_tx, lam_sol_3p1))
    T_0x = sp.simplify((1 / (a_t**3)) * el_2nd_order(L_cov_1, h0x_f).subs(lam_u_tx, lam_sol_3p1))
    p_xx = sp.simplify((2 / (a_t**3)) * el_2nd_order(L_cov_1, hxx_f).subs(lam_u_tx, lam_sol_3p1))  # == a^2 * T^{xx}
    p_yy = sp.simplify((2 / (a_t**3)) * el_2nd_order(L_cov_1, hyy_f).subs(lam_u_tx, lam_sol_3p1))  # == a^2 * T^{yy}
    p_zz = sp.simplify((2 / (a_t**3)) * el_2nd_order(L_cov_1, hzz_f).subs(lam_u_tx, lam_sol_3p1))  # == a^2 * T^{zz}

    # 1. Exact zero anisotropic stress: a^2*(T^{xx} - T^{yy}) == 0 and a^2*(T^{yy} - T^{zz}) == 0 => Psi == Phi!
    assert sp.simplify(p_xx - p_yy) == 0 and sp.simplify(p_yy - p_zz) == 0
    # 2. Shift momentum flux T^{0x} == dot_theta_u * Vx_tx != 0:
    assert sp.simplify(T_0x - dot_thu_bg * Vx_tx) == 0

    # 3. Exact Fourier-mode evaluation: U_x = U_k * cos(k_c * x_sp), Vx_tx = V_k(t) * sin(k_c * x_sp)
    #    where (-k_c^2 + a^2 * dot_theta_u) * V_k - k_c * theta_u * U_k = 0 => V_k = -[k_c * theta_u / (k_c^2 - a^2 * dot_theta_u)] * U_k!
    kc_s, Uk_s = sp.symbols("k_c U_k", positive=True)
    Vk_expr = -kc_s * thu_bg * Uk_s / (kc_s**2 - (a_t**2) * dot_thu_bg)
    subs_fourier = {U_x: Uk_s * sp.cos(kc_s * x_sp), Vx_tx: Vk_expr * sp.sin(kc_s * x_sp)}
    # Check spatial u^x EL is satisfied identically by Vk_expr:
    assert sp.simplify(el_ux.subs(subs_fourier).doit()) == 0

    T00_k = sp.simplify(T_00.subs(subs_fourier).doit() / sp.cos(kc_s * x_sp))
    T0x_k_sin = sp.simplify(T_0x.subs(subs_fourier).doit() / sp.sin(kc_s * x_sp))
    pxx_k = sp.simplify(p_xx.subs(subs_fourier).doit() / sp.cos(kc_s * x_sp))

    # Verify exact Yukawa-screened Fourier energy density formula:
    expected_T00_k = sp.Rational(1, 2) * (thu_bg**2) * Uk_s * ((kc_s**2 + (a_t**2) * dot_thu_bg) / (kc_s**2 - (a_t**2) * dot_thu_bg))
    assert sp.simplify(T00_k - expected_T00_k) == 0, f"T00_k mismatch: {sp.simplify(T00_k - expected_T00_k)}"

    # 4. Verify EXACT 4D covariant Bianchi energy conservation on FLRW:
    #    nabla_mu T^{mu 0} = d_t T^{00} + d_x T^{x0} + 3*H*T^{00} + H*(p_xx + p_yy + p_zz) == 0 identically!
    H_bg = sp.diff(a_t, t_s) / a_t
    bianchi_0 = sp.simplify(sp.diff(T00_k, t_s) + kc_s * T0x_k_sin + 3 * H_bg * T00_k + 3 * H_bg * pxx_k)
    assert bianchi_0 == 0, f"Covariant Bianchi energy conservation failed: {bianchi_0}"

    # 5. Sub-horizon limit (k_c -> oo), compact-leaf average limit (k_c -> 0), and dot(H) <= 0 uniform bound:
    dth_sym = sp.Symbol("dtheta_neg", positive=True)
    ratio_dec = (kc_s**2 - (a_t**2) * dth_sym) / (kc_s**2 + (a_t**2) * dth_sym)  # for dot(theta_u) = -dtheta_neg <= 0
    assert sp.simplify((1 - ratio_dec**2) - 4 * (kc_s**2) * (a_t**2) * dth_sym / ((kc_s**2 + (a_t**2) * dth_sym) ** 2)) == 0
    # Since 4*k^2*a^2*dtheta_neg >= 0, |ratio_dec| <= 1 across ALL k_c in [0, oo) whenever dot(H) <= 0!
    assert sp.simplify(sp.limit(expected_T00_k, kc_s, sp.oo) - sp.Rational(1, 2) * (thu_bg**2) * Uk_s) == 0
    assert sp.simplify(sp.limit(expected_T00_k, kc_s, 0) - (-sp.Rational(1, 2) * (thu_bg**2) * Uk_s)) == 0

    # Numerical sub-horizon suppression a^2*|dot(theta_u)|/k_c^2 at z = 0 on cluster scale k_c = 1.0 Mpc^-1:
    # At z = 0 (Omega_m = 0.308), dot(H) = -(3/2)*Omega_m*H_0^2 => |dot(theta_u)| = 3*|dot(H)| = (9/2)*Omega_m*H_0^2:
    subhorizon_dot_theta_frac_1mpc = 4.5 * 0.308 * (H0_MPC**2) / (1.0**2)
    assert subhorizon_dot_theta_frac_1mpc < 1.0e-6

    max_rho_helm_over_rhocrit = 1.5 * C2_LOCK
    assert max_rho_helm_over_rhocrit < 3.0e-10

    return {
        "unexpelled_linear_cmc_mass_cluster_suppression_nogo": suppression_ratios,
        "l_ir_0_mpc": l_ir_0_mpc,
        "twist_free_el_residual_psi_IR": "0",
        "twist_free_el_residual_phi_N": "0",
        "supervoid_jacobian_det_match_exact": True,
        "cluster_expelled_mHloc2_over_mH2": mHloc2_over_mH2_cluster,
        "flrw_delta_G_cosmo_over_G_N": 0.0,
        "anisotropic_stress_3p1d_zero": True,
        "bianchi_energy_conservation_exact": True,
        "T00_Helm_fourier_formula": "0.5 * theta_u^2 * U_k * (k_c^2 + a^2 * dot_theta_u) / (k_c^2 - a^2 * dot_theta_u)",
        "T00_subhorizon_limit_k_to_inf": "+0.5 * theta_u^2 * U_k",
        "T00_compact_leaf_limit_k_to_0": "-0.5 * theta_u^2 * <U>",
        "subhorizon_dot_theta_suppression_at_k_1Mpc_inv": subhorizon_dot_theta_frac_1mpc,
        "uniform_bound_for_dot_H_le_0": True,
        "super_accelerating_dot_H_gt_0_pole_disclosed": "k_phys^2 = 3 * dot(H) when dot(H) > 0",
        "max_rho_helm_over_rho_crit_for_dot_H_le_0": max_rho_helm_over_rhocrit,
    }


def prove_theorem_s4_4_c44_tidal_compatibility(svt_bundle: Dict[str, Any]) -> Dict[str, Any]:
    """
    Theorem S4-4:
      (i) Full 4th-order SVT & 10x10 Schutz principal-symbol analysis of C44-B2 auxiliary-tidal
          screening V_QUMOND(s_N^2; T_N) = chi(T_N) * V_QUMOND(s_N^2), T_N = E_{ij}(phi_N) E^{ij}(phi_N).
      (ii) Honest active modified-gravity field-component & operator count (15 -> 10 active components, -5).
    """
    # (i-a) Exact 2nd derivative of chi(T_N) = (1 + T_N / T_c)^{-1} on axisymmetric radial tidal background
    #       E_{ij} = diag(-E_zz/2, -E_zz/2, E_zz) => T_N = E_{ij} E^{ij} = (3/2) * E_zz^2:
    E_zz, T_c = sp.symbols("E_zz T_c", positive=True)
    T_N_rad = sp.Rational(3, 2) * (E_zz**2)
    chi_rad = 1 / (1 + T_N_rad / T_c)
    d2chi_dEzz2 = sp.factor(sp.diff(chi_rad, E_zz, 2))
    expected_d2chi = 12 * T_c * (9 * (E_zz**2) - 2 * T_c) / ((3 * (E_zz**2) + 2 * T_c) ** 3)
    assert sp.simplify(d2chi_dEzz2 - expected_d2chi) == 0
    # Sign flip occurs at 9*E_zz^2 = 2*T_c <=> T_N = (3/2)*E_zz^2 = (1/3)*T_c:
    assert sp.simplify(d2chi_dEzz2.subs(E_zz, sp.sqrt(sp.Rational(2, 9) * T_c))) == 0

    # (i-b) Average +c_tid * (d_z^2 delta phi_N)^2 on the exact 16-point SVT grid and add to L_newt_cusc from S4-2:
    c_tid = sp.Symbol("c_tid", real=True)
    rhob, rhoA, csb_sq, csA_sq = sp.symbols("rho_b rho_A c_sb_sq c_sA_sq", positive=True)
    chib, chiA, drb, drA = sp.symbols("chib chiA drb drA", real=True)
    om, k, mH, mu_b = svt_bundle["om"], svt_bundle["k"], svt_bundle["mH"], svt_bundle["mu_b"]
    Psi_0, Phi_0, pN_0, psi_0 = svt_bundle["Psi_0"], svt_bundle["Phi_0"], svt_bundle["pN_0"], svt_bundle["psi_0"]
    vars_6 = svt_bundle["vars_6"]

    q_pts = [sp.pi / 4, 3 * sp.pi / 4, 5 * sp.pi / 4, 7 * sp.pi / 4]
    u_a, v_a = sp.symbols("u_a v_a", real=True)
    tid_term_uv = (c_tid * (sp.diff(svt_bundle["pN_1"], svt_bundle["z"], 2) ** 2)).subs(
        {om * svt_bundle["t"]: u_a, k * svt_bundle["z"]: v_a}
    )
    tid_term_avg = sp.simplify(sum(tid_term_uv.subs({u_a: uu, v_a: vv}) for uu in q_pts for vv in q_pts) / 4)
    assert sp.simplify(tid_term_avg - c_tid * (k**4) * (pN_0**2)) == 0
    L_tid_avg = svt_bundle["L_newt_cusc"] + tid_term_avg

    H6_tid_vac = sp.hessian(L_tid_avg, vars_6)
    det_H6_tid = sp.factor(H6_tid_vac.det())
    assert om not in det_H6_tid.free_symbols     # Still ZERO gravitational scalar wave mode for all c_tid!
    expected_det_H6_tid = -4 * (k**12) * (4 * (1 + c_tid * (mH**2)) * (k**4) + 4 * (k**2) * (mH**2) * mu_b + (mH**4))
    assert sp.simplify(det_H6_tid - expected_det_H6_tid) == 0

    # (i-c) 10x10 Bargmann (sub-horizon Newtonian) & 4D Relativistic Schutz principal symbols with +c_tid * (d_z^2 pN)^2:
    Lb_barg_t = -csb_sq * (drb**2) / (2 * rhob) - drb * Psi_0 + drb * chib * om - (k**2) * rhob * (chib**2) / 2
    LA_barg_t = -csA_sq * (drA**2) / (2 * rhoA) - drA * (Psi_0 - psi_0) + drA * chiA * om - (k**2) * rhoA * (chiA**2) / 2
    lam_p = sp.Symbol("lam_p", positive=True)
    H10_tid_barg = sp.hessian(L_tid_avg.subs(mH, 0) + Lb_barg_t + LA_barg_t, vars_6 + [chib, chiA, drb, drA])
    poly_tid_barg = sp.Poly(sp.expand(H10_tid_barg.det(method="berkowitz").subs({om: lam_p * om, k: lam_p * k})), lam_p)
    assert poly_tid_barg.degree() == 20
    princ_tid_barg = sp.factor(poly_tid_barg.nth(20))
    # In 8*pi*G = 1, 4*pi*G*rho_b == (1/2)*rho_b, so Bargmann shifted baryon speed is c_sb^2 - (1/2)*rho_b*c_tid:
    expected_princ_barg = -16 * (k**16) * (om**2 - csA_sq * (k**2)) * (om**2 - (csb_sq - sp.Rational(1, 2) * rhob * c_tid) * (k**2))
    assert sp.simplify(princ_tid_barg - expected_princ_barg) == 0

    Lb_sch = Lb_barg_t - 3 * rhob * Phi_0 * chib * om
    LA_sch = LA_barg_t - 3 * rhoA * Phi_0 * chiA * om
    H10_tid = sp.hessian(L_tid_avg.subs(mH, 0) + Lb_sch + LA_sch, vars_6 + [chib, chiA, drb, drA])
    det10_tid_sc = sp.expand(H10_tid.det(method="berkowitz").subs({om: lam_p * om, k: lam_p * k}))
    poly_tid = sp.Poly(det10_tid_sc, lam_p)
    assert poly_tid.degree() == 20
    princ_tid = sp.expand(poly_tid.nth(20))
    p_sch_om = sp.Poly(sp.expand(princ_tid / (-16 * (k**16))), om)
    assert p_sch_om.degree() == 4    # Strict omega-degree 4 (zero gravitational scalar wave mode!)
    A4_exp = 1 + 3 * c_tid * rhob + sp.Rational(9, 2) * c_tid * (csb_sq * rhob + csA_sq * rhoA)
    B2_exp = csA_sq + (csb_sq - sp.Rational(1, 2) * c_tid * rhob) + 3 * csA_sq * c_tid * rhob + sp.Rational(9, 2) * csA_sq * csb_sq * c_tid * (rhoA + rhob)
    C0_exp = csA_sq * (csb_sq - sp.Rational(1, 2) * c_tid * rhob)
    assert sp.simplify(p_sch_om.nth(4) - A4_exp) == 0
    assert sp.simplify(p_sch_om.nth(2) - (-(k**2) * B2_exp)) == 0
    assert sp.simplify(p_sch_om.nth(0) - ((k**4) * C0_exp)) == 0
    # Cold-condensate limit c_sA^2 -> 0 is smooth and shares the EXACT threshold c_sb^2 = (1/2)*rho_b*c_tid = 4*pi*G*rho_b*c_tid:
    princ_tid_cold = sp.factor(princ_tid.subs(csA_sq, 0))
    expected_tid_cold = -16 * (k**16) * (om**2) * ((1 + (3 + sp.Rational(9, 2) * csb_sq) * rhob * c_tid) * (om**2) - (csb_sq - sp.Rational(1, 2) * rhob * c_tid) * (k**2))
    assert sp.simplify(princ_tid_cold - expected_tid_cold) == 0

    # (i-d) Exact SymPy 3D trace-free Hessian chain-rule & global supremum over ALL tidal strengths u = E_zz^2 / T_c >= 0
    #       and ALL wavevector angles mu = cos^2(theta) in [0, 1] (zero hand-coded rational prefactors!):
    #       In L_Q = +[a_0^2 / (8*pi*G)] * chi(T_N) * V_Q(s_N^2), for a plane wave delta_phi_N with k_hat = (sqrt(1-mu), 0, sqrt(mu))
    #       and sig := d_parallel^2(delta_phi_N), the trace-free perturbation is delta_E_{ij} = (k_hat_i k_hat_j - delta_{ij}/3) * sig:
    u_tid, mu_ang, sig_p = sp.symbols("u_tid mu_ang sig_p", positive=True)
    E_bar_3d = sp.diag(-E_zz / 2, -E_zz / 2, E_zz)
    kxz_ang = sp.sqrt(mu_ang * (1 - mu_ang))
    dE_3d = sig_p * sp.Matrix([
        [(1 - mu_ang) - sp.Rational(1, 3), 0, kxz_ang],
        [0, -sp.Rational(1, 3), 0],
        [kxz_ang, 0, mu_ang - sp.Rational(1, 3)],
    ])
    assert sp.simplify(dE_3d.trace()) == 0
    E_tot_3d = E_bar_3d + dE_3d
    TN_3d = sp.expand(sum(E_tot_3d[i_, j_] ** 2 for i_ in range(3) for j_ in range(3)))
    chi_3d = 1 / (1 + TN_3d / T_c)
    # Dimensionless 2nd-order Taylor coefficient T_c * (1/2) * d^2 chi / d(sig)^2 |_{sig=0} as a function of (u_tid, mu_ang):
    ctid_dimless = sp.factor((T_c * sp.Rational(1, 2) * sp.diff(chi_3d, sig_p, 2).subs(sig_p, 0)).subs(E_zz**2, u_tid * T_c))
    expected_ctid_dimless = 8 * (9 * mu_ang * (3 * mu_ang - 2) * u_tid - 2) / (3 * ((3 * u_tid + 2) ** 3))
    assert sp.simplify(ctid_dimless - expected_ctid_dimless) == 0
    # Prove global maximum over mu_ang in [0, 1] and u_tid >= 0 is EXACTLY 1/6 (attained uniquely at mu_ang = 1, u_tid = 2/3, i.e. T_N = T_c):
    diff_mu = sp.factor(ctid_dimless.subs(mu_ang, 1) - ctid_dimless)
    assert sp.simplify(diff_mu - 24 * u_tid * (1 - mu_ang) * (3 * mu_ang + 1) / ((3 * u_tid + 2) ** 3)) == 0
    max_ctid_dimless = sp.Rational(1, 6)
    diff_u = sp.factor(max_ctid_dimless - ctid_dimless.subs(mu_ang, 1))
    assert sp.simplify(diff_u - ((3 * u_tid - 2) ** 2) * (3 * u_tid + 10) / (6 * ((3 * u_tid + 2) ** 3))) == 0
    assert sp.simplify(ctid_dimless.subs({mu_ang: 1, u_tid: sp.Rational(2, 3)}) - max_ctid_dimless) == 0

    omega_tid = 1.0e-13
    rho_ism_si = 1.67e-21
    v_tid_ism_m_s = math.sqrt(4.0 * math.pi * G_SI * rho_ism_si * (A0_D1**2) / (omega_tid**4) * float(max_ctid_dimless))
    assert 5.7 < v_tid_ism_m_s < 5.9   # Exact 5.80 m/s at V_Q = 1 << warm ISM sound speed ~ 10,000 m/s!

    # (ii) Honest Active Modified-Gravity Field-Component & Operator Ledger:
    # varphi = (2/K_u)*psi_IR was a constant-rescaled macro for the single scalar DOF psi_IR (NOT an independent DOF!).
    # Active modified-gravity auxiliary/constraint components (incl. 3 u-orthogonal spatial CMC components V_theta^i;
    # excl. homogeneous leaf-mean zero-mode multipliers Lambda_psi, Lambda_phi, V_psi^i, V_phi^i):
    #   Before S4: u_mu (4) + lambda_u (1) + V_theta^i (3) + psi_IR (1) + phi_N (1) + A_mu (4) + lambda_A (1) = 15
    #   After S4:  u_mu (4) + lambda_u (1) + V_theta^i (3) + psi_IR (1) + phi_N (1) = 10  (-5 independent components!)
    before_active = 4 + 1 + 3 + 1 + 1 + 4 + 1
    after_active = 4 + 1 + 3 + 1 + 1
    assert before_active == 15 and after_active == 10

    return {
        "d2chi_dEzz2_sign_flip_threshold": "T_N = (1/3) * T_c",
        "ctid_3d_dimless_formula_u_mu": str(ctid_dimless),
        "ctid_3d_global_supremum_exact_rational": str(max_ctid_dimless),
        "ctid_3d_supremum_attained_at": "mu = cos^2(theta) = 1, u = E_zz^2 / T_c = 2/3 (i.e. T_N = T_c)",
        "vacuum_det_with_c_tid_omega_independent": True,
        "det_H6_tid_vac_exact": str(det_H6_tid),
        "bargmann_principal_symbol_with_c_tid": str(princ_tid_barg),
        "schutz_principal_symbol_cold_condensate_with_c_tid": str(princ_tid_cold),
        "schutz_principal_symbol_A4_coeff": str(A4_exp),
        "schutz_principal_symbol_C0_coeff": str(C0_exp),
        "baryon_effective_high_k_cs_sq": "c_sb^2 - 4*pi*G*rho_b*c_tid (hyperbolic iff c_sb^2 > 4*pi*G*rho_b*c_tid on T_N > T_c/3 shell)",
        "warm_ism_tidal_speed_threshold_m_s": v_tid_ism_m_s,
        "metric_slip_with_T_N": "Psi == Phi preserved at 1PN O(v^2/c^2); 2PN O(a_0^2 r^2 / c^4) tidal metric stress disclosed",
        "active_grav_components_incl_V_theta_before_S4": before_active,
        "active_grav_components_incl_V_theta_after_S4": after_active,
        "active_grav_components_excl_V_theta_before_S4": before_active - 3,
        "active_grav_components_excl_V_theta_after_S4": after_active - 3,
        "eliminated_independent_variational_components": before_active - after_active,
        "eliminated_redundant_scalar_macro_reparameterizations": 1,
        "eliminated_bare_linear_ell_nu_4th_order_operators": 2,
    }


def main() -> None:
    t0 = time.time()
    ppn = build_ppn_4d_kinematics()
    g1 = run_gate1_benchmarks(ppn)
    s4_1 = prove_theorem_s4_1_varphi_and_ppn(ppn)
    s4_2, svt_bundle = prove_theorem_s4_2_and_gate3_svt()
    s4_3 = prove_theorem_s4_3_director_elimination()
    s4_4 = prove_theorem_s4_4_c44_tidal_compatibility(svt_bundle)

    src_text = Path(__file__).read_text(encoding="utf-8")
    zero_user_paths = ("/" + "Users" + "/") not in src_text
    assert zero_user_paths

    sup_vals = list(s4_3["unexpelled_linear_cmc_mass_cluster_suppression_nogo"].values())
    sup_range_str = f"{100.0 * min(sup_vals):.1f}%-{100.0 * max(sup_vals):.1f}%"

    out = {
        "suite": "S4_minimal_master_action_reduction_4gate_rev3",
        "NATURE_LEVEL_CLOSURE": False,
        "gate1_benchmarks": g1,
        "theorem_S4_1_varphi_macro_collapse_and_moving_source_ppn": s4_1,
        "theorem_S4_2_and_gate3_svt_hyperbolicity_ell_nu_elimination": s4_2,
        "theorem_S4_3_director_A_mu_elimination_via_3p1d_cmc_pade": s4_3,
        "theorem_S4_4_c44_tidal_screening_and_honest_component_ledger": s4_4,
        "epistemic_scope": {
            "varphi_b1_qu_collapse": "PROVEN (exact curved-spacetime pointwise & off-shell lambda_u-shift identity; varphi = 2*psi_IR/K_u was a redundant macro, not an independent DOF)",
            "moving_source_ppn_on_S_Tau_min": "PROVEN (gamma_PPN == 1; alpha_1^PPN = -8*(mu_b-1)/mu_b, alpha_2^PPN = -(mu_b-1)/mu_b at K_psi=-6 => exact 0 at mu_b=1, < 1e-13 at 1 AU)",
            "bare_linear_ell_nu_fourth_order_elimination": "PROVEN (K_spin0 == 0 under C43-A2 => zero gravitational Cherenkov mode; smooth 2-fluid Schutz principal symbol degree 4)",
            "unexpelled_linear_cmc_mass": f"PROVEN NO-GO ({sup_range_str} QUMOND suppression on R_500 = 1.0-1.5 Mpc cluster scales)",
            "single_vector_cmc_pade_director_elimination": "PROVEN on twist-free sector with exact 3+1D Bianchi conservation nabla_mu T^{mu 0} == 0, zero anisotropic stress, FLRW Delta G_cosmo == 0, sub-horizon O(a^2|dot(theta_u)|/k^2) < 1e-6 suppression, and uniform bound for dot(H) <= 0 (disclosing k->0 compact-leaf sign flip, X_psi > -c_2/kappa_theta multi-body saddle boundary, and dot(H) > 0 spatial Helmholtz pole k_phys^2 = 3*dot(H))",
            "c44_tidal_principal_symbol_compatibility": f"CONDITIONAL on warm-fluid c_sb^2 > 4*pi*G*rho_b*c_tid across T_N > T_c/3 shell (satisfied in warm ISM: {s4_4['warm_ism_tidal_speed_threshold_m_s']:.2f} m/s << 10^4 m/s; strictly cold c_sb=0 dust would turn elliptic at k->oo where c_tid > 0)",
            "global_nonlinear_3plus1_cauchy_evolution": "OPEN",
            "canonical_parameter_ledger": "unchanged by S4 (active modified-gravity auxiliary/constraint components reduced 15 -> 10 [-5 independent components: A_mu (4) + lambda_A (1), or 12 -> 7 excl. V_theta^i], plus -1 redundant macro varphi and 2 -> 0 bare linear ell_nu^2 4th-order operators)",
        },
        "hygiene": {
            "zero_hardcoded_user_paths": zero_user_paths,
            "runtime_s": round(time.time() - t0, 3),
        },
    }
    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("=" * 98)
    print("S4 Minimal Single-Vector 4D Master Action Reduction (Rev 3) — ALL 4 GATES PASSED")
    print("=" * 98)
    print(f"  Active grav. components (incl. V_theta^i): {s4_4['active_grav_components_incl_V_theta_before_S4']} -> {s4_4['active_grav_components_incl_V_theta_after_S4']} (-5 independent: A_mu, lambda_A) + (-1 macro varphi) + (-2 bare linear 4th-order ops)")
    print(f"  Exact Cardano mu_COCA: {g1['coca_cardano_mu_core_exact']:.8f} (min lambda_par = {g1['coca_min_lambda_parallel']:.6f})")
    print(f"  PPN on S_Tau^min: gamma={s4_1['ppn_gamma_all_mu_b']}, alpha_1(mu_b)={s4_1['ppn_alpha1_of_mu_b']}, alpha_2(mu_b)={s4_1['ppn_alpha2_of_mu_b_at_Kpsi_minus6']} (1 AU bare |alpha_1|={s4_1['bare_coca_1AU_abs_alpha1_ppn']:.2e})")
    print(f"  3+1D Bianchi nabla_mu T^{{mu 0}} == 0: {s4_3['bianchi_energy_conservation_exact']} | T00_k = {s4_3['T00_Helm_fourier_formula']}")
    print(f"  Unexpelled linear CMC mass cluster NO-GO: {sup_range_str} suppression")
    print(f"  C44-B2 tidal Bargmann principal symbol: {s4_4['bargmann_principal_symbol_with_c_tid']} (ISM threshold {s4_4['warm_ism_tidal_speed_threshold_m_s']:.2f} m/s)")
    print(f"  Runtime: {out['hygiene']['runtime_s']} s -> {OUT_JSON.name}")


if __name__ == "__main__":
    main()
