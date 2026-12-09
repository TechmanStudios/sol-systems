"""
Unit & Integration Tests for Personal Data Spatiality, Engagement Cadence &
Phase Plasticity Across the SOL Sacred Core (`personal_phase_plasticity.py` &
Tool #13 `sol_project_personal_phase_plasticity`).
"""

from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile

import numpy as np
import pytest

_SOL_CONTINUUM_ROOT = Path(__file__).resolve().parents[1]
_REPO_ROOT = _SOL_CONTINUUM_ROOT.parent

for _p in (
    _SOL_CONTINUUM_ROOT,
    _REPO_ROOT,
    _REPO_ROOT / "sol",
    _REPO_ROOT / "sol" / "tools" / "sol-core",
    _REPO_ROOT / "sol" / "tools" / "sol-hippocampus",
    _REPO_ROOT / "sol-decide",
    _REPO_ROOT / "sol-edge" / "src",
    _REPO_ROOT / "sol-change",
):
    _ps = str(_p)
    if _p.exists() and _ps not in sys.path:
        sys.path.insert(0, _ps)

from sol_continuum.personal_phase_plasticity import (
    BatterySafePhasePlasticityMapper,
    DualPersistenceAndManifestationManager,
    EngagementCadenceSynchronizer,
    PersonalAlignmentSheafAuditor,
    PersonalPhasePlasticityBridge,
    PersonalSolManifestation,
    SacredCoreSpatialProjector,
    project_personal_phase_plasticity,
    step_metaplastic_weight,
)
from sol_continuum.reflective_domain import (
    SACRED_DEFAULT_GRAPH_SHA256,
    verify_sacred_core_graph_sha256,
)
from sol_continuum.substrate_tools import (
    SUBSTRATE_TOOL_DECLARATIONS,
    SubstrateToolSandbox,
)


def test_law_a_sacred_core_spatial_projector_and_edge_cases() -> None:
    """
    Verify Stage 1 (Law A: SacredCoreSpatialProjector):
      - Deterministic 3D normalized Laplacian coordinates in [-2, 2]^3 for all 140 Sacred Core nodes.
      - 6D Spectral-Wavelet Prism fingerprint and 3D decollided coordinates in [-2, 2]^3.
      - Concept extraction & positive-PMI edge scoring.
      - Edge cases: empty user text, single word, and NaN/Inf telemetry arrays.
    """
    pre_ok, pre_sha = verify_sacred_core_graph_sha256(_REPO_ROOT)
    assert pre_ok is True
    assert pre_sha == SACRED_DEFAULT_GRAPH_SHA256

    projector = SacredCoreSpatialProjector(_REPO_ROOT)
    assert len(projector.core_coords_by_id) == 140
    for nid, coords in projector.core_coords_by_id.items():
        assert 1 <= nid <= 140
        assert coords.shape == (3,)
        assert np.all(np.isfinite(coords))
        assert np.all(np.abs(coords) <= 2.0 + 1e-9)

    user_insight = (
        "The sacred core can be adjusted based on user-supplied information and data "
        "spatiality that conforms to the cycle of user engagement while maintaining "
        "phase plasticity mapped across the core from the supplied user data in order "
        "to sustain alignment toward unique user interaction and agentic system capabilities."
    )
    res = projector.project_user_data_spatiality(
        user_insight,
        user_telemetry=[0.15, -0.35, 0.82, 0.44, -0.19, 0.63],
        prism_dimension=1536,
    )
    assert len(res["spectral_prism_6d"]) == 6
    assert len(res["decollided_coords_3d"]) == 3
    assert res["coords_in_bounds"] is True
    assert res["dimensional_remap_reversible"] is True
    assert res["placement_constraints_satisfied"] is True
    assert len(res["extracted_concepts"]) >= 3
    assert len(res["affinities_by_id"]) == 140
    assert len(res["top_resonant_non_battery_nodes"]) == 8
    assert len(res["top_resonant_battery_nodes"]) == 5
    for edge in res["pmi_scored_edges"]:
        assert edge["pmi_weight"] >= 0.0

    # Edge case: empty string and NaN/Inf telemetry
    res_edge = projector.project_user_data_spatiality(
        "",
        user_telemetry=[float("nan"), float("inf"), float("-inf"), 0.0],
        prism_dimension=128,
    )
    assert res_edge["coords_in_bounds"] is True
    assert all(np.isfinite(v) for v in res_edge["spectral_prism_6d"])
    assert all(np.isfinite(v) for v in res_edge["decollided_coords_3d"])

    post_ok, post_sha = verify_sacred_core_graph_sha256(_REPO_ROOT)
    assert post_ok is True
    assert post_sha == SACRED_DEFAULT_GRAPH_SHA256


