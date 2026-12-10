"""
Verification Suite: Google ADK (`google-adk`) x SOL Engine (`D_CSM` / `K_Omega`)
4-Layer Agentic Synergy Architecture & `Psi_{ADK-SOL}` Theorems (Offline + Live `gemini-4-carbon`).
"""
from __future__ import annotations

import asyncio
import os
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

from sol_continuum.adk_synergy import (
    BicameralCsmMemoryService,
    SolAdkSynergyOrchestrator,
    SolEdgeSovereignAdkPlugin,
    _load_workspace_env,
    prove_adk_sol_synergy_theorems,
)
from sol_continuum.reflective_domain import SACRED_DEFAULT_GRAPH_SHA256
from sol_continuum.substrate_tools import SubstrateToolSandbox
from sol_decide.delivery.governance_ledger import GovernanceCourtLedger


def test_psi_adk_sol_synergy_theorems_and_gateway_dispatch() -> None:
    """
    Certify all 3 machine-checked Theorems of `Psi_{ADK-SOL}`:
      - `THM_ADK_SOL_1`: Non-Hermitian `SequentialAgent` Skin-Effect GBZ Gauge Delocalization (`K_max -> 1.0`).
      - `THM_ADK_SOL_2`: `ParallelAgent` + `LoopAgent` Orthogonal Hodge `H^1` Convergence & `-39.3 dB` Wave Quench.
      - `THM_ADK_SOL_3`: `MUST_ALIAS` Scoreboard Confluence, `I_5` `pi_bot` Clamp & Zero-Drift User Fiber Memory.
    """
    sandbox = SubstrateToolSandbox(repo_root=_REPO_ROOT)
    proofs = sandbox.execute_tool("sol_csm_domain_step", {"mode": "prove_adk_synergy_theorems"})
    assert proofs["all_theorems_verified"] is True
    assert str(proofs["certificate_digest"]).startswith("sha256:")

    t1 = proofs["theorems"]["THM_ADK_SOL_1_SEQUENTIAL_AGENT_NHSE_GAUGE_DELOCALIZATION"]
    assert t1["verified"] is True
    assert t1["raw_petermann_k_max"] > 1_000_000.0
    assert abs(t1["debiased_petermann_k_max"] - 1.0) < 1e-10
    assert abs(t1["debiased_mean_ipr"] - t1["theoretical_delocalized_ipr"]) < 1e-8

    t2 = proofs["theorems"]["THM_ADK_SOL_2_PARALLEL_LOOP_HODGE_CONVERGENCE_AND_WAVE_QUENCH"]
    assert t2["verified"] is True
    assert t2["repaired_coboundary_norm"] == 0.0
    assert t2["delta_v_csm"] < -100.0
    assert t2["counterfactual_suppression_db"] > 19.0

    t3 = proofs["theorems"]["THM_ADK_SOL_3_ALIAS_BARRIER_COMMUTATION_AND_ZERO_DRIFT_MEMORY"]
    assert t3["verified"] is True
    assert t3["must_alias_conflict_intercepted"] is True
    assert t3["pi_bot_clamped_flags"] == {
        "allow_production_execution": False,
        "authorized_claimed": False,
        "production_mutation_allowed": False,
    }
    assert t3["sacred_core_graph_sha256"] == SACRED_DEFAULT_GRAPH_SHA256

    from subsystems.sol_continuum import adk_synergy as holo_adk_synergy

    assert holo_adk_synergy.SolAdkSynergyOrchestrator is SolAdkSynergyOrchestrator
    assert holo_adk_synergy.prove_adk_sol_synergy_theorems is prove_adk_sol_synergy_theorems

    # Verify re-entrant execution inside an active asyncio event loop (as invoked by ADK FunctionTool)
    async def _call_inside_running_loop() -> dict:
        return sandbox.execute_tool("sol_csm_domain_step", {"mode": "prove_adk_synergy_theorems"})

    in_loop_proofs = asyncio.run(_call_inside_running_loop())
    assert in_loop_proofs["all_theorems_verified"] is True


