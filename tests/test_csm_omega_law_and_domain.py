"""
Root `sol-systems` Integration & Mathematical Law Verification Suite for the
Continuous Semantic Manifold (`CSM`) Agentic Domain Space & `Omega_CSM` Law.
"""
from __future__ import annotations

import json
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

from sol_continuum.csm_domain import (
    CSM_UNIFIED_TOOL_DECLARATIONS,
    CSMAgenticDomain,
)
from sol_continuum.reflective_domain import (
    SACRED_DEFAULT_GRAPH_SHA256,
    verify_sacred_core_graph_sha256,
)
from sol_continuum.substrate_tools import (
    SUBSTRATE_TOOL_DECLARATIONS,
    SubstrateToolSandbox,
)


def test_csm_unified_tool_schema_compression_and_backward_compatibility() -> None:
    """Verify CSM single-gateway tool compresses schema overhead by >85% while keeping all 13 legacy tools."""
    assert len(SUBSTRATE_TOOL_DECLARATIONS) == 13
    assert len(CSM_UNIFIED_TOOL_DECLARATIONS) == 1
    assert CSM_UNIFIED_TOOL_DECLARATIONS[0]["name"] == "sol_csm_domain_step"

    legacy_chars = len(json.dumps(SUBSTRATE_TOOL_DECLARATIONS, sort_keys=True))
    unified_chars = len(json.dumps(CSM_UNIFIED_TOOL_DECLARATIONS, sort_keys=True))
    compression_ratio = 1.0 - (unified_chars / legacy_chars)
    assert compression_ratio >= 0.85, f"Expected >=85% schema compression, got {compression_ratio:.2%}"


def test_csm_domain_cycle0_epistemic_reciprocity_pushback_and_cycle1_resolution() -> None:
    """
    Verify endogenous manifold questioning (`Cycle 0 QUARANTINE` when `auto_repair=False`)
    and full Bicameral Reciprocity contraction (`Cycle 1 ELIGIBLE` when `auto_repair=True`).
    """
    domain = CSMAgenticDomain(repo_root=_REPO_ROOT)

    # 1. Cycle-0 Probe (`auto_repair=False`): Manifold must quarantine and question the AI back
    c0_report = domain.run_omega_episode(
        experiment_id="exp_csm_cycle0_pushback",
        auto_repair=False,
    )
    assert c0_report.policy_status == "QUARANTINE"
    assert c0_report.cycle0_status == "QUARANTINE"
    assert c0_report.cycle1_status == "QUARANTINE"
    assert len(c0_report.epistemic_counter_questions) >= 2
    assert any("CSM_H1_TOPOLOGICAL_QUESTION" in q for q in c0_report.epistemic_counter_questions)
    assert any("CSM_MASS_SENTINEL_QUESTION" in q for q in c0_report.epistemic_counter_questions)
    assert c0_report.stage2_hodge_reciprocity["cycle0_beta_1"] >= 1
    assert c0_report.stage2_hodge_reciprocity["reconciled"] is False
    assert c0_report.allow_production_execution is False
    assert c0_report.authorized_claimed is False
    assert c0_report.sacred_core_graph_immutable is True

    # 2. Full Two-Cycle Omega_CSM Episode (`auto_repair=True`): Cycle 0 QUARANTINE -> Cycle 1 ELIGIBLE
    c1_report = domain.run_omega_episode(
        experiment_id="exp_csm_full_omega",
        auto_repair=True,
    )
    assert c1_report.policy_status == "ELIGIBLE"
    assert c1_report.cycle0_status == "QUARANTINE"
    assert c1_report.cycle1_status == "ELIGIBLE"
    assert c1_report.stage1_lifting_6d["verified"] is True
    assert c1_report.stage1_lifting_6d["spectral_6d_min_l2_distance"] >= 2.06
    assert c1_report.stage2_hodge_reciprocity["cycle0_beta_1"] >= 1
    assert c1_report.stage2_hodge_reciprocity["cycle1_beta_1"] == 0
    assert c1_report.stage2_hodge_reciprocity["cycle1_harmonic_norm"] == 0.0
    assert c1_report.stage2_hodge_reciprocity["reconciled"] is True
    assert c1_report.stage3_sigma_abc_and_backends["all_3_backends_verified"] is True
    assert c1_report.stage3_sigma_abc_and_backends["omega_csm_theorems"]["all_theorems_proved"] is True
    assert c1_report.lyapunov_trajectory["delta_v_csm"] < 0.0
    assert c1_report.lyapunov_trajectory["monotonic_contraction"] is True
    assert c1_report.stage4_edge_boundary["total_edge_events"] == 8
    assert c1_report.stage4_edge_boundary["replay_verified"] is True
    assert c1_report.allow_production_execution is False
    assert c1_report.authorized_claimed is False
    assert c1_report.core_weight_drift_l2 == 0.0
    assert c1_report.sacred_core_graph_sha256 == SACRED_DEFAULT_GRAPH_SHA256


def test_substrate_tool_sandbox_csm_gateway_dispatch_and_fail_closed(tmp_path: Path) -> None:
    """Verify `SubstrateToolSandbox.execute_tool('sol_csm_domain_step', ...)` across core modes."""
    sandbox = SubstrateToolSandbox(repo_root=_REPO_ROOT)

    ep_res = sandbox.execute_tool("sol_csm_domain_step", {"mode": "omega_episode", "auto_repair": True})
    assert ep_res["policy_status"] == "ELIGIBLE"
    assert ep_res["sacred_core_graph_immutable"] is True

    thm_res = sandbox.execute_tool("sol_csm_domain_step", {"mode": "prove_omega_theorems"})
    assert thm_res["all_theorems_proved"] is True
    assert thm_res["theorem_count"] == 3

    back_res = sandbox.execute_tool("sol_csm_domain_step", {"mode": "unified_backends"})
    assert back_res["all_backends_verified"] is True

    sup_res = sandbox.execute_tool(
        "sol_csm_domain_step",
        {
            "mode": "superposition",
            "auto_repair": True,
            "counterfactual_quench_basins": ["Basin_4_META"],
        },
    )
    assert sup_res["sigma_abc_operator"]["verified"] is True

    pp_res = sandbox.execute_tool(
        "sol_csm_domain_step",
        {
            "mode": "personal_plasticity",
            "payload": {"persistence_dir": str(tmp_path / "csm_personal_fibre")},
        },
    )
    assert pp_res["policy_status"] == "ELIGIBLE"
    assert pp_res["sacred_core_graph_immutable"] is True

    with pytest.raises(ValueError, match="Unknown CSM domain mode"):
        sandbox.execute_tool("sol_csm_domain_step", {"mode": "nonexistent_mode"})

    ok_after, sha_after = verify_sacred_core_graph_sha256(_REPO_ROOT)
    assert ok_after is True
    assert sha_after == SACRED_DEFAULT_GRAPH_SHA256