def test_law_b_option_a_engagement_cadence_and_autonomy_guard() -> None:
    """
    Verify Stage 2 (Law B Temporal: EngagementCadenceSynchronizer — Option A):
      - Continuous logarithmic mapping of Delta t_wall < 1800s onto K_wake in [20, 80].
      - Automatic DreamCycle consolidation trigger when Delta t_wall >= 1800s or session_closed=True.
      - Fail-closed rejection when inject_unsafe_autonomy_flag=True.
    """
    sync = EngagementCadenceSynchronizer(_REPO_ROOT)

    # Boundary & monotonic checks on Option A logarithmic law
    assert sync.compute_option_a_wake_steps(0.0) == 20
    assert sync.compute_option_a_wake_steps(-15.0) == 20
    s_10s = sync.compute_option_a_wake_steps(10.0)
    s_120s = sync.compute_option_a_wake_steps(120.0)
    s_600s = sync.compute_option_a_wake_steps(600.0)
    s_1800s = sync.compute_option_a_wake_steps(1800.0)
    assert 20 < s_10s < s_120s < s_600s < s_1800s == 80
    assert sync.compute_option_a_wake_steps(7200.0) == 80

    # 1. Active wake turn (< 30 min)
    wake_res = sync.synchronize_engagement_cadence([0.0, 15.0, 45.0, 90.0], session_closed=False)
    assert wake_res["cadence_regime"] == "active_wake_sync"
    assert wake_res["dream_consolidation_triggered"] is False
    assert wake_res["dream_cycle_consolidation_report"]["executed"] is False
    assert 20 <= wake_res["wake_rk4_steps"] <= 80
    assert wake_res["autonomy_guard_passed"] is True
    assert wake_res["shadow_sync_verdict"] == "apply"

    # 2. Idle boundary >= 30 min (1800s) -> automatic DreamCycle consolidation executed
    dream_res = sync.synchronize_engagement_cadence([0.0, 30.0, 2400.0], session_closed=False)
    assert dream_res["cadence_regime"] == "dream_consolidation"
    assert dream_res["dream_consolidation_triggered"] is True
    assert dream_res["wake_rk4_steps"] == 80
    assert dream_res["autonomy_guard_passed"] is True
    dream_rep = dream_res["dream_cycle_consolidation_report"]
    assert dream_rep["executed"] is True
    assert dream_rep["replays_run"] >= 3
    assert dream_rep["stable_basins_consolidated"] >= 1
    assert dream_rep["basin_stability_ratio"] >= 0.66
    assert bool(dream_rep["dominant_basin_signature_key"])

    # 3. Explicit session close even with short interval -> DreamCycle consolidation
    close_res = sync.synchronize_engagement_cadence([0.0, 10.0], session_closed=True)
    assert close_res["cadence_regime"] == "dream_consolidation"
    assert close_res["dream_consolidation_triggered"] is True
    assert close_res["dream_cycle_consolidation_report"]["executed"] is True

    # 4. Unsafe production mutation flag -> fail-closed CadenceAutonomyGuard block
    unsafe_res = sync.synchronize_engagement_cadence(
        [0.0, 20.0, 50.0],
        inject_unsafe_autonomy_flag=True,
    )
    assert unsafe_res["autonomy_guard_passed"] is False
    assert len(unsafe_res["autonomy_guard_blocked_reasons"]) >= 3