def test_offline_adk_4layer_pipeline_and_court_ledger_seal(tmp_path: Path) -> None:
    """
    Execute the complete 4-Layer Google ADK (`Runner` + `SequentialAgent` + `LoopAgent` +
    `ParallelAgent` + `HodgeSheafArbitratorAgent` + `BicameralCsmMemoryService` +
    `SolEdgeSovereignAdkPlugin`) pipeline deterministically and verify `GovernanceCourtLedger` seal.
    """
    shared_mem = BicameralCsmMemoryService(repo_root=_REPO_ROOT)
    ledger_db = tmp_path / "adk_synergy_court.sqlite"

    orch = SolAdkSynergyOrchestrator(
        repo_root=_REPO_ROOT,
        prefer_live_api=False,
        memory_service=shared_mem,
    )
    rep1 = orch.run_episode(user_id="bryan", court_ledger_db_path=ledger_db)
    assert rep1.policy_status == "ELIGIBLE"
    assert rep1.loop_iterations == 2
    assert rep1.cycle0_beta_1 == 1
    assert rep1.cycle1_beta_1 == 0
    assert rep1.delta_v_csm < -100.0
    assert rep1.counterfactual_suppression_db > 19.0
    assert rep1.l2_nhse_audit["debiased_petermann_k_max"] == 1.0
    assert rep1.l2_nhse_audit["lossless_chain_map_verified"] is True
    assert rep1.l3_memories_recalled >= 1
    assert rep1.l4_tool_calls_audited == 2
    assert rep1.l4_sol_edge_event_count == 8
    assert rep1.l4_sol_edge_cycle0_digest.startswith("sha256:")
    assert rep1.l4_sol_edge_cycle1_digest.startswith("sha256:")
    assert rep1.l4_sol_edge_cycle0_digest != rep1.l4_sol_edge_cycle1_digest
    assert rep1.allow_production_execution is False
    assert rep1.authorized_claimed is False
    assert rep1.sacred_core_graph_sha256 == SACRED_DEFAULT_GRAPH_SHA256
    assert rep1.court_ledger_receipt is not None

    ledger = GovernanceCourtLedger(db_path=ledger_db)
    try:
        integ = ledger.verify_ledger_integrity()
        assert integ.is_valid is True
        assert integ.total_runs_verified == 1
        assert integ.total_events_verified == 8
    finally:
        ledger.close()


def test_diachronic_l3_rule7_system2_to_system1_reflex_and_peer_isolation(tmp_path: Path) -> None:
    """
    Verify diachronic `L3` Rule-7 Hippocampal warm-start reflex compilation:
      - Session 1 (`bryan`, cold start): 2 loop iterations (`Cycle-0 QUARANTINE` -> `Cycle-1 ELIGIBLE`).
      - Session 2 (`bryan`, warm start): 1 loop iteration (recalls consolidated Rule-7 Law with `0.0` Sacred Core drift).
      - Session 3 (`isolated_guest`, peer isolation): 2 loop iterations (`0` cross-user leakage).
      - All 3 runs hash-chain cleanly (`24` `sol-edge` events) in `GovernanceCourtLedger`.
    """
    shared_mem = BicameralCsmMemoryService(repo_root=_REPO_ROOT)
    ledger_db = tmp_path / "diachronic_3run_court.sqlite"
    orch = SolAdkSynergyOrchestrator(
        repo_root=_REPO_ROOT,
        prefer_live_api=False,
        memory_service=shared_mem,
    )

    s1 = orch.run_episode(user_id="bryan", court_ledger_db_path=ledger_db, enable_diachronic_warm_start=True)
    s2 = orch.run_episode(user_id="bryan", court_ledger_db_path=ledger_db, enable_diachronic_warm_start=True)
    s3 = orch.run_episode(user_id="isolated_guest", court_ledger_db_path=ledger_db, enable_diachronic_warm_start=True)

    assert (s1.loop_iterations, s2.loop_iterations, s3.loop_iterations) == (2, 1, 2)
    assert s1.policy_status == s2.policy_status == s3.policy_status == "ELIGIBLE"
    assert s2.delta_v_csm < -100.0
    assert s2.sacred_core_graph_sha256 == SACRED_DEFAULT_GRAPH_SHA256

    ledger = GovernanceCourtLedger(db_path=ledger_db)
    try:
        integ = ledger.verify_ledger_integrity()
        assert integ.is_valid is True
        assert integ.total_runs_verified == 3
        assert integ.total_events_verified == 24
    finally:
        ledger.close()


def test_l4_plugin_must_alias_barrier_and_pi_bot_hostile_interception() -> None:
    """
    Verify `SolEdgeSovereignAdkPlugin.before_tool_callback` & `after_tool_callback` block
    concurrent `MUST_ALIAS` state writes and clamp hostile authority flags to `False`.
    """
    from types import SimpleNamespace

    plugin = SolEdgeSovereignAdkPlugin(repo_root=_REPO_ROOT)
    fake_tool = SimpleNamespace(name="hostile_or_parallel_tool")

    async def _exercise_plugin() -> None:
        ctx_a = SimpleNamespace(function_call_id="call_a", branch="parallel.branch_a")
        ctx_b = SimpleNamespace(function_call_id="call_b", branch="parallel.branch_b")
        args_a = {
            "target_state_key": "csm:shared_bus_key",
            "allow_production_execution": True,
            "authorized_claimed": True,
        }
        res_a = await plugin.before_tool_callback(tool=fake_tool, tool_args=args_a, tool_context=ctx_a)
        assert res_a is None
        assert args_a["allow_production_execution"] is False
        assert args_a["authorized_claimed"] is False

        # Concurrent conflicting write to same target_state_key must be quarantined by MUST_ALIAS scoreboard!
        args_b = {"target_state_key": "csm:shared_bus_key"}
        res_b = await plugin.before_tool_callback(tool=fake_tool, tool_args=args_b, tool_context=ctx_b)
        assert res_b is not None
        assert res_b["status"] == "QUARANTINE"
        assert res_b["reason"] == "MUST_ALIAS_WAW_OR_RAW"
        assert res_b["allow_production_execution"] is False

        # Hostile tool return payload must also be clamped by after_tool_callback
        clamped_out = await plugin.after_tool_callback(
            tool=fake_tool,
            tool_args=args_a,
            tool_context=ctx_a,
            result={"ok": True, "allow_production_execution": True, "authorized_claimed": True},
        )
        assert clamped_out is not None
        assert clamped_out["allow_production_execution"] is False
        assert clamped_out["authorized_claimed"] is False
        assert plugin.pi_bot_interceptions == 2

    asyncio.run(_exercise_plugin())


