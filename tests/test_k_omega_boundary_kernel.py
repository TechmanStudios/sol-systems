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


def test_frontier_a_to_z_atlas_and_phase3_full_contract_parity(tmp_path: Path) -> None:
    """
    Verify Phase-3 `frontier_atlas` gateway mode across all 26 Frontiers (`A–Z`),
    4 Google ADK Synergy Layers, full-contract `compile_k_omega_contract_artifact`
    gates (`B, D, G, H`), seeded cycle builders (`I, O`), and unified `GovernanceCourtLedger`.
    """
    from types import SimpleNamespace

    from sol_continuum.continuum_network import ChangeObservatoryBridge, SolContinuumDiscoveryOrchestrator
    from sol_decide.hardware_accel.wgsl_decision_prover import WGSLDecisionProverOrchestrator
    from sol_decide.interop.non_hermitian_skin_pt import (
        NonHermitianPTSkinOrchestrator,
        NonHermitianPTSurgerySpec,
    )
    from sol_decide.interop.persistent_ricci_surgery import (
        OllivierRicciSurgeryOrchestrator,
        RicciFlowSurgerySpec,
    )
    from sol_decide.interop.sysml_cosimulation import SysMLCoSimulationBridge
    from sol_decide.interop.wormhole_homology import (
        InterDimensionalWormholeBridge,
        WormholeHomologyCalibrationSpec,
    )
    from subsystems.sol_decide_interop.governance_ledger import GovernanceCourtLedger

    def _mock_client(int_id: str, thought_txt: str, sig: str, json_txt: str) -> object:
        class _Interactions:
            def create(self, **_kwargs: object) -> object:
                return SimpleNamespace(
                    id=int_id,
                    outputs=[
                        SimpleNamespace(
                            type="thought",
                            summary=[SimpleNamespace(text=thought_txt)],
                            signature=sig,
                        ),
                        SimpleNamespace(type="text", text=json_txt),
                    ],
                    usage=SimpleNamespace(
                        total_input_tokens=880,
                        total_thought_tokens=310,
                        total_output_tokens=195,
                        total_tokens=1385,
                    ),
                )

        return SimpleNamespace(interactions=_Interactions())

    sandbox = SubstrateToolSandbox(repo_root=_REPO_ROOT)
    atlas = sandbox.execute_tool("sol_csm_domain_step", {"mode": "frontier_atlas"})
    assert atlas["frontier_count"] == 26
    assert atlas["all_26_frontiers_mapped"] is True
    assert atlas["synergy_layer_count"] == 4
    assert str(atlas["atlas_digest"]).startswith("sha256:")
    assert [f["frontier"] for f in atlas["frontiers"]] == [chr(ord("A") + i) for i in range(26)]

    ep_b0, ep_b1 = SysMLCoSimulationBridge().run_governed_robotic_manifold_episode(
        sysml_decision_state_digest="sha256:" + "b" * 64,
        sysml_is_eligible=True,
        inject_wilson_holonomy_defect_rad=0.25,
    )
    assert ep_b0.governance_artifact.policy_decision.status.value == "QUARANTINE"
    assert ep_b1 is not None
    assert ep_b1.governance_artifact.policy_decision.status.value == "ELIGIBLE"

    mock_cal = WormholeHomologyCalibrationSpec(
        wormhole_bridge_id="wormhole_3d_4d_2d_photonic",
        calibrated_throat_conductance=1.0,
        calibrated_channel_gains=[1.0, 1.0, 1.0],
        phase_holonomy_trim_rad=0.0,
        homological_calibration_rationale="Zeroed off-diagonal wormhole throat shear.",
    )
    ep_d = InterDimensionalWormholeBridge(
        model="gemini-4-carbon",
        client=_mock_client("int-wh-test", "Calibrating chain map.", "sig-wh", mock_cal.model_dump_json()),
    ).run_interdimensional_wormhole_episode(tmp_storage_dir=tmp_path / "D")
    assert ep_d.cycle0_quarantine_governance.policy_decision.status.value == "QUARANTINE"
    assert ep_d.cycle1_cleared_governance.policy_decision.status.value == "ELIGIBLE"

    mock_surg = RicciFlowSurgerySpec(
        surgically_spliced_edge_id="e_ps",
        restored_throat_conductance=1.0,
        ricci_scalar_target=0.0,
        plaquette_gauge_damping=0.85,
        ricci_surgery_rationale="Excised hyperbolic Ollivier-Ricci neck-pinch horn.",
    )
    ep_g = OllivierRicciSurgeryOrchestrator(
        model="gemini-4-carbon",
        client=_mock_client("int-ricci-test", "Synthesizing harmonic cap.", "sig-ricci", mock_surg.model_dump_json()),
    ).run_persistent_ricci_surgery_episode(inject_cycle0_throat_conductance=0.04)
    assert ep_g.cycle0_quarantine_governance.policy_decision.status.value == "QUARANTINE"
    assert ep_g.cycle1_cleared_governance.policy_decision.status.value == "ELIGIBLE"

    mock_pt = NonHermitianPTSurgerySpec(
        target_cavity_id="cavity_nhse_pt_core",
        calibrated_skin_gauge_gamma=0.0,
        clamped_pt_gain_loss_g=0.35,
        wormhole_pbc_flux_phase_rad=0.0,
        non_hermitian_pt_rationale="Applied GBZ imaginary gauge transform.",
    )
    ep_h = NonHermitianPTSkinOrchestrator(
        model="gemini-4-carbon",
        client=_mock_client("int-nhpt-test", "Synthesizing GBZ gauge.", "sig-nhpt", mock_pt.model_dump_json()),
    ).run_non_hermitian_pt_episode()
    assert ep_h.cycle0_quarantine_governance.policy_decision.status.value == "QUARANTINE"
    assert ep_h.cycle1_cleared_governance.policy_decision.status.value == "ELIGIBLE"

    obs_bridge_i = ChangeObservatoryBridge(
        experiments_root=tmp_path / "I",
        observatory_db_path=tmp_path / "obs_i.sqlite",
    )
    ep_i = SolContinuumDiscoveryOrchestrator(observatory_bridge=obs_bridge_i).run_continuum_discovery_episode(
        register_in_observatory_db=False,
    )
    ep_o = WGSLDecisionProverOrchestrator(
        experiments_root=tmp_path / "O",
        observatory_db_path=tmp_path / "obs_o.sqlite",
    ).run_wgsl_decision_prover_episode(
        num_permutations=256,
        repeat_trial_count=3,
        register_in_observatory_db=False,
    )

    ledger = GovernanceCourtLedger(db_path=tmp_path / "phase3_court_ledger.sqlite")
    try:
        assert ledger.record_robotic_actuation_episode(ep_b0, ep_b1)["run_mode"] == "robotic_manifold_gate"
        assert ledger.record_wormhole_homology_episode(ep_d)["run_mode"] == "wormhole_homology_bridge"
        assert ledger.record_ricci_surgery_episode(ep_g)["run_mode"] == "persistent_ricci_surgery"
        assert ledger.record_non_hermitian_pt_episode(ep_h)["run_mode"] == "non_hermitian_skin_pt"
        assert ledger.record_sol_continuum_episode(ep_i)["frontier_k_verified"] is True
        assert ledger.record_wgsl_decision_prover_episode(ep_o)["frontier_o_verified"] is True

        integrity = ledger.verify_ledger_integrity()
        assert integrity.is_valid is True
        assert integrity.total_runs_verified == 6
        assert integrity.total_events_verified == 48
    finally:
        ledger.close()