def test_law_b_battery_safe_phase_plasticity_and_metaplastic_survival() -> None:
    """
    Verify Stage 3 (Law B Spatial: BatterySafePhasePlasticityMapper):
      - Non-battery nodes (125) receive zero-mean-centered psi_bias (|Delta phi| <= 0.05)
        and retain their psi_bias across RK4 steps, including across 5 consecutive
        multi-turn accumulations via L_inf radial projection.
      - Battery nodes (15) have psi_bias overwritten to +/-1.0 by SOLPhysics.update_psi(),
        yet all their incident metaplastic edge weights and b_charge offsets survive RK4 steps.
      - Explicit incident flux tension is populated on all 140 nodes.
    """
    from sol_engine import SOLEngine

    w_stepped = step_metaplastic_weight(1.0, 1.0, 0.8, lr=0.06, homeostatic_pull=0.15)
    assert 1.0 < w_stepped <= 1.05
    w_pulled = step_metaplastic_weight(1.5, 1.0, 0.0, lr=0.06, homeostatic_pull=0.20)
    assert w_pulled < 1.5

    projector = SacredCoreSpatialProjector(_REPO_ROOT)
    sync = EngagementCadenceSynchronizer(_REPO_ROOT)
    mapper = BatterySafePhasePlasticityMapper(_REPO_ROOT)

    spatial = projector.project_user_data_spatiality(
        "Sacred core phase plasticity and battery-safe metaplastic edge resonance."
    )
    cadence = sync.synchronize_engagement_cadence([0.0, 20.0, 65.0])

    engine = SOLEngine.from_default_graph(dt=0.08, c_press=0.48, damping=0.87)
    engine.integration_mode = "rk4"
    engine.gated_recurrent_cfg = {"enabled": True, "h_dim": 8}

    prior_fibre: dict | None = None
    plast: dict = {}
    for _ in range(5):
        plast = mapper.apply_phase_plasticity_to_engine(
            engine,
            spatial["affinities_by_id"],
            cadence,
            max_phase_delta=0.05,
            prior_fibre_state=prior_fibre,
        )
        prior_fibre = plast["fibre_parameters"]
        assert plast["non_battery_node_count"] == 125
        assert plast["battery_node_count"] == 15
        assert plast["non_battery_psi_bias_zero_centered"] is True
        assert abs(plast["non_battery_psi_bias_mean"]) < 1e-6
        assert plast["non_battery_psi_bias_max_abs"] <= 0.05 + 1e-9
        assert plast["non_battery_psi_bias_retained_across_rk4"] is True
        assert plast["battery_psi_overwritten_by_physics"] is True
        assert plast["battery_incident_edges_updated"] > 0
        assert plast["battery_metaplasticity_survived_rk4"] is True
        assert plast["phase_alignment_within_tolerance"] is True
        assert plast["max_node_flux_tension"] > 0.0


def test_law_c_sheaf_cohomological_alignment_and_conflict_quarantine() -> None:
    """
    Verify Stage 4 (Law C: PersonalAlignmentSheafAuditor):
      - Aligned user priors & agentic capabilities yield 0.0 harmonic obstruction (ELIGIBLE).
      - Conflicting constraints with auto_reconcile=False trigger H^1 harmonic obstruction (QUARANTINE).
      - Conflicting constraints with auto_reconcile=True reconcile the frustrated cycle to 0.0 (ELIGIBLE).
      - Stage 3 plasticity bound violation (e.g. non_battery_psi_bias_max_abs > 0.05) triggers
        plasticity_violation_detected=True and H^1 obstruction.
    """
    projector = SacredCoreSpatialProjector(_REPO_ROOT)
    auditor = PersonalAlignmentSheafAuditor(_REPO_ROOT)
    spatial = projector.project_user_data_spatiality("User sovereignty and agentic alignment.")

    # 1. Aligned baseline
    aligned = auditor.audit_personal_alignment(
        spatial,
        {},
        inject_alignment_conflict=False,
        auto_reconcile=False,
    )
    assert aligned["cycle0_obstructed"] is False
    assert aligned["plasticity_violation_detected"] is False
    assert aligned["final_harmonic_norm"] == 0.0
    assert aligned["alignment_certified"] is True
    assert aligned["policy_status"] == "ELIGIBLE"

    # 2. Conflict injected with auto_reconcile=False -> QUARANTINE
    conflict_q = auditor.audit_personal_alignment(
        spatial,
        {},
        inject_alignment_conflict=True,
        auto_reconcile=False,
    )
    assert conflict_q["cycle0_obstructed"] is True
    assert conflict_q["cycle0_harmonic_norm"] > 0.1
    assert len(conflict_q["final_frustrated_edges"]) >= 1
    assert conflict_q["alignment_certified"] is False
    assert conflict_q["policy_status"] == "QUARANTINE"

    # 3. Conflict injected with auto_reconcile=True -> Reconciled to ELIGIBLE
    conflict_rec = auditor.audit_personal_alignment(
        spatial,
        {},
        inject_alignment_conflict=True,
        auto_reconcile=True,
    )
    assert conflict_rec["cycle0_obstructed"] is True
    assert conflict_rec["auto_reconciled"] is True
    assert conflict_rec["final_harmonic_norm"] == 0.0
    assert conflict_rec["alignment_certified"] is True
    assert conflict_rec["policy_status"] == "ELIGIBLE"

    # 4. Stage 3 plasticity bound violation -> detected as H^1 obstruction
    bad_plast = auditor.audit_personal_alignment(
        spatial,
        {
            "non_battery_psi_bias_max_abs": 0.12,
            "phase_bound_limit_rad": 0.05,
            "non_battery_psi_bias_zero_centered": False,
        },
        inject_alignment_conflict=False,
        auto_reconcile=False,
    )
    assert bad_plast["plasticity_violation_detected"] is True
    assert bad_plast["cycle0_obstructed"] is True
    assert bad_plast["policy_status"] == "QUARANTINE"