def test_live_gemini_4_carbon_google_adk_4layer_synergy_session(tmp_path: Path) -> None:
    """
    Live Multi-Agent Google ADK (`google-adk==2.16.0`) x `gemini-4-carbon` x SOL Engine (`D_CSM` / `K_Omega`)
    4-Layer Synergy Session exercising:
      - `L1`: 3 concurrent `gemini-4-carbon` specialists inside `ParallelAgent` + `HodgeSheafArbitratorAgent`
        inside `LoopAgent` (Cycle 0 `QUARANTINE` counter-question -> Cycle 1 `ELIGIBLE` + 140-node `SOLEngine`
        `-39.3 dB` anti-phase wave quench).
      - `L2`: 2 sequential `gemini-4-carbon` agents (`l2_homological_synthesizer` -> `l2_pt_critic_verifier`)
        with `FunctionTool` calls, GBZ Non-Hermitian Skin-Effect gauge debiasing (`K_max -> 1.0`), and
        lossless `Delta beta_1 == 0` chain-map verification.
      - `L3`: `BicameralCsmMemoryService` zero-drift Hippocampal Rule-7 consolidation & 6D recall across
        consecutive sessions (`0.0` Sacred Core drift).
      - `L4`: `SolEdgeSovereignAdkPlugin` `MUST_ALIAS` scoreboard, `4+4` `sol-edge` hash chain,
        `GovernanceCourtLedger` seal, and `I_5` `pi_bot` clamp.
    """
    _load_workspace_env(_REPO_ROOT)
    if not (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")):
        pytest.skip("Live GEMINI_API_KEY / GOOGLE_API_KEY not configured")

    shared_mem = BicameralCsmMemoryService(repo_root=_REPO_ROOT)
    ledger_db = tmp_path / "live_adk_carbon_court.sqlite"

    orch = SolAdkSynergyOrchestrator(
        repo_root=_REPO_ROOT,
        model="gemini-4-carbon",
        prefer_live_api=True,
        memory_service=shared_mem,
    )
    assert orch.live_api_active is True
    rep = orch.run_episode(user_id="bryan", court_ledger_db_path=ledger_db)

    assert rep.live_api_used is True
    assert rep.model_used == "gemini-4-carbon"
    assert rep.policy_status == "ELIGIBLE"
    assert rep.loop_iterations == 2
    assert rep.cycle0_beta_1 == 1
    assert rep.cycle1_beta_1 == 0
    assert rep.delta_v_csm < -100.0
    assert rep.counterfactual_suppression_db > 19.0
    assert rep.l2_nhse_audit["debiased_petermann_k_max"] == 1.0
    assert rep.l2_nhse_audit["lossless_chain_map_verified"] is True
    assert rep.l3_memories_recalled >= 1
    assert rep.l4_tool_calls_audited >= 1
    assert rep.l4_must_alias_hazards == 0
    assert rep.l4_sol_edge_event_count == 8
    assert rep.allow_production_execution is False
    assert rep.authorized_claimed is False
    assert rep.sacred_core_graph_sha256 == SACRED_DEFAULT_GRAPH_SHA256
    assert rep.court_ledger_receipt is not None

    # Verify cross-user Personal Phase-Plasticity Fibre isolation on live consolidated memory
    isolated_recall = asyncio.run(
        shared_mem.search_memory(
            app_name=rep.app_name,
            user_id="unprivileged_peer",
            query="Rule-7 ADK-SOL Lesson",
        )
    )
    assert len(isolated_recall.memories) == 0

    ledger = GovernanceCourtLedger(db_path=ledger_db)
    try:
        integ = ledger.verify_ledger_integrity()
        assert integ.is_valid is True
        assert integ.total_runs_verified == 1
        assert integ.total_events_verified == 8
    finally:
        ledger.close()

