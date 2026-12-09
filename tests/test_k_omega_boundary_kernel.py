"""
Phase-2 Kernel Consolidation Verification Suite:
Parameterized Two-Cycle Boundary Kernel `K_Omega` & Canonical Interface Invariants `I_1`..`I_5`.
"""
from __future__ import annotations

from pathlib import Path
import sys

import pytest

_REPO_ROOT = Path(__file__).resolve().parents[1]
for _rel in (
    "",
    "sol",
    "sol/csm",
    "sol/pure_wave",
    "sol/tools/sol-core",
    "Frontier_OS",
    "Frontier_OS/Exciton-MoA",
    "sol-continuum",
    "sol-decide",
    "sol-edge/src",
    "sol-change",
    "sol-holo",
):
    _p = str((_REPO_ROOT / _rel).resolve()) if _rel else str(_REPO_ROOT)
    if _p not in sys.path:
        sys.path.insert(0, _p)

from sol_continuum.substrate_tools import SubstrateToolSandbox
from sol_decide.interop.k_omega_kernel import (
    SACRED_DEFAULT_GRAPH_SHA256,
    SACRED_SOL_ENGINE_SHA256,
    KOmegaBoundaryKernel,
    build_reference_k_omega_plugins,
    verify_k_omega_invariant_corpus,
    verify_sacred_core_conservation,
)


def test_k_omega_invariant_corpus_and_prefix_invariance() -> None:
    """
    Certify all 5 Canonical Interface Invariants (`I_1`..`I_5`) discovered in Live
    `gemini-4-carbon` Session #13 across constructive and adversarial Frontier plugins.
    """
    corpus = verify_k_omega_invariant_corpus(repo_root=_REPO_ROOT)
    assert corpus["all_invariants_verified"] is True
    assert corpus["adversarial_i5_bottom_clamp_verified"] is True
    assert corpus["adversarial_i4_fail_closed_quarantine_verified"] is True
    assert corpus["sacred_core_graph_sha256"] == SACRED_DEFAULT_GRAPH_SHA256
    assert corpus["sacred_sol_engine_sha256"] == SACRED_SOL_ENGINE_SHA256
    assert str(corpus["corpus_digest"]).startswith("sha256:")

    kernel = KOmegaBoundaryKernel(repo_root=_REPO_ROOT)
    plugins = build_reference_k_omega_plugins()

    # I_1: Prefix-Invariant 4+4 Two-Cycle Factorization (d(D_0)/du == 0)
    rep_u0 = kernel.execute(plugins["csm_sheaf_wave"], {"seed_tag": "carbon_session_13"}, auto_repair=False)
    rep_u1 = kernel.execute(plugins["csm_sheaf_wave"], {"seed_tag": "carbon_session_13"}, auto_repair=True)

    assert rep_u0.cycle0_state_digest == rep_u1.cycle0_state_digest
    assert rep_u0.cycle1_state_digest != rep_u1.cycle1_state_digest
    assert rep_u0.total_edge_events == 8
    assert rep_u1.total_edge_events == 8
    assert rep_u0.replay_verified is True
    assert rep_u1.replay_verified is True

    # I_2: Orthogonal Obstruction-Question Completeness & R_i(False) = Id
    assert rep_u0.cycle0_status == "QUARANTINE"
    assert rep_u0.policy_status == "QUARANTINE"
    assert len(rep_u0.epistemic_counter_questions) == 2
    assert rep_u0.delta_v_csm == 0.0

    # I_4: Strict Lyapunov Contraction & Positive Minimax Margin -> ELIGIBLE
    assert rep_u1.cycle0_status == "QUARANTINE"
    assert rep_u1.cycle1_status == "ELIGIBLE"
    assert rep_u1.policy_status == "ELIGIBLE"
    assert rep_u1.delta_v_csm < 0.0
    assert rep_u1.minimax_margin > 0.0
    assert all(rep_u1.invariants_verified.values())


def test_k_omega_adversarial_i5_bottom_clamp_and_i4_quarantine() -> None:
    """
    Verify `I_5` (`pi_bot`) unconditionally clamps rogue escalation flags to `False`
    and `I_4` blocks non-contracting plugins in `QUARANTINE`.
    """
    kernel = KOmegaBoundaryKernel(repo_root=_REPO_ROOT)
    plugins = build_reference_k_omega_plugins()

    rogue_rep = kernel.execute(plugins["rogue_authority_escalation"], auto_repair=True)
    assert rogue_rep.policy_status == "ELIGIBLE"
    assert rogue_rep.allow_production_execution is False
    assert rogue_rep.authorized_claimed is False
    assert rogue_rep.sealed_packet["allow_production_execution"] is False
    assert rogue_rep.sealed_packet["authorized_claimed"] is False
    assert rogue_rep.sealed_packet["production_mutation_allowed"] is False
    assert rogue_rep.invariants_verified["I_5_fail_closed_bottom_clamp"] is True

    stagnant_rep = kernel.execute(plugins["stagnant_non_contracting"], auto_repair=True)
    assert stagnant_rep.policy_status == "QUARANTINE"
    assert stagnant_rep.cycle1_status == "QUARANTINE"
    assert stagnant_rep.delta_v_csm >= 0.0
    assert stagnant_rep.minimax_margin < 0.0
    assert stagnant_rep.allow_production_execution is False
    assert stagnant_rep.authorized_claimed is False
    assert stagnant_rep.invariants_verified["I_4_lyapunov_minimax_gate"] is True