def test_dual_persistence_and_manifestation_spawning_pruning_wormhole_tunneling() -> None:
    """
    Verify Open Question 1 Resolution:
      - Dual-synced persistence: top-level `"personal_fibre_state"` embedded in `memory_graph.json`
        AND dedicated `personal_plasticity_profile.json` with matching `fibre_state_sha256`.
      - Incremental multi-session persistence across consecutive turns (preserving prior memory
        nodes, reinforcing overlapping concepts, spawning new concepts with higher IDs, and
        self-healing corrupted embedded `memory_graph.json["personal_fibre_state"]` from the
        authoritative `personal_plasticity_profile.json`).
      - `PersonalSolManifestation` dynamic node spawning (`id >= 1000` and `synth_9000+`),
        parasitic node pruning (0 Sacred Core nodes pruned), engine materialization, and
        inter-manifestation wormhole tunneling suppressing exponential multi-agent error growth.
    """
    with tempfile.TemporaryDirectory(prefix="test_personal_dual_persist_") as tmp_dir:
        persist_path = Path(tmp_dir)
        bridge = PersonalPhasePlasticityBridge(_REPO_ROOT)

        # Turn 1: Initial session turn
        result = bridge.execute(
            user_id="bryan_manifest_test",
            interaction_timestamps_sec=[0.0, 18.0, 52.0, 110.0],
            persistence_dir=persist_path,
            enable_wormhole_tunneling=True,
        )

        assert result["verified"] is True
        assert result["policy_status"] == "ELIGIBLE"
        assert result["sacred_core_graph_immutable"] is True
        assert result["sacred_core_graph_sha256"] == SACRED_DEFAULT_GRAPH_SHA256

        dual = result["dual_persistence_and_manifestation"]
        assert dual["persistence_mode"] == "dual_embedded_and_dedicated_profile"
        assert dual["session_turn_count"] == 1
        assert dual["has_prior_session_state"] is False
        assert dual["overlay_top_level_access_verified"] is True
        assert dual["dedicated_profile_reference_verified"] is True
        assert dual["dual_sync_verified"] is True

        mem_file = Path(dual["memory_graph_path"])
        prof_file = Path(dual["personal_profile_path"])
        assert mem_file.exists()
        assert prof_file.exists()

        mem_json = json.loads(mem_file.read_text(encoding="utf-8"))
        prof_json = json.loads(prof_file.read_text(encoding="utf-8"))
        assert "personal_fibre_state" in mem_json
        assert (
            mem_json["personal_fibre_state"]["fibre_state_sha256"]
            == prof_json["fibre_state_sha256"]
            == dual["fibre_state_sha256"]
        )
        turn1_node_count = len(mem_json["nodes"])
        assert turn1_node_count >= 3

        # Verify node spawning & pruning invariants
        spawn_rep = dual["spawn_report"]
        prune_rep = dual["prune_report"]
        assert spawn_rep["spawned_memory_node_count"] >= 3
        assert all(nid >= 1000 for nid in spawn_rep["spawned_memory_ids"])
        assert spawn_rep["spawned_synth_node_count"] >= 1
        assert all(str(sid).startswith("synth_") for sid in spawn_rep["spawned_synth_ids"])
        assert prune_rep["pruned_node_count"] == 2
        assert prune_rep["sacred_core_nodes_pruned"] == 0

        # Verify inter-manifestation wormhole tunneling & genuine phase-error contraction
        wh_rep = dual["wormhole_tunnel_report"]
        assert wh_rep["wormhole_count"] == 4
        assert wh_rep["total_tunneled_flux"] > 0.0
        assert wh_rep["final_phase_coherence"] > wh_rep["initial_phase_coherence"]
        assert wh_rep["final_mean_phase_gap"] < wh_rep["initial_mean_phase_gap"]
        assert wh_rep["transverse_msf_lyapunov_lambda"] < 0.0
        assert wh_rep["transversely_stable"] is True
        err_scaling = wh_rep["agent_network_error_scaling"]
        assert err_scaling["agent_count_hops"] == 8
        assert err_scaling["exponential_error_growth_neutralized"] is True
        assert err_scaling["error_suppression_ratio"] > 4.0

        # Turn 2: Incremental multi-session turn with new concepts + reinforced concepts
        result_t2 = bridge.execute(
            user_text=(
                "Sacred core phase plasticity and autonomous wormhole tunneling across "
                "sovereign agentic networks with hyperbolic manifold alignment."
            ),
            user_id="bryan_manifest_test",
            interaction_timestamps_sec=[110.0, 145.0, 210.0],
            persistence_dir=persist_path,
            enable_wormhole_tunneling=True,
        )
        dual_t2 = result_t2["dual_persistence_and_manifestation"]
        assert dual_t2["session_turn_count"] == 2
        assert dual_t2["has_prior_session_state"] is True
        assert dual_t2["profile_reference_healed_embedded"] is False
        assert dual_t2["active_memory_overlay_node_count"] > turn1_node_count
        assert dual_t2["active_synth_node_count"] == 2

        # Turn 3: Corrupt embedded `"personal_fibre_state"` in `memory_graph.json` on disk
        # and verify automatic self-healing from the authoritative `personal_plasticity_profile.json`
        corrupted_mem = json.loads(mem_file.read_text(encoding="utf-8"))
        corrupted_mem["personal_fibre_state"]["fibre_state_sha256"] = "0" * 64
        corrupted_mem["personal_fibre_state"]["non_battery_psi_bias_mean"] = 999.0
        mem_file.write_text(json.dumps(corrupted_mem, indent=2), encoding="utf-8")

        result_t3 = bridge.execute(
            user_id="bryan_manifest_test",
            interaction_timestamps_sec=[210.0, 260.0],
            persistence_dir=persist_path,
            enable_wormhole_tunneling=True,
        )
        dual_t3 = result_t3["dual_persistence_and_manifestation"]
        assert dual_t3["session_turn_count"] == 3
        assert dual_t3["profile_reference_healed_embedded"] is True
        assert dual_t3["dual_sync_verified"] is True