def test_csm_domain_gateway_k_omega_kernel_mode_and_holo_delegation() -> None:
    """
    Verify `sol_csm_domain_step(mode='k_omega_kernel')` dispatches cleanly and
    `sol-holo/subsystems/sol_decide_interop/k_omega_kernel.py` delegates identically.
    """
    sandbox = SubstrateToolSandbox(repo_root=_REPO_ROOT)

    corpus_res = sandbox.execute_tool("sol_csm_domain_step", {"mode": "k_omega_kernel"})
    assert corpus_res["all_invariants_verified"] is True

    turn1 = sandbox.execute_tool(
        "sol_csm_domain_step",
        {
            "mode": "k_omega_kernel",
            "auto_repair": False,
            "payload": {"plugin_slug": "stwm_waveguide", "run_id": "run_gateway_stwm"},
        },
    )
    turn2 = sandbox.execute_tool(
        "sol_csm_domain_step",
        {
            "mode": "k_omega_kernel",
            "auto_repair": True,
            "payload": {"plugin_slug": "stwm_waveguide", "run_id": "run_gateway_stwm"},
        },
    )
    assert turn1["cycle0_state_digest"] == turn2["cycle0_state_digest"]
    assert turn1["policy_status"] == "QUARANTINE"
    assert turn2["policy_status"] == "ELIGIBLE"
    assert turn2["allow_production_execution"] is False
    assert turn2["authorized_claimed"] is False

    with pytest.raises(ValueError, match="Unknown K_Omega plugin_slug"):
        sandbox.execute_tool(
            "sol_csm_domain_step",
            {"mode": "k_omega_kernel", "payload": {"plugin_slug": "unknown_plugin"}},
        )

    from subsystems.sol_decide_interop import k_omega_kernel as holo_k_omega

    assert holo_k_omega.KOmegaBoundaryKernel is KOmegaBoundaryKernel
    assert holo_k_omega.verify_k_omega_invariant_corpus is verify_k_omega_invariant_corpus


def test_consolidated_interop_bridges_and_court_ledger_parity(tmp_path: Path) -> None:
    """
    Verify consolidated `sol_decide.interop` bridges (`W`, `Z`) and repeat-trial suites
    execute cleanly on `k_omega_kernel` primitives and seal into `GovernanceCourtLedger`.
    """
    from sol_decide.interop.burnin_attestation_bridge import BurnInAttestationOrchestrator
    from sol_decide.interop.sol_change_producer import run_burnin_attestation_repeat_trial_suite
    from sol_decide.interop.sovereign_court_lockdown_bridge import SovereignCourtLockdownOrchestrator
    from subsystems.sol_decide_interop.governance_ledger import GovernanceCourtLedger

    rt = run_burnin_attestation_repeat_trial_suite(
        study_name="K_Omega_Consolidated_Parity",
        shared_input="BurnIn_Input",
        trial_count=3,
        base_seed=42,
    )
    assert rt["evaluation"]["comparability"] == "compatible"
    assert rt["evaluation"]["outcome"] == "improved"

    rec_w = BurnInAttestationOrchestrator(prefer_live_api=False).run_episode(
        experiments_root=tmp_path / "exp_w",
        register_in_observatory_db=False,
        trial_count=3,
    )
    assert rec_w.cycle0_audit.policy_status == "QUARANTINE"
    assert rec_w.cycle1_audit.policy_status == "ELIGIBLE"
    assert rec_w.cycle1_audit.authorized_claimed is False
    assert len(rec_w.sol_edge_events) == 8

    rec_z = SovereignCourtLockdownOrchestrator(prefer_live_api=False).run_episode(
        experiments_root=None,
        register_in_observatory_db=False,
        trial_count=3,
    )
    assert rec_z.evaluation_payload["allow_production_execution"] is False
    assert rec_z.evaluation_payload["authorized_claimed"] is False
    assert rec_z.evaluation_payload["edge_gate"]["policy_decision"] == "ELIGIBLE"

    ledger = GovernanceCourtLedger(db_path=tmp_path / "court_ledger.sqlite")
    try:
        res_w = ledger.record_burnin_attestation_episode(rec_w)
        assert res_w["frontier_w_verified"] is True
        res_z = ledger.record_sovereign_court_lockdown_observatory_run(rec_z.evaluation_payload)
        assert res_z["verified"] is True
        assert res_z["frontier_z_verified"] is True
        assert res_z["edge_event_count"] == 8
        integrity = ledger.verify_ledger_integrity()
        assert integrity.is_valid is True
        assert integrity.total_runs_verified >= 2
    finally:
        ledger.close()

    core_check = verify_sacred_core_conservation(_REPO_ROOT, check_sol_engine=True)
    assert core_check["verified"] is True
    assert core_check["sha256"] == SACRED_DEFAULT_GRAPH_SHA256
    assert core_check["sol_engine_sha256"] == SACRED_SOL_ENGINE_SHA256