def test_13th_substrate_tool_registration_and_sandbox_execution() -> None:
    """
    Verify registration of `sol_project_personal_phase_plasticity` in `SUBSTRATE_TOOL_DECLARATIONS`
    and end-to-end execution through `SubstrateToolSandbox.execute_tool()`.
    """
    tool_names = [decl["name"] for decl in SUBSTRATE_TOOL_DECLARATIONS]
    assert "sol_project_personal_phase_plasticity" in tool_names
    assert len(SUBSTRATE_TOOL_DECLARATIONS) == 13

    sandbox = SubstrateToolSandbox(repo_root=_REPO_ROOT)
    pre_rho = [float(n["rho"]) for n in sandbox.engine.physics.nodes]
    pre_psi_bias = [float(n.get("psi_bias", 0.0)) for n in sandbox.engine.physics.nodes]

    res = sandbox.execute_tool(
        "sol_project_personal_phase_plasticity",
        {
            "user_text": (
                "The sacred core can be adjusted based on user-supplied information and data "
                "spatiality that conforms to the cycle of user engagement while maintaining "
                "phase plasticity mapped across the core from the supplied user data in order "
                "to sustain alignment toward unique user interaction and agentic system capabilities."
            ),
            "user_id": "bryan_sandbox_turn",
            "interaction_timestamps_sec": [0.0, 25.0, 70.0, 140.0],
            "session_closed": False,
        },
    )
    # Must serialize cleanly with allow_nan=False
    json.dumps(res, allow_nan=False)

    assert res["verified"] is True
    assert res["policy_status"] == "ELIGIBLE"
    assert res["cycle0_quarantined"] is False
    assert res["sacred_core_graph_immutable"] is True
    assert res["sacred_core_graph_sha256"] == SACRED_DEFAULT_GRAPH_SHA256

    # Verify engine baseline state was restored cleanly
    post_rho = [float(n["rho"]) for n in sandbox.engine.physics.nodes]
    post_psi_bias = [float(n.get("psi_bias", 0.0)) for n in sandbox.engine.physics.nodes]
    assert post_rho == pytest.approx(pre_rho, abs=1e-9)
    assert post_psi_bias == pytest.approx(pre_psi_bias, abs=1e-9)

    summary = sandbox.summarize_emergent_phenomena()
    assert summary["personal_phase_plasticity_verified"] is True
    assert summary["personal_dual_persistence_synced"] is True
    assert summary["personal_wormhole_error_suppression_ratio"] > 4.0
    assert summary["sacred_core_graph_immutable"] is True
    assert summary["sacred_core_graph_sha256"] == SACRED_DEFAULT_GRAPH_SHA256

