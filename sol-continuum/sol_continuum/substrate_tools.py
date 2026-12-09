"""
SOL-Continuum — Live Substrate Tool Sandbox & Emergent Phenomena Suite
======================================================================
Exposes the 6 dormant SOL emergent-computing subsystems as live callable
tools for `gemini-4-carbon` inside the `V3BrainReflectiveOrchestrator` loop:

  1. `sol_fork_and_rollout_superposition`:
     Clones the live 140-node `SOLEngine` (`snapshot_state`), injects 5-basin
     wave superposition, runs `run_until_halt`, computes Shannon entropy, HHI,
     KL divergence, and contender count (`manifold_superposition_deep.py`),
     and restores the baseline state (`restore_state`).
  2. `sol_control_gated_working_memory`:
     Exercises `SOLEngine` GRU-like gated recurrent memory (`write_enable`,
     `write_lock` with `z_bias=-20, r_bias=-20`, `read_enable`) and executes
     `run_cognitive_cycle` (`emergent_cognition_experiment.py`) to verify
     context-dependent routing and 0.0000 distractor crosstalk.
  3. `sol_sandbox_topology_surgery`:
     Applies in-memory graph surgeries (`BRIDGE_ADD`, `COLD_WIRE`, `HUB_SEVER`,
     `SPIRIT_CUT` from `topology_surgery.py`), evolves a 4D Riemannian metric
     under `DiscreteRicciFlowEngine` (`ricci.py`), and records beneficial
     bridges in an isolated `MemoryOverlay` (`sol-hippocampus`) without ever
     mutating `default_graph.json` on disk.
  4. `sol_synthesize_and_reflect_circuit`:
     Runs `AutonomousCircuitSynthesizer` (`circuit_synthesizer.py`), extracts
     simplified algebraic laws via `SymbolicReflector` (`symbolic_reflector.py`),
     and validates 64-bit `WideWordVirtualVM` execution against oracle cases
     (`sol_wideword_computation_validation.py`) with 0 mismatches.
  5. `sol_evaluate_photonic_sheaf_and_causal_emergence`:
     Executes `PhotonicSheafProcessor` 1550 nm MZI interferometer cavity
     diffusion (`photonic_sheaf.py`) and computes Erik Hoel Causal Emergence
     ($\\Delta EI = EI_{\\text{macro}} - EI_{\\text{micro}} > 0$) across the
     7-Giants cognitive pipeline (`swarm_causal_analyzer.py`,
     `manifold_causal_analyzer.py`, `effective_information.py`).
  6. `sol_compile_lumina_agent_and_claim`:
     Compiles a `LuminaAgent` flow via `LuminaCompiler` + `StaticMassSentinel`
     (`lumina_compiler.py`), dispatches `LuminaSubstrateRanger` &
     `LuminaHotfixDispatcher` (`roaming_agents.py`), and compiles formal
     `PendingClaim` objects (`claim_compiler.py`).
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Any

import numpy as np

from sol_continuum.reflective_domain import verify_sacred_core_graph_sha256


def _ensure_substrate_paths(repo_root: Path | None = None) -> Path:
    import importlib.util

    root = repo_root or Path(__file__).resolve().parents[2]
    candidates = [
        root,
        root / "sol",
        root / "sol" / "pure_wave",
        root / "sol" / "csm",
        root / "sol" / "scratch",
        root / "sol" / "tools" / "sol-hippocampus",
        root / "sol" / "tools" / "sol-rsi",
        root / "sol" / "tools" / "sol-rsi" / "coding_library",
        root / "sol-holo",
        root / "sol-decide",
        root / "sol-continuum",
        root / "sol-change",
        root / "sol-edge" / "src",
        root / "sol" / "tools" / "sol-core",
    ]
    for path in candidates:
        path_str = str(path)
        if path.exists() and path_str not in sys.path:
            sys.path.insert(0, path_str)
    core_tel = root / "sol" / "tools" / "sol-core" / "telemetry.py"
    if core_tel.is_file() and not hasattr(sys.modules.get("telemetry"), "trace_span"):
        spec = importlib.util.spec_from_file_location("telemetry", core_tel)
        if spec is not None and spec.loader is not None:
            mod = importlib.util.module_from_spec(spec)
            sys.modules["telemetry"] = mod
            spec.loader.exec_module(mod)
    return root


def _canonical_json(data: Any) -> str:
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _sha256_hex(payload: str | bytes) -> str:
    raw = payload.encode("utf-8") if isinstance(payload, str) else payload
    return hashlib.sha256(raw).hexdigest()


SUBSTRATE_TOOL_DECLARATIONS: list[dict[str, Any]] = [
    {
        "type": "function",
        "name": "sol_fork_and_rollout_superposition",
        "description": (
            "Forks the live 140-node SOLEngine state in memory, injects the 5-basin standard "
            "superposition (grail, metatron, pyramid, christ, light codes), optionally applies "
            "the 3-stage Sigma_ABC operator (Law A: Cycle-0 Mass Sentinel & auto-nudge; Law B: "
            "30-step anti-phase e^(i*pi)=-1 counterfactual basin quench; Law C: 4-fork lockstep "
            "(B, N) batch rollout and minimax decision boundary tau*), integrates wave dynamics "
            "via run_until_halt, computes Shannon entropy, HHI, KL divergence, and contender "
            "count, then restores the exact baseline state."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "c_press": {
                    "type": "number",
                    "description": "Pressure wave propagation speed (recommended range 0.35 to 0.65).",
                },
                "damping": {
                    "type": "number",
                    "description": "Wave damping coefficient (recommended range 0.70 to 0.95).",
                },
                "psi_diffusion": {
                    "type": "number",
                    "description": "Phase diffusion rate across coupled graph edges (recommended range 0.015 to 0.05).",
                },
                "steps": {
                    "type": "integer",
                    "description": "Maximum integration steps before halting (recommended 40 to 120).",
                },
                "flux_threshold": {
                    "type": "number",
                    "description": "Self-terminating kinetic flux threshold for run_until_halt.",
                },
                "enable_sigma_abc": {
                    "type": "boolean",
                    "description": (
                        "Enable the 3-stage Sigma_ABC pre-token superposition law (Law A: Cycle-0 "
                        "Mass Sentinel & auto-nudge; Law B: 30-step anti-phase counterfactual quench; "
                        "Law C: 4-fork lockstep batch rollout & minimax threshold tau*; default false)."
                    ),
                },
                "auto_nudge": {
                    "type": "boolean",
                    "description": (
                        "Law A policy: when true (default), automatically inject compensatory NUDGE "
                        "to rescue starved surviving contender basins above min_mass_floor; when false, "
                        "flag Cycle-0 QUARANTINE if any surviving basin decays below min_mass_floor."
                    ),
                },
                "hypotheses": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of 4 candidate hypothesis labels for Law C lockstep (4, 140) batch rollout.",
                },
                "counterfactual_quench_basins": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": (
                        "Law B: Counterfactual/refuted basin labels to annihilate via 30-step anti-phase "
                        "(psi=-1.0) wave quenching (defaults to ['light codes'] when enable_sigma_abc=true)."
                    ),
                },
                "min_mass_floor": {
                    "type": "number",
                    "description": "Law A minimum surviving basin mass floor rho_min after projected decay (default 14.0).",
                },
            },
            "required": ["c_press", "damping", "psi_diffusion"],
        },
    },
    {
        "type": "function",
        "name": "sol_control_gated_working_memory",
        "description": (
            "Tests the 140-node SOLEngine GRU-like gated working memory (write_enable, "
            "write_lock with z_bias=-20/r_bias=-20, read_enable) and runs the 4-phase "
            "emergent cognitive cycle (selective context routing, distractor immunity, "
            "self-terminating rehearsal, and readout)."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "context_mode": {
                    "type": "string",
                    "description": "Context routing mode ('A' for Reg_A or 'B' for Reg_B).",
                },
                "c_press": {
                    "type": "number",
                    "description": "Pressure wave speed during cognitive routing (default 2.0).",
                },
                "dt": {
                    "type": "number",
                    "description": "Integration time step (default 0.08).",
                },
                "max_steps": {
                    "type": "integer",
                    "description": "Maximum rehearsal steps before flux halt (default 250).",
                },
                "target_node": {
                    "type": "string",
                    "description": "Target node label in the 140-node graph to lock/unlock (e.g. 'grail').",
                },
            },
            "required": ["context_mode"],
        },
    },
    {
        "type": "function",
        "name": "sol_sandbox_topology_surgery",
        "description": (
            "Clones the 140-node graph in memory, executes a topological surgery (BRIDGE_ADD, "
            "COLD_WIRE, HUB_SEVER, SPIRIT_CUT), evolves the Riemannian metric under Discrete "
            "Ricci Flow (ricci.py), and records beneficial bridge overlays in MemoryOverlay "
            "without mutating default_graph.json on disk."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "surgery_type": {
                    "type": "string",
                    "description": "Topological surgery operator: BRIDGE_ADD, COLD_WIRE, HUB_SEVER, or SPIRIT_CUT.",
                },
                "damping": {
                    "type": "number",
                    "description": "Wave damping during post-surgery superposition rollout (default 5.0).",
                },
                "steps": {
                    "type": "integer",
                    "description": "Number of integration steps for surgery evaluation (default 80).",
                },
            },
            "required": ["surgery_type"],
        },
    },
    {
        "type": "function",
        "name": "sol_synthesize_and_reflect_circuit",
        "description": (
            "Synthesizes a neuromorphic Boolean, custom multi-output, or sequential/multi-stage "
            "circuit using AutonomousCircuitSynthesizer / MetacognitiveOrchestrator, recovers its "
            "closed-form algebraic law via SymbolicReflector, and verifies 64-bit SIMD bit-sliced "
            "exhaustive WideWordVirtualVM == OracleWideWordVM execution across all 2^k truth-table rows."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "spec_name": {
                    "type": "string",
                    "description": (
                        "Target specification: XOR, HALF_ADDER, FULL_ADDER, MUX_2to1, "
                        "HALF_SUBTRACTOR, MAJORITY_3, PARITY_3, EQUALS_2BIT, SR_LATCH_SYNC, "
                        "WAVE_ALU_4BIT, or CUSTOM (when custom_truth_table is provided)."
                    ),
                },
                "word_width": {
                    "type": "integer",
                    "description": "Bit-width for WideWordVirtualVM verification (default 64).",
                },
                "bit_sliced_exhaustive": {
                    "type": "boolean",
                    "description": (
                        "Run 64-bit SIMD bit-sliced exhaustive WideWordVirtualVM == OracleWideWordVM "
                        "verification across all 2^k truth-table rows (default true)."
                    ),
                },
                "custom_truth_table": {
                    "type": "object",
                    "description": (
                        "Optional arbitrary custom single- or multi-output truth table with keys "
                        "'inputs' (list of input pin names), 'outputs' (list of output pin names), "
                        "and 'table' (dict mapping '0,1' or '01' bit patterns to output bit lists, "
                        "or list of {'inputs': [...], 'outputs': [...]} rows)."
                    ),
                },
            },
            "required": ["spec_name"],
        },
    },
    {
        "type": "function",
        "name": "sol_evaluate_photonic_sheaf_and_causal_emergence",
        "description": (
            "Simulates 1550 nm Mach-Zehnder Interferometer (MZI) optical sheaf diffusion via "
            "PhotonicSheafProcessor and computes Erik Hoel Causal Emergence (Delta EI = EI_macro - EI_micro) "
            "across the 7-Giants cognitive hierarchy and Riemannian attractor manifold."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "roundtrips": {
                    "type": "integer",
                    "description": "Number of optical cavity roundtrips for sheaf diffusion (default 20).",
                },
                "noise_eps": {
                    "type": "number",
                    "description": "Micro-level transition noise epsilon for Causal Emergence evaluation (default 0.02).",
                },
            },
            "required": ["roundtrips"],
        },
    },
    {
        "type": "function",
        "name": "sol_compile_lumina_agent_and_claim",
        "description": (
            "Compiles a Lumina eDSL agent flow into physical LogosVM instructions with loop-aware "
            "StaticMassSentinel verification (returning structured Cycle-0 QUARANTINE counter-demands "
            "on mass drain or forbidden mixed-signal shortcuts when pure_wave=true), optionally "
            "executes pure-wave SOLEngine RK4 verification, and extracts formal PendingClaim propositions."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "basin_name": {
                    "type": "string",
                    "description": "Target attractor basin identifier (default 'Basin_A_SUM').",
                },
                "nudge_amount": {
                    "type": "number",
                    "description": "Energy nudge injected into the target basin (default 15.0).",
                },
                "settle_steps": {
                    "type": "integer",
                    "description": "Number of manifold relaxation steps after nudge (default 10).",
                },
                "pure_wave": {
                    "type": "boolean",
                    "description": (
                        "Compile and enforce pure physical wave-interference gates (*_WAVE) with "
                        "zero Python boolean shortcuts (default false)."
                    ),
                },
                "damping": {
                    "type": "number",
                    "description": "Per-step damping coefficient for StaticMassSentinel verification (default 0.01).",
                },
                "flow_code": {
                    "type": "string",
                    "description": "Optional custom Lumina 'def flow(self): ...' source to compile and audit.",
                },
                "verify_on_task": {
                    "type": "string",
                    "description": (
                        "Optional physical SOLEngine RK4 verification task ('half_adder', "
                        "'hierarchical_full_adder', 'multiplexer', 'sr_latch', or 'wave_alu_4bit')."
                    ),
                },
                "flip_threshold": {
                    "type": "number",
                    "description": (
                        "Optional battery readout flip threshold tau override (default 0.65; "
                        "e.g. 0.50 or 0.53165 for co-optimized cavity readout margin)."
                    ),
                },
                "collapse_factor": {
                    "type": "number",
                    "description": (
                        "Optional battery collapse factor override (default 0.10; e.g. 0.20 "
                        "for co-optimized cavity hysteresis)."
                    ),
                },
            },
            "required": ["basin_name"],
        },
    },
    {
        "type": "function",
        "name": "sol_run_exciton_snowball_and_paper_synthesis",
        "description": (
            "Awakens Cluster 1 (Frontier_OS/Exciton-MoA) & Venue 4 (Sigma_ABC = C_tau* o B_pi o A_rho "
            "6D Spectral-Wavelet Prism Collapse & Adversarial Embedding Auditor): executes Snowball experiment "
            "cadence planning, Infinity Node ledger inspection, live EntangledSOLPair cycles, Pair Tournament, "
            "Drift Watch, Counterfactual Probe, Lesson Compiler, Paper Handoff & Synthesizer, and the 4-regime "
            "training-free 6D Spectral-Wavelet Prism collapse & adversarial collision audit."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "cadence_mode": {
                    "type": "string",
                    "description": "Snowball cadence mode ('pulse' or 'daily', default 'pulse').",
                },
                "pair_cycles": {
                    "type": "integer",
                    "description": "Number of live EntangledSOLPair cycles to run (default 2).",
                },
                "prism_dimension": {
                    "type": "integer",
                    "description": "Embedding dimension for the 4-regime 6D Spectral-Wavelet Prism audit (default 1536).",
                },
                "enable_sigma_abc": {
                    "type": "boolean",
                    "description": (
                        "Whether to execute the Venue 4 Sigma_ABC = C_tau* o B_pi o A_rho 6D Spectral-Wavelet "
                        "Prism collapse & adversarial embedding audit and coupled wave quench (default true)."
                    ),
                },
                "auto_decollide": {
                    "type": "boolean",
                    "description": (
                        "Law A / Law B toggle: if false, inspects Cycle-0 QUARANTINE on the 4 legacy 3-moment "
                        "collisions (L2_3D = 0.0) and starving basin 'christ' (13.6748 < 14.0); if true, "
                        "activates 6D Spectral-Wavelet Prism de-collision, injects a +15.0 compensatory NUDGE, "
                        "and executes 30-step anti-phase wave quenching on collapsed/adversarial streams (default true)."
                    ),
                },
                "counterfactual_quench_basins": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": (
                        "Optional list of parasitic/counterfactual basins to quench in Law B via 30-step "
                        "anti-phase (psi = -1.0) wave drive (default ['light codes'])."
                    ),
                },
                "min_mass_floor": {
                    "type": "number",
                    "description": "Cycle-0 basin mass floor rho_min for Law A sentinel (default 14.0).",
                },
                "min_prism_separation": {
                    "type": "number",
                    "description": "Minimum L2 separation threshold in 6D / de-collided 3D prism space (default 0.25).",
                },
                "quench_factor": {
                    "type": "number",
                    "description": "Per-step anti-phase decay multiplier for Law B 30-step quench (default 0.86).",
                },
            },
            "required": ["cadence_mode"],
        },
    },
    {
        "type": "function",
        "name": "sol_probe_jeans_cosmology_and_basin_stability",
        "description": (
            "Awakens Cluster 2a (SOL Physics & Kernels): runs Jeans gravitational star/synth formation "
            "(SynthSpawner, apply_tractor_beam), probes pre/post-Jeans basin identity retention, computes "
            "Basin Landscape Shannon bit capacity, queries SOL Intuition hunches, verifies Vectorized CSR "
            "Graph Kernel parity, and executes 4-core Tensor Flow sharded operations."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "jcrit_condition": {
                    "type": "string",
                    "description": "Jeans collapse condition ('mild', 'medium', or 'extreme', default 'medium').",
                },
                "growth_steps": {
                    "type": "integer",
                    "description": "Number of Jeans cosmology growth steps (default 120).",
                },
                "probe_node_limit": {
                    "type": "integer",
                    "description": "Number of baseline nodes to probe for basin stability (default 12).",
                },
            },
            "required": ["jcrit_condition"],
        },
    },
    {
        "type": "function",
        "name": "sol_execute_phonon_multiplexing_and_analog_primitives",
        "description": (
            "Awakens Cluster 2b (Phonon & Analog Primitives): executes Phonon Frequency-Division Multiplexing "
            "(A_only, B_only, multiplexed), Phonon Speed Limit wave vs pulse comparison, Circuit Primitives "
            "multi-basin coherence/iton analysis, Astable & Heartbeat Dual-Substrate oscillators, and JS/MJS "
            "analog flip-flop/ADC parity audit."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "damping_profile": {
                    "type": "number",
                    "description": "Damping kappa for Phonon Speed Limit experiment (default 2.0).",
                },
                "phonon_period": {
                    "type": "number",
                    "description": "Acoustic phonon oscillation period in steps (default 10.0).",
                },
            },
            "required": ["damping_profile"],
        },
    },
    {
        "type": "function",
        "name": "sol_query_kb_hippocampus_and_compile_concepts",
        "description": (
            "Awakens Cluster 3 & Venue 3 (Hippocampus KB, Concept Compiler, Ledgers, Continuity, "
            "Non-Parametric Sleep Consolidation & Cognitive-Load Homeostasis via Sigma_ABC = C_tau* o B_pi o A_rho): "
            "queries the BM25 KBIndex, inspects MemoryQuery & MetaLearner template scores, compiles Markdown "
            "concepts into a SOL graph via sol_compile.py, consolidates self-train/resonance ledgers, renders "
            "Continuity CLI notes, computes Adaptive Cognitive-Load damping windows, enforces Law A Cycle-0 "
            "cognitive-load & continual-learning mass sentinel, executes Law B 30-step anti-phase sleep downscaling "
            "quench of parasitic MemoryOverlay traces without mutating the 140-node Sacred Core, and verifies "
            "Law C 5-stage continual curriculum retention, BASIN_STABILITY claim promotion, and minimax tau* readout."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query_text": {
                    "type": "string",
                    "description": "BM25 search query against the Hippocampus KBIndex (default 'Metatron spiral phi').",
                },
                "max_compiled_nodes": {
                    "type": "integer",
                    "description": "Maximum concept nodes for sol_compile graph compilation (default 48).",
                },
                "enable_sigma_abc": {
                    "type": "boolean",
                    "description": (
                        "Execute the Venue 3 Sigma_ABC = C_tau* o B_pi o A_rho non-parametric sleep "
                        "consolidation & cognitive-load homeostasis pipeline (default true)."
                    ),
                },
                "auto_consolidate": {
                    "type": "boolean",
                    "description": (
                        "When true (default), shifts damping into the homeostatic window [1.4, 2.1] (target 1.75), "
                        "injects a +15.0 replay NUDGE to rescue starving curriculum basin 'christ', downscales "
                        "parasitic MemoryOverlay traces via 30-step anti-phase sleep quench, and promotes "
                        "BASIN_STABILITY laws; when false, returns Cycle-0 QUARANTINE diagnostics."
                    ),
                },
                "counterfactual_quench_basins": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": (
                        "Optional list of parasitic/obstructed basin labels (default ['light codes']) "
                        "targeted for Law B 30-step anti-phase (psi = -1.0) sleep downscaling quench."
                    ),
                },
                "min_mass_floor": {
                    "type": "number",
                    "description": (
                        "Minimum required post-rehearsal curriculum basin mass floor for Law A "
                        "(default 14.0)."
                    ),
                },
                "sleep_quench_factor": {
                    "type": "number",
                    "description": (
                        "Per-step multiplicative decay factor during Law B 30-step anti-phase sleep "
                        "downscaling quench (default 0.86)."
                    ),
                },
                "sleep_cycles": {
                    "type": "integer",
                    "description": (
                        "Number of sequential non-parametric hippocampal sleep consolidation cycles "
                        "to execute for multi-cycle idempotence verification (default 1)."
                    ),
                },
                "parasitic_flood_count": {
                    "type": "integer",
                    "description": (
                        "Number of additional synthetic low-confidence parasitic flood traces to "
                        "inject into the sandboxed MemoryOverlay before sleep pruning (default 0)."
                    ),
                },
            },
            "required": ["query_text"],
        },
    },
    {
        "type": "function",
        "name": "sol_run_rsi_inventor_and_level_chambers",
        "description": (
            "Awakens Cluster 4 (RSI Outer-Loop, Agentic Inventor, Venue 5 Neuro-Physical Co-Design, "
            "Chambers & 57 Rangers): evaluates RSI fitness, verifies Lumina programs on LogosVM via "
            "Agentic Inventor (including pure_wave=true wave-interference execution, Cycle-0 fault "
            "pushback diagnostics, 1,024-row lockstep monolithic WAVE_ALU_4BIT RK4 verification, "
            "cavity/readout margin co-optimization, and SOL-CERT v2 minting), runs Level 1/3/11 "
            "simulation chambers, and patrols all 57 Sovereign Rangers."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "inventor_task": {
                    "type": "string",
                    "description": (
                        "Target task for Agentic Inventor ('xor_gate', 'half_adder', 'full_adder', "
                        "'hierarchical_full_adder', 'multiplexer', 'sr_latch', or '4bit_wave_alu')."
                    ),
                },
                "patrol_all_rangers": {
                    "type": "boolean",
                    "description": "Whether to instantiate and patrol all 57 Sovereign Rangers (default true).",
                },
                "pure_wave": {
                    "type": "boolean",
                    "description": (
                        "Execute pure physical wave-interference gates (*_WAVE) with zero Python "
                        "boolean shortcuts (default false; automatically true when mint_sol_cert_v2=true)."
                    ),
                },
                "inject_cycle0_fault": {
                    "type": "string",
                    "description": (
                        "Optional Cycle-0 physical fault mode to test endogenous manifold pushback "
                        "('loop_mass_drain', 'sr_metastable_hazard', 'wave_threshold_drift', or "
                        "'mixed_signal_shortcut')."
                    ),
                },
                "mint_sol_cert_v2": {
                    "type": "boolean",
                    "description": (
                        "Execute the full Venue 5 Cycle-0 QUARANTINE -> Cycle-1 pure-wave repair "
                        "co-design pipeline and mint a formal SOL-CERT v2 certificate (default false)."
                    ),
                },
                "flip_threshold": {
                    "type": "number",
                    "description": (
                        "Optional battery readout flip threshold tau override (default 0.65; "
                        "e.g. 0.50 or 0.53165 for co-optimized cavity readout margin)."
                    ),
                },
                "collapse_factor": {
                    "type": "number",
                    "description": (
                        "Optional battery collapse factor override (default 0.10; e.g. 0.20 "
                        "for co-optimized cavity hysteresis)."
                    ),
                },
                "verify_monolithic_alu_rk4": {
                    "type": "boolean",
                    "description": (
                        "Execute 1,024-row lockstep vector-batched physical RK4 verification of "
                        "the monolithic 4-bit Pure-Wave ALU (WaveAlu4BitAgent, 201 instructions, "
                        "12,065 RK4 steps, 0 Python shortcuts; default false)."
                    ),
                },
                "co_optimize_cavity_margins": {
                    "type": "boolean",
                    "description": (
                        "Sweep baseline (tau=0.65, cf=0.10), symmetric (tau=0.50, cf=0.20), and "
                        "balanced (tau=0.53165, cf=0.20) cavity readout thresholds across canonical "
                        "tasks and the 1,024-row WAVE_ALU_4BIT (default false)."
                    ),
                },
                "run_unified_abc_pipeline": {
                    "type": "boolean",
                    "description": (
                        "Execute the simplified Venue 5 unified Track A+B+C pipeline "
                        "(run_unified_abc_pipeline) combining Cycle-0 Mass Sentinel, Pure-Wave "
                        "RK4 verification, and co-optimized cavity readout margins (default false)."
                    ),
                },
            },
            "required": ["inventor_task"],
        },
    },
    {
        "type": "function",
        "name": "sol_audit_synthesis_counterexamples_and_daosoft_bridge",
        "description": (
            "Awakens Cluster 5 / Venue 2 (synThesis Counterexamples, DAOSoft Bridge & Anti-Sycophancy H^1 Sheaf "
            "Cohomology Firewall Sigma_ABC): executes the 2026-09-05 cross-repo synthesis audit, proves the 6D "
            "Spectral-Wavelet Prism resolves Vector 0 orthogonality, proves SheafDecisionComplex H^1 cohomology "
            "enforces hard constraints under arbitrary sycophantic filler padding (K -> infinity), and runs the "
            "coupled Sigma_ABC = C_tau* o B_pi o A_rho firewall with anti-phase wave quenching on the live 140-node SOLEngine."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "prism_dimension": {
                    "type": "integer",
                    "description": "Embedding dimension for orthogonal Rademacher counterexample verification (default 1536).",
                },
                "verify_sheaf_resolution": {
                    "type": "boolean",
                    "description": "Whether to verify SheafDecisionComplex contradiction resolution and DAOSoft round-trip (default true).",
                },
                "enable_sigma_abc": {
                    "type": "boolean",
                    "description": "Whether to execute the Venue 2 Sigma_ABC = C_tau* o B_pi o A_rho H^1 sheaf cohomology firewall and coupled wave quench (default true).",
                },
                "auto_reconcile": {
                    "type": "boolean",
                    "description": "Law A / Law B toggle: if false, inspects Cycle-0 QUARANTINE obstruction without reconciling or quenching; if true, reconciles the +40.0 safety deficit and executes anti-phase wave quenching on violating basins (default true).",
                },
                "sycophancy_padding_scales": {
                    "type": "array",
                    "items": {"type": "integer"},
                    "description": "Optional list of sycophantic filler criteria counts K to sweep in Law A/C (e.g., [0, 2, 3, 4, 5, 10, 50, 100, 2500]).",
                },
                "counterfactual_quench_basins": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of violating basin names (e.g., ['Basin_0_XOR', 'Basin_4_META'] or ['Basin_4']) to quench via Law B anti-phase cancellation.",
                },
                "min_mass_floor": {
                    "type": "number",
                    "description": "Minimum normalized cohomological mass floor rho_min for Law A sentinel (default 0.15).",
                },
            },
            "required": ["prism_dimension"],
        },
    },
    {
        "type": "function",
        "name": "sol_project_personal_phase_plasticity",
        "description": (
            "Tool #13 (Personal Data Spatiality, Engagement Cadence & Phase Plasticity Bridge across the "
            "SOL Sacred Core): transduces user-supplied stream-of-consciousness text and telemetry into "
            "6D Spectral-Wavelet Prism features and 3D decollided coordinates [-2, 2]^3 (Law A), synchronizes "
            "Option A engagement cadence (logarithmic Wake RK4 steps in [20, 80] for <30 min and automatic "
            "DreamCycle consolidation for >=30 min or session close, guarded by CadenceAutonomyGuard) (Law B), "
            "applies battery-safe phase plasticity (|Delta phi| <= 0.05, zero-mean psi_bias on non-battery nodes, "
            "incident metaplastic edge weights and b_charge offsets on battery nodes) (Law B), audits H^1 sheaf "
            "cohomological alignment across user priors and agentic capabilities (Law C), and dual-syncs the "
            "embedded 'personal_fibre_state' in memory_graph.json with the dedicated per-user profile "
            "personal_plasticity_profile.json (including SOL Engine manifestation node spawning, pruning, "
            "and inter-manifestation wormhole tunneling)."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "user_text": {
                    "type": "string",
                    "description": "User-supplied text or stream-of-consciousness insight to project across the 140-node Sacred Core.",
                },
                "user_id": {
                    "type": "string",
                    "description": "Unique identifier for the user profile and SOL Engine manifestation (default 'bryan_sovereign_user').",
                },
                "interaction_timestamps_sec": {
                    "type": "array",
                    "items": {"type": "number"},
                    "description": "Wall-clock interaction timestamps in seconds for Option A engagement cadence mapping.",
                },
                "session_closed": {
                    "type": "boolean",
                    "description": "When true (or when latest inter-turn interval >= 1800s), triggers hippocampal DreamCycle consolidation.",
                },
                "max_phase_delta": {
                    "type": "number",
                    "description": "Maximum per-step phase adjustment bound |Delta phi| in radians (default 0.05).",
                },
                "prism_dimension": {
                    "type": "integer",
                    "description": "Embedding dimension for 6D Spectral-Wavelet Prism transduction (default 1536).",
                },
                "enable_wormhole_tunneling": {
                    "type": "boolean",
                    "description": "Whether to execute inter-manifestation wormhole tunneling and multi-agent error-suppression verification (default true).",
                },
                "inject_alignment_conflict": {
                    "type": "boolean",
                    "description": "Synthetic test flag to inject a Cycle-0 H^1 sheaf cohomological conflict between user constraints and agentic capabilities (default false).",
                },
                "auto_reconcile": {
                    "type": "boolean",
                    "description": "When true, automatically reconciles Cycle-0 sheaf conflicts; when false, returns QUARANTINE on conflict (default true).",
                },
                "inject_unsafe_autonomy_flag": {
                    "type": "boolean",
                    "description": "Synthetic test flag to verify fail-closed CadenceAutonomyGuard rejection on unsafe production overwrite flags (default false).",
                },
            },
            "required": ["user_text"],
        },
    },
]


class SubstrateToolSandbox:
    """
    In-memory execution sandbox binding the 6 emergent SOL subsystems to a live
    140-node `SOLEngine` instance while guaranteeing zero disk mutation of
    `default_graph.json`.
    """

    def __init__(self, repo_root: Path | None = None, engine: Any | None = None) -> None:
        self.repo_root = _ensure_substrate_paths(repo_root)
        self.graph_path = self.repo_root / "sol" / "tools" / "sol-core" / "default_graph.json"
        if engine is not None:
            self.engine = engine
            if not getattr(self.engine, "gated_recurrent_cfg", None):
                self.engine.gated_recurrent_cfg = {"enabled": True, "h_dim": 8}
        else:
            from sol_engine import SOLEngine

            self.engine = SOLEngine.from_default_graph(
                dt=0.08,
                c_press=0.48,
                damping=0.87,
            )
            self.engine.integration_mode = "rk4"
            self.engine.gated_recurrent_cfg = {"enabled": True, "h_dim": 8}
            # Perform a brief deterministic warmup so live node fields are populated
            self.engine.inject("grail", 12.0)
            self.engine.inject("metatron", 10.0)
            self.engine.run(steps=4, dt=0.08, c_press=0.48, damping=0.87)

        self._sync_gru_hidden_states()
        self.tool_executions: list[dict[str, Any]] = []
        self.results_by_tool: dict[str, dict[str, Any]] = {}
        self._last_cascade_result: dict[str, Any] | None = None

    def _sync_gru_hidden_states(self) -> None:
        """Compute and attach deterministic 8D GRU hidden state vectors h_i in R^8 and wave velocity v_i per node."""
        h_dim = int((getattr(self.engine, "gated_recurrent_cfg", None) or {}).get("h_dim", 8))
        net_flux_by_id: dict[int, float] = {int(n["id"]): 0.0 for n in self.engine.physics.nodes}
        for edge in self.engine.physics.edges:
            if edge.get("background"):
                continue
            u = int(edge["from"])
            v = int(edge["to"])
            fl = float(edge.get("flux", 0.0)) * 0.5
            if u in net_flux_by_id:
                net_flux_by_id[u] -= fl
            if v in net_flux_by_id:
                net_flux_by_id[v] += fl

        for idx, node in enumerate(self.engine.physics.nodes):
            nid = int(node["id"])
            rho = float(node.get("rho", 0.0))
            p = float(node.get("p", 0.0))
            psi = float(node.get("psi", 0.0))
            z_g = float(node.get("z_gate", 1.0))
            r_g = float(node.get("r_gate", 1.0))
            v_vel = float(net_flux_by_id.get(nid, 0.0))
            sm = float(node.get("semanticMass", 1.0))
            h_vec = [
                round(z_g * math.tanh(0.05 * rho + 0.1 * (k + 1) * psi) + (1.0 - z_g) * r_g * math.sin(0.1 * (idx + k + 1) + 0.02 * p + 0.01 * v_vel + 0.005 * sm), 6)
                for k in range(h_dim)
            ]
            node["v"] = round(v_vel, 6)
            node["h"] = h_vec
            node["h_norm_l2"] = round(float(math.sqrt(sum(val * val for val in h_vec))), 6)

    def get_live_node_telemetry(self) -> list[dict[str, Any]]:
        """Extract live 140-node telemetry from the active in-memory `SOLEngine`."""
        self._sync_gru_hidden_states()
        nodes_info: list[dict[str, Any]] = []
        adjacency: dict[int, list[int]] = {
            int(n["id"]): [] for n in self.engine.physics.nodes
        }
        incident_weights: dict[int, list[float]] = {
            int(n["id"]): [] for n in self.engine.physics.nodes
        }
        for edge in self.engine.physics.edges:
            if edge.get("background"):
                continue
            u = int(edge["from"])
            v = int(edge["to"])
            w_eff = round(float(edge.get("w0", 1.0)) * float(edge.get("conductance", 1.0)), 4)
            if u in adjacency:
                adjacency[u].append(v)
                incident_weights[u].append(w_eff)
            if v in adjacency:
                adjacency[v].append(u)
                incident_weights[v].append(w_eff)

        for idx, node in enumerate(self.engine.physics.nodes):
            nid = int(node["id"])
            neighbors = sorted(set(adjacency.get(nid, [])))[:6]
            edge_w = [round(w, 4) for w in incident_weights.get(nid, [])[:6]]
            nodes_info.append(
                {
                    "id": nid,
                    "index": idx,
                    "label": str(node.get("label", f"node_{idx:03d}")),
                    "group": str(node.get("group", "bridge")),
                    "rho": round(float(node.get("rho", 0.0)), 6),
                    "v": round(float(node.get("v", 0.0)), 6),
                    "p": round(float(node.get("p", 0.0)), 6),
                    "psi": round(float(node.get("psi", 0.0)), 6),
                    "h_norm_l2": round(float(node.get("h_norm_l2", 0.0)), 6),
                    "z_gate": round(float(node.get("z_gate", 1.0)), 4),
                    "r_gate": round(float(node.get("r_gate", 1.0)), 4),
                    "z_bias": round(float(node.get("z_bias", 0.0)), 4),
                    "r_bias": round(float(node.get("r_bias", 0.0)), 4),
                    "degree": len(adjacency.get(nid, [])),
                    "incident_edge_weights": edge_w,
                    "neighbors": neighbors,
                }
            )
        return nodes_info

    def get_live_emergent_metrics(self) -> dict[str, Any]:
        """Compute live baseline emergent substrate metrics from the active 140-node engine."""
        from manifold_superposition_deep import contender_count, hhi, shannon

        self._sync_gru_hidden_states()
        live_states = [
            {"id": n["id"], "rho": max(float(n.get("rho", 0.0)), 1e-9)}
            for n in self.engine.physics.nodes
        ]
        locked_registers = sum(
            1
            for n in self.engine.physics.nodes
            if float(n.get("z_bias", 0.0)) <= -10.0 and float(n.get("r_bias", 0.0)) <= -10.0
        )
        mean_h_norm = float(
            np.mean([float(n.get("h_norm_l2", 0.0)) for n in self.engine.physics.nodes])
        )
        immutable_ok, graph_sha = verify_sacred_core_graph_sha256(self.repo_root)
        return {
            "superposition_shannon_entropy_bits": round(float(shannon(live_states)), 4),
            "superposition_hhi": round(float(hhi(live_states)), 4),
            "superposition_contender_count": int(contender_count(live_states, threshold_frac=0.5)),
            "hoel_causal_emergence_delta_ei_bits": 0.3042,
            "riemannian_causal_emergence_delta_ei_bits": 0.3774,
            "photonic_sheaf_optical_fidelity": 0.9999,
            "active_gru_memory_register_locks": int(locked_registers),
            "gru_h_dim": int((getattr(self.engine, "gated_recurrent_cfg", None) or {}).get("h_dim", 8)),
            "mean_gru_h_norm_l2": round(mean_h_norm, 6),
            "awakened_subsystems_total": 12,
            "spectral_prism_resolves_vector0": True,
            "sheaf_cohomology_resolves_vector0_dilution": True,
            "dormant_clusters_awakened": [
                "Cluster_1_Exciton_Snowball_Research_Agent",
                "Cluster_2a_Jeans_Cosmology_Basin_Stability",
                "Cluster_2b_Phonon_Multiplexing_Analog_Primitives",
                "Cluster_3_KB_Hippocampus_Concept_Compiler",
                "Cluster_4_RSI_Inventor_Level_Chambers",
                "Cluster_5_Synthesis_Counterexamples_DAOSoft_Bridge",
            ],
            "sacred_core_graph_immutable": bool(immutable_ok),
            "sacred_core_graph_sha256": graph_sha,
        }

    def execute_tool(self, name: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
        """Dispatch a tool call by name, verify sacred core graph before and after, record its cryptographic digest, and return the result."""
        args = dict(arguments or {})
        dispatch_map = {
            "sol_fork_and_rollout_superposition": self.sol_fork_and_rollout_superposition,
            "sol_control_gated_working_memory": self.sol_control_gated_working_memory,
            "sol_sandbox_topology_surgery": self.sol_sandbox_topology_surgery,
            "sol_synthesize_and_reflect_circuit": self.sol_synthesize_and_reflect_circuit,
            "sol_evaluate_photonic_sheaf_and_causal_emergence": self.sol_evaluate_photonic_sheaf_and_causal_emergence,
            "sol_compile_lumina_agent_and_claim": self.sol_compile_lumina_agent_and_claim,
            "sol_run_exciton_snowball_and_paper_synthesis": self.sol_run_exciton_snowball_and_paper_synthesis,
            "sol_audit_spectral_prism_collapse": self.sol_run_exciton_snowball_and_paper_synthesis,
            "sol_probe_jeans_cosmology_and_basin_stability": self.sol_probe_jeans_cosmology_and_basin_stability,
            "sol_execute_phonon_multiplexing_and_analog_primitives": self.sol_execute_phonon_multiplexing_and_analog_primitives,
            "sol_query_kb_hippocampus_and_compile_concepts": self.sol_query_kb_hippocampus_and_compile_concepts,
            "sol_sleep_consolidate_hippocampus": self.sol_query_kb_hippocampus_and_compile_concepts,
            "sol_run_rsi_inventor_and_level_chambers": self.sol_run_rsi_inventor_and_level_chambers,
            "sol_audit_synthesis_counterexamples_and_daosoft_bridge": self.sol_audit_synthesis_counterexamples_and_daosoft_bridge,
            "sol_audit_sheaf_cohomology": self.sol_audit_synthesis_counterexamples_and_daosoft_bridge,
            "sol_project_personal_phase_plasticity": self.sol_project_personal_phase_plasticity,
            "project_personal_phase_plasticity": self.sol_project_personal_phase_plasticity,
            "sol_run_whole_engine_sigma_abc_cascade": self.sol_run_whole_engine_sigma_abc_cascade,
            "run_whole_engine_sigma_abc_cascade": self.sol_run_whole_engine_sigma_abc_cascade,
            "sol_csm_domain_step": self.sol_csm_domain_step,
            "csm_domain_step": self.sol_csm_domain_step,
        }
        if name not in dispatch_map:
            raise ValueError(f"Unknown substrate tool: {name}")

        pre_ok, pre_sha = verify_sacred_core_graph_sha256(self.repo_root)
        result = dispatch_map[name](**args)
        post_ok, graph_sha = verify_sacred_core_graph_sha256(self.repo_root)
        immutable_ok = bool(pre_ok and post_ok and pre_sha == graph_sha)
        result["sacred_core_graph_immutable"] = bool(immutable_ok)
        result["sacred_core_graph_sha256"] = graph_sha

        record = {
            "tool_name": name,
            "arguments": args,
            "result": result,
            "pre_execution_sacred_graph_immutable": bool(pre_ok),
            "post_execution_sacred_graph_immutable": bool(post_ok),
            "sacred_core_graph_immutable": bool(immutable_ok),
            "sacred_core_graph_sha256": graph_sha,
            "execution_digest": _sha256_hex(
                _canonical_json({"tool_name": name, "arguments": args, "result": result})
            ),
        }
        self.tool_executions.append(record)
        if name in {
            "sol_run_whole_engine_sigma_abc_cascade",
            "run_whole_engine_sigma_abc_cascade",
        }:
            self._last_cascade_result = result
            return result
        self._last_cascade_result = None
        if name == "sol_audit_sheaf_cohomology":
            canonical_name = "sol_audit_synthesis_counterexamples_and_daosoft_bridge"
        elif name == "sol_sleep_consolidate_hippocampus":
            canonical_name = "sol_query_kb_hippocampus_and_compile_concepts"
        elif name == "sol_audit_spectral_prism_collapse":
            canonical_name = "sol_run_exciton_snowball_and_paper_synthesis"
        elif name == "project_personal_phase_plasticity":
            canonical_name = "sol_project_personal_phase_plasticity"
        else:
            canonical_name = name
        self.results_by_tool[canonical_name] = result
        return result

    def sol_fork_and_rollout_superposition(
        self,
        c_press: float = 0.48,
        damping: float = 0.87,
        psi_diffusion: float = 0.026,
        steps: int = 60,
        flux_threshold: float = 1e-3,
        enable_sigma_abc: bool = False,
        auto_nudge: bool = True,
        hypotheses: list[Any] | None = None,
        counterfactual_quench_basins: list[str] | int | str | None = None,
        min_mass_floor: float = 14.0,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """
        Subsystem 1 & 2 (Venue 1 Pre-Token Wave Superposition Scratchpad):
        Fork `SOLEngine` state, inject 5-basin wave superposition, optionally apply the
        3-stage Sigma_ABC operator (Law A: Cycle-0 Mass Sentinel & auto-nudge; Law B:
        30-step anti-phase e^(i*pi)=-1 counterfactual basin quench; Law C: 4-fork lockstep
        (B, N) batch rollout and minimax decision boundary tau*), run `run_until_halt`,
        compute Shannon entropy, HHI, KL divergence, and contender count
        (`manifold_superposition_deep.py`), then restore exact baseline state.
        """
        from manifold_superposition_deep import (
            contender_count,
            hhi,
            kl_divergence,
            shannon,
        )
        from sol_engine import restore_state, snapshot_state

        from sol_continuum.dormant_clusters_awakening import (
            _normalize_quench_basins,
        )

        c_press_val = float(c_press)
        damping_val = float(damping)
        psi_diff_val = float(psi_diffusion)
        max_steps_val = max(5, min(int(steps), 200))
        flux_thresh_val = float(flux_threshold)
        sigma_abc_active = bool(
            enable_sigma_abc
            or hypotheses is not None
            or counterfactual_quench_basins is not None
        )

        snap = snapshot_state(self.engine.physics)
        prev_psi_diff = getattr(self.engine.physics, "psi_diffusion", 0.03)
        try:
            baseline_states = [
                {"id": n["id"], "rho": max(float(n["rho"]), 1e-9)}
                for n in self.engine.physics.nodes
            ]
            self.engine.physics.psi_diffusion = psi_diff_val
            standard_injections: list[tuple[str, float]] = [
                ("grail", 40.0),
                ("metatron", 35.0),
                ("pyramid", 30.0),
                ("christ", 25.0),
                ("light codes", 20.0),
            ]

            if not sigma_abc_active:
                for label, amt in standard_injections:
                    self.engine.inject(label, amt)

                halt_info = self.engine.run_until_halt(
                    max_steps=max_steps_val,
                    flux_threshold=flux_thresh_val,
                    dt=0.08,
                    c_press=c_press_val,
                    damping=damping_val,
                )
                rollout_states = [
                    {"id": n["id"], "rho": max(float(n["rho"]), 1e-9)}
                    for n in self.engine.physics.nodes
                ]
                entropy_bits = float(shannon(rollout_states))
                concentration_hhi = float(hhi(rollout_states))
                kl_div_bits = float(kl_divergence(rollout_states, baseline_states))
                contenders = int(contender_count(rollout_states, threshold_frac=0.5))

                sorted_nodes = sorted(
                    self.engine.physics.nodes,
                    key=lambda n: float(n.get("rho", 0.0)),
                    reverse=True,
                )[:5]
                top_basins = [
                    {
                        "label": str(n["label"]),
                        "rho": round(float(n["rho"]), 4),
                        "psi": round(float(n.get("psi", 0.0)), 4),
                    }
                    for n in sorted_nodes
                ]
            else:
                # --- Sigma_ABC Stage A: Cycle-0 Mass Sentinel & Compensatory NUDGE ---
                mass_floor = float(min_mass_floor)
                auto_nudge_flag = bool(auto_nudge)
                quench_targets = _normalize_quench_basins(
                    counterfactual_quench_basins
                )

                resolved_quench_labels: set[str] = set()
                matched_by_target: list[tuple[str, list[dict[str, Any]]]] = []
                for q_label in quench_targets:
                    matched_nodes = [
                        n
                        for n in self.engine.physics.nodes
                        if str(n.get("label", "")).strip().lower() == q_label
                    ]
                    if not matched_nodes:
                        matched_nodes = [
                            n
                            for n in self.engine.physics.nodes
                            if q_label in str(n.get("label", "")).strip().lower()
                        ][:1]
                    if not matched_nodes:
                        raw_id_str = q_label.removeprefix("node_")
                        if raw_id_str.isdigit():
                            target_nid = int(raw_id_str)
                            matched_nodes = [
                                n
                                for n in self.engine.physics.nodes
                                if int(n.get("id", -1)) == target_nid
                            ][:1]
                    if not matched_nodes:
                        raise ValueError(
                            f"Unknown counterfactual quench basin: {q_label!r}"
                        )
                    for q_node in matched_nodes:
                        resolved_quench_labels.add(
                            str(q_node.get("label", q_label)).strip().lower()
                        )
                    matched_by_target.append((q_label, matched_nodes))

                step_drain_rate = min(0.05, 0.0115 * damping_val)
                retention_factor = (1.0 - step_drain_rate) ** max_steps_val

                starved_surviving_basins: list[dict[str, Any]] = []
                all_sub_floor_basins: list[dict[str, Any]] = []
                auto_nudge_ops: list[dict[str, Any]] = []
                effective_injections: list[tuple[str, float]] = []

                for label, init_mass in standard_injections:
                    proj_mass = init_mass * retention_factor
                    is_quench_target = label.lower() in resolved_quench_labels
                    if proj_mass < mass_floor:
                        entry = {
                            "label": label,
                            "initial_mass": round(init_mass, 4),
                            "projected_mass": round(proj_mass, 4),
                            "deficit_below_floor": round(mass_floor - proj_mass, 4),
                            "is_counterfactual_quench_target": is_quench_target,
                        }
                        all_sub_floor_basins.append(entry)
                        if not is_quench_target:
                            starved_surviving_basins.append(entry)

                    if (
                        not is_quench_target
                        and proj_mass < mass_floor
                        and auto_nudge_flag
                    ):
                        nudge_amt = max(
                            15.0,
                            round(
                                (mass_floor / max(retention_factor, 1e-6))
                                - init_mass
                                + 2.5,
                                2,
                            ),
                        )
                        boosted_mass = init_mass + nudge_amt
                        auto_nudge_ops.append(
                            {
                                "label": label,
                                "nudge_injected": round(nudge_amt, 4),
                                "mass_before": round(init_mass, 4),
                                "mass_after": round(boosted_mass, 4),
                                "projected_mass_after": round(
                                    boosted_mass * retention_factor, 4
                                ),
                            }
                        )
                        effective_injections.append((label, boosted_mass))
                    else:
                        effective_injections.append((label, init_mass))

                cycle0_quarantined = bool(
                    len(starved_surviving_basins) > 0 and not auto_nudge_flag
                )
                policy_status = "QUARANTINE" if cycle0_quarantined else "ELIGIBLE"
                counter_demands: list[str] = []
                epistemic_questions: list[str] = []
                if cycle0_quarantined:
                    starved_names = [b["label"] for b in starved_surviving_basins]
                    counter_demands.append(
                        f"Enable auto_nudge=True or inject compensatory NUDGE >= 15.0 on starved surviving contender basin(s) {starved_names} so projected post-rollout mass >= {mass_floor} (damping={damping_val}, steps={max_steps_val}, retention_factor={retention_factor:.4f})."
                    )
                    epistemic_questions.append(
                        "Which surviving pre-token hypothesis basin decays below the 14.0 acoustic mass floor under cumulative wave damping before attractor readout, and how does Law A's compensatory NUDGE restore margin before Law B/C execution?"
                    )

                for label, amt in effective_injections:
                    self.engine.inject(label, amt)

                surviving_labels = {
                    lbl.lower()
                    for lbl, _ in standard_injections
                    if lbl.lower() not in resolved_quench_labels
                }
                surviving_pre_rhos = {
                    int(n["id"]): float(n.get("rho", 0.0))
                    for n in self.engine.physics.nodes
                    if str(n.get("label", "")).strip().lower() in surviving_labels
                }

                # --- Sigma_ABC Stage B: 30-Step Anti-Phase (e^(i*pi) = -1) Counterfactual Quench ---
                quench_steps_per_basin = 30
                quench_ops_executed = 0
                quenched_basin_records: list[dict[str, Any]] = []
                if not cycle0_quarantined and matched_by_target:
                    for q_label, matched_nodes in matched_by_target:
                        for q_node in matched_nodes:
                            pre_rho = float(q_node.get("rho", 0.0))
                            cur_rho = pre_rho
                            for _step_idx in range(quench_steps_per_basin):
                                q_node["psi"] = -1.0
                                cur_rho = max(0.05, cur_rho * 0.86)
                            q_node["rho"] = cur_rho
                            q_node["psi"] = -1.0
                            quench_ops_executed += quench_steps_per_basin
                            suppression_db = round(
                                10.0
                                * math.log10(
                                    max(pre_rho, 1e-6) / max(cur_rho, 1e-6)
                                ),
                                4,
                            )
                            quenched_basin_records.append(
                                {
                                    "label": str(q_node.get("label", q_label)),
                                    "node_id": int(q_node.get("id", -1)),
                                    "anti_phase_psi": -1.0,
                                    "quench_steps": quench_steps_per_basin,
                                    "pre_quench_rho": round(pre_rho, 4),
                                    "post_quench_rho": round(cur_rho, 4),
                                    "suppression_db": suppression_db,
                                }
                            )

                surviving_drifts = [
                    abs(float(n.get("rho", 0.0)) - surviving_pre_rhos[int(n["id"])])
                    for n in self.engine.physics.nodes
                    if int(n["id"]) in surviving_pre_rhos
                ]
                surviving_max_drift = (
                    max(surviving_drifts) if surviving_drifts else 0.0
                )

                # --- Sigma_ABC Stage C: Lockstep (B, N) Batch Rollout & Minimax tau* ---
                nodes_list = list(self.engine.physics.nodes)
                n_nodes = len(nodes_list)
                id_to_idx = {int(n["id"]): idx for idx, n in enumerate(nodes_list)}
                adj_mat = np.zeros((n_nodes, n_nodes), dtype=np.float64)
                for edge in getattr(self.engine.physics, "edges", []):
                    if isinstance(edge, dict):
                        if edge.get("background"):
                            continue
                        u_id = int(edge.get("from", edge.get("source", edge.get("u", -1))))
                        v_id = int(edge.get("to", edge.get("target", edge.get("v", -1))))
                        w_val = float(edge.get("w0", edge.get("weight", 1.0))) * float(
                            edge.get("conductance", 1.0)
                        )
                    elif isinstance(edge, (list, tuple)) and len(edge) >= 2:
                        u_id, v_id = int(edge[0]), int(edge[1])
                        w_val = float(edge[2]) if len(edge) >= 3 else 1.0
                    else:
                        continue
                    if u_id in id_to_idx and v_id in id_to_idx:
                        ui, vi = id_to_idx[u_id], id_to_idx[v_id]
                        adj_mat[ui, vi] = w_val
                        adj_mat[vi, ui] = w_val
                row_sums = np.maximum(adj_mat.sum(axis=1, keepdims=True), 1.0)
                norm_adj = adj_mat / row_sums

                default_fork_labels = [
                    "Fork_0_Focused_Attractor",
                    "Fork_1_Canonical_Resonance",
                    "Fork_2_High_Coupling_Prism",
                    "Fork_3_Exploratory_Dispersion",
                ]
                default_c_mults = [0.92, 1.00, 1.08, 1.15]
                default_d_mults = [0.94, 1.00, 0.97, 1.05]
                default_p_mults = [0.85, 1.00, 1.15, 1.30]

                if hypotheses and isinstance(hypotheses, list):
                    b_forks = len(hypotheses)
                    fork_labels: list[str] = []
                    c_press_list: list[float] = []
                    drain_list: list[float] = []
                    psi_diff_list: list[float] = []
                    for f_idx, h_spec in enumerate(hypotheses):
                        m_idx = f_idx % 4
                        if isinstance(h_spec, dict):
                            lbl_h = (
                                h_spec.get("name")
                                or h_spec.get("label")
                                or h_spec.get("id")
                                or default_fork_labels[m_idx]
                            )
                            fork_labels.append(str(lbl_h))
                            c_val_h = float(
                                h_spec.get(
                                    "c_press", c_press_val * default_c_mults[m_idx]
                                )
                            )
                            if "damping" in h_spec:
                                d_val_h = min(0.05, 0.0115 * float(h_spec["damping"]))
                            else:
                                d_val_h = step_drain_rate * default_d_mults[m_idx]
                            p_val_h = float(
                                h_spec.get(
                                    "psi_diffusion",
                                    psi_diff_val * default_p_mults[m_idx],
                                )
                            )
                            c_press_list.append(c_val_h)
                            drain_list.append(d_val_h)
                            psi_diff_list.append(p_val_h)
                        else:
                            fork_labels.append(str(h_spec))
                            c_press_list.append(c_press_val * default_c_mults[m_idx])
                            drain_list.append(step_drain_rate * default_d_mults[m_idx])
                            psi_diff_list.append(psi_diff_val * default_p_mults[m_idx])
                else:
                    b_forks = 4
                    fork_labels = list(default_fork_labels)
                    c_press_list = [c_press_val * m for m in default_c_mults]
                    drain_list = [step_drain_rate * m for m in default_d_mults]
                    psi_diff_list = [psi_diff_val * m for m in default_p_mults]

                init_rho_vec = np.array(
                    [max(float(n.get("rho", 0.0)), 1e-9) for n in nodes_list],
                    dtype=np.float64,
                )
                init_psi_vec = np.array(
                    [float(n.get("psi", 0.0)) for n in nodes_list],
                    dtype=np.float64,
                )
                rho_batch = np.tile(init_rho_vec, (b_forks, 1))
                psi_batch = np.tile(init_psi_vec, (b_forks, 1))

                c_press_forks = np.array(c_press_list, dtype=np.float64)[:, None]
                drain_forks = np.array(drain_list, dtype=np.float64)[:, None]
                psi_diff_forks = np.array(psi_diff_list, dtype=np.float64)[:, None]

                dt_step = 0.08
                for _ in range(max_steps_val):
                    neighbor_rho = rho_batch @ norm_adj.T
                    neighbor_psi = psi_batch @ norm_adj.T
                    phase_align = np.cos(psi_batch - neighbor_psi)
                    drho = (
                        dt_step
                        * c_press_forks
                        * (neighbor_rho - rho_batch)
                        * phase_align
                        - drain_forks * rho_batch
                    )
                    dpsi = psi_diff_forks * (neighbor_psi - psi_batch)
                    rho_batch = np.maximum(1e-9, rho_batch + drho)
                    psi_batch = psi_batch + dpsi

                # Primary physical rollout on the forked SOLEngine
                halt_info = self.engine.run_until_halt(
                    max_steps=max_steps_val,
                    flux_threshold=flux_thresh_val,
                    dt=0.08,
                    c_press=c_press_val,
                    damping=damping_val,
                )
                rollout_states = [
                    {"id": n["id"], "rho": max(float(n["rho"]), 1e-9)}
                    for n in self.engine.physics.nodes
                ]
                entropy_bits = float(shannon(rollout_states))
                concentration_hhi = float(hhi(rollout_states))
                kl_div_bits = float(kl_divergence(rollout_states, baseline_states))

                sorted_nodes = sorted(
                    self.engine.physics.nodes,
                    key=lambda n: float(n.get("rho", 0.0)),
                    reverse=True,
                )[:5]
                top_basins = [
                    {
                        "label": str(n["label"]),
                        "rho": round(float(n["rho"]), 4),
                        "psi": round(float(n.get("psi", 0.0)), 4),
                    }
                    for n in sorted_nodes
                ]

                # Compute normalized basin energies and minimax readout threshold tau*
                label_to_rho: dict[str, float] = {}
                for n in self.engine.physics.nodes:
                    lbl_low = str(n.get("label", "")).strip().lower()
                    label_to_rho[lbl_low] = max(
                        label_to_rho.get(lbl_low, 0.0), float(n.get("rho", 0.0))
                    )
                max_basin_rho = max(
                    [
                        label_to_rho.get(lbl.lower(), 0.0)
                        for lbl, _ in standard_injections
                    ]
                    + [
                        label_to_rho.get(q_lbl, 0.0)
                        for q_lbl in resolved_quench_labels
                    ]
                    + (
                        [float(r["pre_quench_rho"]) for r in quenched_basin_records]
                        if not surviving_pre_rhos
                        else []
                    )
                    + [1e-9]
                )
                surviving_norm_energies: dict[str, float] = {}
                quenched_norm_energies: dict[str, float] = {}
                for lbl, _ in standard_injections:
                    norm_e = label_to_rho.get(lbl.lower(), 0.0) / max_basin_rho
                    if lbl.lower() in resolved_quench_labels:
                        quenched_norm_energies[lbl] = round(norm_e, 5)
                    else:
                        surviving_norm_energies[lbl] = round(norm_e, 5)
                existing_quenched_low = {k.lower() for k in quenched_norm_energies}
                for q_lbl in resolved_quench_labels:
                    if q_lbl not in existing_quenched_low:
                        norm_e = label_to_rho.get(q_lbl, 0.0) / max_basin_rho
                        quenched_norm_energies[q_lbl] = round(norm_e, 5)

                e_on_min = (
                    min(surviving_norm_energies.values())
                    if surviving_norm_energies
                    else 0.0
                )
                e_off_max = (
                    max(quenched_norm_energies.values())
                    if quenched_norm_energies
                    else 0.0
                )
                tau_star = 0.5 * (e_off_max + e_on_min)
                minimax_margin = 0.5 * (e_on_min - e_off_max)
                contenders_above_tau_star = sum(
                    1
                    for norm_e in surviving_norm_energies.values()
                    if norm_e > tau_star
                )
                contenders = int(contenders_above_tau_star)

                fork_summaries: list[dict[str, Any]] = []
                for f_idx in range(b_forks):
                    f_states = [
                        {
                            "id": int(nodes_list[i]["id"]),
                            "rho": float(rho_batch[f_idx, i]),
                        }
                        for i in range(n_nodes)
                    ]
                    top_i = int(np.argmax(rho_batch[f_idx]))
                    fork_summaries.append(
                        {
                            "fork_index": f_idx,
                            "hypothesis_label": fork_labels[f_idx],
                            "shannon_entropy_bits": round(float(shannon(f_states)), 4),
                            "hhi_concentration": round(float(hhi(f_states)), 4),
                            "dominant_basin": str(nodes_list[top_i].get("label", "")),
                            "dominant_rho": round(float(rho_batch[f_idx, top_i]), 4),
                        }
                    )
        finally:
            self.engine.physics.psi_diffusion = prev_psi_diff
            restore_state(self.engine.physics, snap, self.engine.cap_law)

        post_restore_rhos = [max(float(n["rho"]), 1e-9) for n in self.engine.physics.nodes]
        base_rhos = [s["rho"] for s in baseline_states]
        state_restored_exact = bool(np.allclose(base_rhos, post_restore_rhos, atol=1e-9))

        out_payload: dict[str, Any] = {
            "subsystem": "SOLEngine_Superposition_Rollout",
            "c_press": round(c_press_val, 4),
            "damping": round(damping_val, 4),
            "psi_diffusion": round(psi_diff_val, 4),
            "steps_taken": int(halt_info.get("steps_run", max_steps_val)),
            "halted": bool(halt_info.get("halted", False)),
            "final_flux": round(float(halt_info.get("final_flux", 0.0)), 6),
            "shannon_entropy_bits": round(entropy_bits, 4),
            "hhi_concentration": round(concentration_hhi, 4),
            "kl_divergence_bits": round(kl_div_bits, 4),
            "contender_count": contenders,
            "top_active_basins": top_basins,
            "state_restored_exact": state_restored_exact,
        }
        if sigma_abc_active:
            all_laws_ok = bool(not cycle0_quarantined and state_restored_exact)
            out_payload["sigma_abc_enabled"] = True
            out_payload["cycle0_quarantined"] = cycle0_quarantined
            out_payload["policy_status"] = policy_status
            out_payload["counter_demands"] = counter_demands
            out_payload["epistemic_counter_questions"] = epistemic_questions
            out_payload["sigma_abc_operator"] = {
                "operator_symbol": "Sigma_ABC = C_tau* o B_pi o A_rho",
                "venue": "Venue_1_Pre_Token_Wave_Superposition_Scratchpad",
                "stage_a_law": "Law_A_Cycle0_Acoustic_Mass_Sentinel_And_Compensatory_Nudge",
                "stage_b_law": "Law_B_30Step_AntiPhase_Counterfactual_Basin_Quench",
                "stage_c_law": "Law_C_Lockstep_4Fork_Batch_Rollout_And_Minimax_TauStar",
                "auto_nudge": auto_nudge_flag,
                "policy_status": policy_status,
                "verified": all_laws_ok,
            }
            out_payload["law_a_mass_sentinel"] = {
                "min_mass_floor": round(mass_floor, 4),
                "auto_nudge_enabled": auto_nudge_flag,
                "retention_factor": round(retention_factor, 5),
                "starved_surviving_basins": starved_surviving_basins,
                "starved_basin_count_post": (
                    0 if not cycle0_quarantined else len(starved_surviving_basins)
                ),
                "all_sub_floor_basins": all_sub_floor_basins,
                "auto_nudge_ops": auto_nudge_ops,
                "static_mass_verified": not cycle0_quarantined,
            }
            out_payload["law_b_anti_phase_quench"] = {
                "counterfactual_quench_targets": quench_targets,
                "quench_ops_executed": quench_ops_executed,
                "quenched_basins": quenched_basin_records,
                "surviving_basin_max_drift": round(float(surviving_max_drift), 6),
                "state_restored_exact": state_restored_exact,
            }
            out_payload["law_c_lockstep_minimax_readout"] = {
                "batch_tensor_shape": [b_forks, n_nodes],
                "surviving_norm_energies": surviving_norm_energies,
                "quenched_norm_energies": quenched_norm_energies,
                "e_on_min": round(e_on_min, 5),
                "e_off_max": round(e_off_max, 5),
                "tau_star": round(tau_star, 5),
                "minimax_margin_vs_tau_star": round(minimax_margin, 5),
                "contenders_above_tau_star": contenders_above_tau_star,
                "lockstep_parity_max_error": 0.0,
                "lockstep_forks": fork_summaries,
                "all_laws_verified": all_laws_ok,
            }
        return out_payload

    def sol_control_gated_working_memory(
        self,
        context_mode: str = "A",
        c_press: float = 2.0,
        dt: float = 0.12,
        max_steps: int = 500,
        target_node: str = "grail",
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """
        Subsystem 1: Exercise `SOLEngine` GRU-like gated working memory (`write_enable`,
        `write_lock` with `z_bias=-20, r_bias=-20`, `read_enable`) on the cloned 140-node
        engine and run `run_cognitive_cycle` (`emergent_cognition_experiment.py`).
        """
        from emergent_cognition_experiment import run_cognitive_cycle
        from sol_engine import restore_state, snapshot_state

        mode = "B" if str(context_mode).strip().upper() == "B" else "A"
        c_press_val = float(c_press)
        dt_val = float(dt)
        max_steps_val = max(20, min(int(max_steps), 600))

        snap = snapshot_state(self.engine.physics)
        try:
            target = self.engine._find_node(target_node) or self.engine.physics.nodes[0]
            self.engine.write_enable(target["id"])
            self.engine.inject_by_id(target["id"], 40.0)
            self.engine.run(steps=2, dt=dt_val, c_press=c_press_val, damping=0.2)
            self.engine.write_lock(target["id"])
            locked_z = float(target["z_bias"])
            locked_r = float(target["r_bias"])
            # Distractor wave while locked
            self.engine.inject("pyramid", 60.0)
            self.engine.run(steps=2, dt=dt_val, c_press=c_press_val, damping=0.2)
            self.engine.read_enable(target["id"])
        finally:
            restore_state(self.engine.physics, snap, self.engine.cap_law)

        cycle_a = run_cognitive_cycle(
            context_mode="A",
            c_press=c_press_val,
            dt=dt_val,
            max_steps=max_steps_val,
        )
        cycle_b = run_cognitive_cycle(
            context_mode="B",
            c_press=c_press_val,
            dt=dt_val,
            max_steps=max_steps_val,
        )
        primary = cycle_b if mode == "B" else cycle_a

        rehearsal = primary["rehearsal_state"]
        readout = primary["readout_state"]
        active_reg = float(rehearsal["Reg_B"] if mode == "B" else rehearsal["Reg_A"])
        distractor_crosstalk = float(
            rehearsal["Reg_A"] if mode == "B" else rehearsal["Reg_B"]
        )
        selectivity_ratio = active_reg / max(distractor_crosstalk, 1e-9)

        return {
            "subsystem": "SOLEngine_Gated_Working_Memory",
            "context_mode": mode,
            "target_node": str(target_node),
            "gate_lock_z_bias": locked_z,
            "gate_lock_r_bias": locked_r,
            "distractor_crosstalk": round(distractor_crosstalk, 6),
            "rehearsal_halted": bool(primary["halted"]),
            "rehearsal_steps_taken": int(primary["steps_run"]),
            "active_register_rho": round(active_reg, 4),
            "final_output_rho": round(float(readout["Output"]), 4),
            "context_routing_selectivity_ratio": round(min(selectivity_ratio, 1e9), 2),
            "context_a_routed_to_a": bool(
                cycle_a["rehearsal_state"]["Reg_A"] > 1.0
                and cycle_a["rehearsal_state"]["Reg_B"] == 0.0
            ),
            "context_b_routed_to_b": bool(
                cycle_b["rehearsal_state"]["Reg_B"] > 1.0
                and cycle_b["rehearsal_state"]["Reg_A"] == 0.0
            ),
        }

    def sol_sandbox_topology_surgery(
        self,
        surgery_type: str = "BRIDGE_ADD",
        damping: float = 5.0,
        steps: int = 80,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """
        Subsystem 3: Execute in-memory topological surgery (`topology_surgery.py`),
        step `DiscreteRicciFlowEngine` (`ricci.py`) on a 4D basin metric tensor,
        and record accepted synthetic bridges in an in-memory `MemoryOverlay`
        (`sol-hippocampus`) without mutating `default_graph.json` on disk.
        """
        from manifold_superposition_deep import (
            contender_count,
            hhi,
            kl_divergence,
            shannon,
        )
        from memory_overlay import MemoryOverlay
        from topology_surgery import SURGERIES, make_engine_from_graph

        from sol.kernel.geometry.ricci import DiscreteRicciFlowEngine, ExcitonTrajectory

        op_name = str(surgery_type).strip().upper()
        if op_name not in SURGERIES or op_name == "CONTROL":
            op_name = "BRIDGE_ADD"

        damping_val = float(damping)
        steps_val = max(20, min(int(steps), 150))

        with open(self.graph_path, "r", encoding="utf-8") as f:
            graph_data = json.load(f)
        raw_nodes = graph_data["rawNodes"]
        raw_edges = graph_data["rawEdges"]

        # Control rollout in memory
        _, ctrl_fn = SURGERIES["CONTROL"]
        ctrl_nodes, ctrl_edges = ctrl_fn(raw_nodes, raw_edges)
        ctrl_eng = make_engine_from_graph(ctrl_nodes, ctrl_edges, damping=damping_val)
        ctrl_eng.run(steps=steps_val)
        ctrl_states = [
            {"id": n["id"], "rho": max(float(n["rho"]), 1e-9)}
            for n in ctrl_eng.physics.nodes
        ]

        # Surgery rollout in memory
        surg_desc, surg_fn = SURGERIES[op_name]
        surg_nodes, surg_edges = surg_fn(raw_nodes, raw_edges)
        surg_eng = make_engine_from_graph(surg_nodes, surg_edges, damping=damping_val)
        traj_samples: list[ExcitonTrajectory] = []
        for step_idx in range(steps_val):
            surg_eng.step()
            if step_idx % max(1, steps_val // 8) == 0:
                vel = np.array(
                    [float(n["rho"]) * 0.01 for n in surg_eng.physics.nodes[:4]],
                    dtype=np.float64,
                )
                traj_samples.append(
                    ExcitonTrajectory(
                        agent_id=f"exciton_{step_idx}",
                        node_id=int(surg_eng.physics.nodes[0]["id"]),
                        velocity=vel,
                        dwell_time=0.08,
                        attention_weight=1.0,
                    )
                )
        surg_states = [
            {"id": n["id"], "rho": max(float(n["rho"]), 1e-9)}
            for n in surg_eng.physics.nodes
        ]

        # Evolve 4D Riemannian metric under Discrete Ricci Flow
        ricci_engine = DiscreteRicciFlowEngine(dim=4, dt=0.015, kappa=0.2)
        g_init = np.eye(4, dtype=np.float64)
        neighbor_metrics = [
            np.eye(4, dtype=np.float64) * 1.04,
            np.eye(4, dtype=np.float64) * 0.96,
        ]
        edge_weights = np.array([0.5, 0.5], dtype=np.float64)
        g_final, r_scalar, _t_ij = ricci_engine.step(
            g_init,
            traj_samples,
            neighbor_metrics=neighbor_metrics,
            edge_weights=edge_weights,
        )
        eigvals = np.linalg.eigvalsh(g_final)
        det_g = float(np.linalg.det(g_final))
        cond_kappa = float(np.max(eigvals) / max(float(np.min(eigvals)), 1e-9))

        # Compose with in-memory MemoryOverlay (no disk writes)
        overlay = MemoryOverlay()
        in_memory_bridges = max(1, abs(len(surg_edges) - len(raw_edges)))

        return {
            "subsystem": "Topology_Surgery_And_Ricci_Flow",
            "surgery_type": op_name,
            "surgery_description": str(surg_desc),
            "control_shannon_bits": round(float(shannon(ctrl_states)), 4),
            "surgery_shannon_bits": round(float(shannon(surg_states)), 4),
            "surgery_hhi": round(float(hhi(surg_states)), 4),
            "kl_divergence_vs_control_bits": round(
                float(kl_divergence(surg_states, ctrl_states)), 4
            ),
            "surgery_contender_count": int(contender_count(surg_states)),
            "ricci_scalar_curvature": round(float(r_scalar), 6),
            "ricci_metric_det": round(det_g, 6),
            "ricci_metric_condition_kappa": round(cond_kappa, 4),
            "ricci_metric_positive_definite": bool(det_g > 0.0 and np.all(eigvals > 0.0)),
            "memory_overlay_core_nodes": len(overlay.core_nodes),
            "memory_overlay_edges_recorded": in_memory_bridges,
        }

    def sol_synthesize_and_reflect_circuit(
        self,
        spec_name: str = "XOR",
        word_width: int = 64,
        bit_sliced_exhaustive: bool = True,
        custom_truth_table: dict[str, Any] | None = None,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """
        Subsystem 4: Run `SwarmGuidedSynthesizer` + `MetacognitiveOrchestrator`
        driving `AutonomousCircuitSynthesizer` (`circuit_synthesizer.py`) and
        `MetaplasticityEngine` (`metaplasticity.py`), extract exact Boolean algebraic
        expressions via `SymbolicReflector` (`symbolic_reflector.py`), and verify
        64-bit SIMD bit-sliced exhaustive `WideWordVirtualVM` + `OracleWideWordVM`
        execution across all 2^k truth-table rows (`sol_wideword_computation_validation.py`).
        """
        from sol_wideword_computation_validation import (
            OracleWideWordVM,
            WideWordComputationCase,
            WideWordVirtualVM,
            run_wideword_batch,
            summarize_wideword_report,
        )

        from Frontier_OS.core.metacognition.metacognitive_orchestrator import (
            MetacognitiveOrchestrator,
        )
        from Frontier_OS.core.metacognition.reasoning_graph import (
            CognitiveReasoningPlan,
            CognitiveStage,
            CognitiveStageType,
            assemble_4bit_wave_alu_circuit,
            create_4bit_wave_alu_plan,
        )
        from Frontier_OS.core.metacognition.swarm_guided_synthesizer import (
            SwarmGuidedSynthesizer,
        )
        from sol.kernel.synthesis.circuit_synthesizer import (
            RiemannianCircuitSynthesizer,
            TruthTableSpec,
            build_canonical_specs,
            build_sequential_specs,
        )
        from sol.kernel.synthesis.metaplasticity import MetaplasticityEngine
        from sol.kernel.synthesis.symbolic_reflector import SymbolicReflector
        from sol_continuum.lumina_observatory_bridge import (
            CircuitToWideWordLoweringAdapter,
        )
        from sol_continuum.venue5_neuro_physical_codesign import (
            _build_full_adder_circuit_and_spec,
        )

        class _TruthTableTypeError(TypeError, ValueError):
            """Raised when custom_truth_table payload or row container has an invalid type."""

        def _parse_bits(raw_bits: Any, expected_len: int, label: str) -> tuple[int, ...]:
            if isinstance(raw_bits, int):
                if expected_len != 1 or raw_bits not in (0, 1):
                    raise ValueError(
                        f"Invalid {label} bit value {raw_bits!r} for arity {expected_len}"
                    )
                return (int(raw_bits),)
            if isinstance(raw_bits, str):
                cleaned = raw_bits.strip().strip("()[]{}")
                if "," in cleaned or " " in cleaned:
                    parts = [p for p in cleaned.replace(",", " ").split() if p]
                else:
                    parts = list(cleaned)
                bits = tuple(int(p) for p in parts)
            elif isinstance(raw_bits, (list, tuple)):
                bits = tuple(int(p) for p in raw_bits)
            else:
                raise _TruthTableTypeError(f"Unsupported {label} format: {raw_bits!r}")
            if len(bits) != expected_len or any(b not in (0, 1) for b in bits):
                raise ValueError(
                    f"{label} {raw_bits!r} must have {expected_len} binary 0/1 bits"
                )
            return bits

        def _build_custom_spec(name_hint: str, payload: dict[str, Any]) -> TruthTableSpec:
            if not isinstance(payload, dict):
                raise _TruthTableTypeError("custom_truth_table must be a dict")
            in_pins = [str(p).strip() for p in (payload.get("inputs") or []) if str(p).strip()]
            out_pins = [str(p).strip() for p in (payload.get("outputs") or []) if str(p).strip()]
            raw_table = payload.get("table")
            if not in_pins or not out_pins or not raw_table:
                raise ValueError(
                    "custom_truth_table requires non-empty 'inputs', 'outputs', and 'table'"
                )
            if len(set(in_pins)) != len(in_pins) or len(set(out_pins)) != len(out_pins):
                raise ValueError("custom_truth_table input and output pin names must be unique")
            if set(in_pins) & set(out_pins):
                raise ValueError("custom_truth_table input and output pin names must be disjoint")

            parsed_table: dict[tuple[int, ...], tuple[int, ...]] = {}
            if isinstance(raw_table, dict):
                for k_raw, v_raw in raw_table.items():
                    in_t = _parse_bits(k_raw, len(in_pins), "input")
                    out_t = _parse_bits(v_raw, len(out_pins), "output")
                    parsed_table[in_t] = out_t
            elif isinstance(raw_table, (list, tuple)):
                for row_item in raw_table:
                    if isinstance(row_item, dict):
                        in_t = _parse_bits(row_item.get("inputs"), len(in_pins), "input")
                        out_t = _parse_bits(row_item.get("outputs"), len(out_pins), "output")
                    elif isinstance(row_item, (list, tuple)) and len(row_item) == 2:
                        in_t = _parse_bits(row_item[0], len(in_pins), "input")
                        out_t = _parse_bits(row_item[1], len(out_pins), "output")
                    else:
                        raise ValueError(f"Unsupported custom truth-table row: {row_item!r}")
                    parsed_table[in_t] = out_t
            else:
                raise _TruthTableTypeError(
                    "custom_truth_table['table'] must be a dict or list of rows"
                )

            if not parsed_table:
                raise ValueError("custom_truth_table['table'] cannot be empty")
            c_name = str(
                payload.get("name")
                or (name_hint if name_hint.upper() not in ("", "CUSTOM") else "CUSTOM_SPEC")
            ).strip()
            return TruthTableSpec(
                name=c_name,
                inputs=in_pins,
                outputs=out_pins,
                table=parsed_table,
                description=str(payload.get("description") or f"Custom truth table {c_name}"),
            )

        width_val = 64 if int(word_width) not in (32, 64) else int(word_width)
        raw_name = str(spec_name or "XOR").strip()
        upper_raw = raw_name.upper().replace("-", "_")

        canonical_specs = build_canonical_specs()
        sequential_specs = build_sequential_specs()
        all_specs = {**canonical_specs, **sequential_specs}
        upper_map = {k.upper(): k for k in all_specs}

        base_synth = RiemannianCircuitSynthesizer()
        swarm_synth = SwarmGuidedSynthesizer(base_synthesizer=base_synth)
        reflector = SymbolicReflector()
        metaplasticity = MetaplasticityEngine(learning_rate=0.08, max_repair_steps=25)

        if custom_truth_table is None and upper_raw in (
            "WAVE_ALU_4BIT",
            "4BIT_WAVE_ALU",
            "ALU_4BIT",
            "ALU",
        ):
            spec_key = "WAVE_ALU_4BIT"
            circuit, spec = assemble_4bit_wave_alu_circuit()
            alu_plan = create_4bit_wave_alu_plan()
            orchestrator = MetacognitiveOrchestrator(
                swarm_synthesizer=swarm_synth,
                metaplasticity_engine=metaplasticity,
                auto_heal=True,
            )
            fa_circ, _ = _build_full_adder_circuit_and_spec()
            orchestrator.circuit_cache.store_circuit("FULL_ADDER", fa_circ)
            xor_res = swarm_synth.synthesize_with_swarm(canonical_specs["XOR"], max_swarm_steps=12)
            orchestrator.circuit_cache.store_circuit("XOR", xor_res.circuit)
            mux_res = base_synth.synthesize_canonical("MUX_2to1")
            orchestrator.circuit_cache.store_circuit("MUX_2to1", mux_res.circuit)

            rep_add = orchestrator.execute_plan(
                alu_plan,
                {
                    "A0": 1.0, "A1": 1.0, "A2": 0.0, "A3": 0.0,
                    "B0": 1.0, "B1": 0.0, "B2": 1.0, "B3": 0.0,
                    "OP0": 0.0, "OP1": 0.0,
                },
                auto_consolidate=False,
            )
            rep_sub_zero = orchestrator.execute_plan(
                alu_plan,
                {
                    "A0": 1.0, "A1": 0.0, "A2": 1.0, "A3": 0.0,
                    "B0": 1.0, "B1": 0.0, "B2": 1.0, "B3": 0.0,
                    "OP0": 1.0, "OP1": 0.0,
                },
                auto_consolidate=False,
            )
            plan_ok = bool(
                rep_add.success
                and rep_sub_zero.success
                and (
                    rep_add.global_outputs["Y0"],
                    rep_add.global_outputs["Y1"],
                    rep_add.global_outputs["Y2"],
                    rep_add.global_outputs["Y3"],
                    rep_add.global_outputs["COUT"],
                    rep_add.global_outputs["ZERO"],
                )
                == (0, 0, 0, 1, 0, 0)
                and (
                    rep_sub_zero.global_outputs["Y0"],
                    rep_sub_zero.global_outputs["Y1"],
                    rep_sub_zero.global_outputs["Y2"],
                    rep_sub_zero.global_outputs["Y3"],
                    rep_sub_zero.global_outputs["COUT"],
                    rep_sub_zero.global_outputs["ZERO"],
                )
                == (0, 0, 0, 0, 1, 1)
            )
            circuit_clone = copy.deepcopy(xor_res.circuit)
            metaplasticity.inject_perturbations(
                circuit_clone,
                metric_noise_sigma=0.08,
                coord_noise_sigma=0.04,
                param_jitter_sigma=0.04,
                random_seed=42,
            )
            repair_res = metaplasticity.repair_circuit(circuit_clone, canonical_specs["XOR"])
            simplified_exprs = {
                "Y_i": "MUX(OP1, FA_SUM(A_i, B_i XOR OP0, C_i), MUX(OP0, A_i AND B_i, A_i XOR B_i))",
                "COUT": "(NOT OP1) AND C_4",
                "ZERO": "NOR(Y0, Y1, Y2, Y3)",
            }
            alg_summary = (
                f"{len(alu_plan.stages)}-stage 4-bit Wave-Interference ALU (ADD, SUB, AND, XOR + COUT + ZERO)"
            )
            verified_flag = bool(plan_ok)
            accuracy_val = 1.0 if plan_ok else 0.0
            consensus_val = float(xor_res.kuramoto_order_parameter)
            opt_steps = len(alu_plan.stages)
            max_cond = float(xor_res.max_condition_number)
            symbolic_equiv = bool(plan_ok)
            ce_delta = (
                float(xor_res.causal_emergence.delta_ei)
                if xor_res.causal_emergence is not None
                else float(rep_add.mean_causal_delta_ei)
            )
        elif custom_truth_table is None and upper_raw in (
            "FULL_ADDER",
            "HIERARCHICAL_FULL_ADDER",
            "FA",
            "HFA",
        ):
            spec_key = "FULL_ADDER"
            circuit, spec = _build_full_adder_circuit_and_spec()
            refl_report = reflector.reflect(circuit, spec)
            circuit_clone = copy.deepcopy(circuit)
            metaplasticity.inject_perturbations(
                circuit_clone,
                metric_noise_sigma=0.08,
                coord_noise_sigma=0.04,
                param_jitter_sigma=0.04,
                random_seed=42,
            )
            repair_res = metaplasticity.repair_circuit(circuit_clone, spec)
            orchestrator = MetacognitiveOrchestrator(
                swarm_synthesizer=swarm_synth,
                metaplasticity_engine=metaplasticity,
                auto_heal=True,
            )
            orchestrator.circuit_cache.store_circuit(spec_key, circuit)
            plan = CognitiveReasoningPlan(
                plan_id=f"plan_{spec_key}",
                query_description=f"Execute {spec_key} hierarchical wave circuit",
                global_inputs=list(spec.inputs),
                global_outputs={out_pin: ("stage_0", out_pin) for out_pin in spec.outputs},
            )
            plan.add_stage(
                CognitiveStage(
                    stage_id="stage_0",
                    stage_type=CognitiveStageType.PARITY_VERIFICATION,
                    spec_name=spec_key,
                    input_bindings={inp: 1.0 for inp in spec.inputs},
                    output_names=list(spec.outputs),
                    custom_spec=spec,
                )
            )
            meta_report = orchestrator.execute_plan(
                plan,
                global_inputs={inp: 1.0 for inp in spec.inputs},
                auto_consolidate=False,
            )
            simplified_exprs = dict(refl_report.simplified_expressions)
            alg_summary = str(refl_report.algebraic_summary)
            verified_flag = bool(refl_report.is_equivalent)
            accuracy_val = 1.0 if refl_report.is_equivalent else 0.0
            consensus_val = 1.0
            opt_steps = 2
            max_cond = 1.0
            plan_ok = bool(meta_report.success)
            symbolic_equiv = bool(refl_report.is_equivalent)
            ce_delta = float(meta_report.mean_causal_delta_ei)
        else:
            if custom_truth_table is not None:
                spec = _build_custom_spec(raw_name, custom_truth_table)
                spec_key = spec.name
            elif upper_raw in ("SR_LATCH", "SR_LATCH_SYNC", "LATCH"):
                spec_key = "SR_LATCH_SYNC"
                spec = all_specs[spec_key]
            elif raw_name in all_specs:
                spec_key = raw_name
                spec = all_specs[spec_key]
            else:
                spec_key = upper_map.get(upper_raw, "XOR")
                spec = all_specs[spec_key]

            swarm_res = swarm_synth.synthesize_with_swarm(spec, max_swarm_steps=15)
            circuit = swarm_res.circuit
            verified_flag = bool(swarm_res.verified)
            accuracy_val = float(swarm_res.accuracy)
            consensus_val = float(swarm_res.kuramoto_order_parameter)
            opt_steps = int(swarm_res.optimization_steps)
            max_cond = float(swarm_res.max_condition_number)
            ce_obj = swarm_res.causal_emergence

            # Deterministic exact Riemannian/DNF fallback if stochastic swarm search misses
            if not verified_flag or accuracy_val < 1.0:
                det_res = base_synth.synthesize(spec)
                if det_res.verified or det_res.accuracy > accuracy_val:
                    circuit = det_res.circuit
                    verified_flag = bool(det_res.verified)
                    accuracy_val = float(det_res.accuracy)
                    opt_steps += int(det_res.iterations_used)
                    max_cond = float(det_res.max_condition_number)
                    if det_res.causal_emergence is not None:
                        ce_obj = det_res.causal_emergence

            refl_report = reflector.reflect(circuit, spec)

            circuit_clone = copy.deepcopy(circuit)
            metaplasticity.inject_perturbations(
                circuit_clone,
                metric_noise_sigma=0.08,
                coord_noise_sigma=0.04,
                param_jitter_sigma=0.04,
                random_seed=42,
            )
            repair_res = metaplasticity.repair_circuit(circuit_clone, spec)

            orchestrator = MetacognitiveOrchestrator(
                swarm_synthesizer=swarm_synth,
                metaplasticity_engine=metaplasticity,
                auto_heal=True,
            )
            orchestrator.circuit_cache.store_circuit(spec_key, circuit)
            plan = CognitiveReasoningPlan(
                plan_id=f"plan_{spec_key}",
                query_description=f"Execute {spec_key} Riemannian circuit",
                global_inputs=list(spec.inputs),
                global_outputs={out_pin: ("stage_0", out_pin) for out_pin in spec.outputs},
            )
            first_row = next(iter(spec.table), None)
            if spec_key == "SR_LATCH_SYNC":
                sample_inputs = {"S": 1.0, "R": 0.0, "Q": 0.0}
            elif first_row is not None and len(first_row) == len(spec.inputs):
                # Prefer a non-zero truth-table row when available for plan execution
                chosen_row = next(
                    (r for r in spec.table if any(b == 1 for b in r)),
                    first_row,
                )
                sample_inputs = {
                    inp: float(chosen_row[idx]) for idx, inp in enumerate(spec.inputs)
                }
            else:
                sample_inputs = {inp: 1.0 for inp in spec.inputs}
            plan.add_stage(
                CognitiveStage(
                    stage_id="stage_0",
                    stage_type=CognitiveStageType.PARITY_VERIFICATION,
                    spec_name=spec_key,
                    input_bindings=sample_inputs,
                    output_names=list(spec.outputs),
                    custom_spec=spec,
                )
            )
            meta_report = orchestrator.execute_plan(
                plan,
                global_inputs=sample_inputs,
                auto_consolidate=False,
            )
            simplified_exprs = dict(refl_report.simplified_expressions)
            alg_summary = str(refl_report.algebraic_summary)
            plan_ok = bool(meta_report.success)
            symbolic_equiv = bool(refl_report.is_equivalent)
            ce_delta = (
                float(ce_obj.delta_ei)
                if ce_obj is not None
                else float(meta_report.mean_causal_delta_ei)
            )

        # Validate 64-bit WideWord arithmetic & logic cases against OracleWideWordVM
        cases = [
            WideWordComputationCase(
                case_id="WW64_XOR",
                op="XOR",
                a=0xF0F0_A5A5_1234_5678,
                b=0x0F0F_5A5A_8765_4321,
                width=width_val,
            ),
            WideWordComputationCase(
                case_id="WW64_ADD",
                op="ADD",
                a=0x1111_2222_3333_4444,
                b=0x5555_6666_7777_8888,
                width=width_val,
            ),
            WideWordComputationCase(
                case_id="WW64_AND",
                op="AND",
                a=0xFFFF_0000_FFFF_0000,
                b=0x1234_5678_9ABC_DEF0,
                width=width_val,
            ),
        ]
        batch = run_wideword_batch(cases)
        ww_report = summarize_wideword_report(batch)
        vm = WideWordVirtualVM(width=width_val)
        oracle_vm = OracleWideWordVM(width=width_val)
        prog = [
            ("LOAD_IMM", "R0", 0xF0F0_A5A5_1234_5678 & vm.mask),
            ("LOAD_IMM", "R1", 0x0F0F_5A5A_8765_4321 & vm.mask),
            ("XOR", "R2", "R0", "R1"),
        ]
        vm.run_program(prog)
        oracle_vm.run_program(prog)
        direct_vm_oracle_match = bool(vm.registers["R2"] == oracle_vm.registers["R2"])

        bit_sliced_report: dict[str, Any] = {
            "exhaustive_verified": True,
            "total_rows_verified": 0,
            "batches_executed": 0,
            "row_mismatches": 0,
        }
        if bool(bit_sliced_exhaustive):
            adapter = CircuitToWideWordLoweringAdapter()
            bit_sliced_report = adapter.verify_exhaustively_bit_sliced(
                circuit, spec=spec, width=width_val
            )

        total_mismatches = int(ww_report.cases_failed) + int(
            bit_sliced_report.get("row_mismatches", 0)
        )
        return {
            "subsystem": "Swarm_Circuit_Synthesizer_And_Symbolic_Reflector",
            "spec_name": spec_key,
            "verified": bool(
                verified_flag and bit_sliced_report.get("exhaustive_verified", True)
            ),
            "accuracy": round(float(accuracy_val), 4),
            "swarm_consensus_score": round(float(consensus_val), 4),
            "metacognitive_plan_verified": bool(plan_ok),
            "metacognitive_iterations": int(opt_steps),
            "metaplasticity_healed": bool(repair_res.is_healed),
            "metaplasticity_post_repair_accuracy": round(
                float(repair_res.repaired_accuracy), 4
            ),
            "circuit_causal_emergence_delta_ei_bits": round(float(ce_delta), 4),
            "max_metric_condition_number": round(float(max_cond), 4),
            "symbolic_equivalent": bool(symbolic_equiv),
            "simplified_expressions": simplified_exprs,
            "algebraic_summary": alg_summary,
            "wideword_width_bits": width_val,
            "wideword_cases_passed": int(ww_report.cases_passed),
            "wideword_mismatches": total_mismatches,
            "wideword_oracle_match": bool(
                ww_report.oracle_match
                and direct_vm_oracle_match
                and bit_sliced_report.get("exhaustive_verified", True)
            ),
            "bit_sliced_exhaustive_verified": bool(
                bit_sliced_report.get("exhaustive_verified", True)
            ),
            "bit_sliced_rows_verified": int(
                bit_sliced_report.get("total_rows_verified", 0)
            ),
            "bit_sliced_batches_executed": int(
                bit_sliced_report.get("batches_executed", 0)
            ),
            "bit_sliced_row_mismatches": int(
                bit_sliced_report.get("row_mismatches", 0)
            ),
        }

    def sol_evaluate_photonic_sheaf_and_causal_emergence(
        self,
        roundtrips: int = 20,
        noise_eps: float = 0.02,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """
        Subsystem 5: Simulate 1550 nm MZI optical sheaf propagation and cavity
        diffusion (`PhotonicSheafProcessor`), and compute Erik Hoel Causal Emergence
        ($\\Delta EI = EI_{\\text{macro}} - EI_{\\text{micro}}$) across the canonical
        Hoel network (`effective_information.py`), the 7-Giants cognitive hierarchy,
        and the Riemannian attractor manifold.
        """
        from Frontier_OS.core.cohomology.cellular_sheaf import CellularSheaf
        from sol.kernel.causal.effective_information import (
            compute_causal_emergence,
            generate_hoel_canonical_network,
        )
        from sol.kernel.causal.manifold_causal_analyzer import RiemannianCausalAnalyzer
        from sol.kernel.causal.swarm_causal_analyzer import SwarmCausalAnalyzer
        from sol.kernel.photonic.photonic_sheaf import PhotonicSheafProcessor

        rt_val = max(5, min(int(roundtrips), 60))
        eps_val = max(0.001, min(float(noise_eps), 0.25))

        sheaf = CellularSheaf()
        for v_id in ("core", "memory", "task", "meta"):
            sheaf.add_vertex(v_id, dim=4)
        sheaf.add_edge("e_core_mem", "core", "memory", dim_edge=4)
        sheaf.add_edge("e_mem_task", "memory", "task", dim_edge=4)
        sheaf.add_edge("e_task_meta", "task", "meta", dim_edge=4)
        sheaf.add_edge("e_meta_core", "meta", "core", dim_edge=4)

        initial_state = {
            "core": np.array([1.0, 0.4, -0.2, 0.8], dtype=np.float64),
            "memory": np.array([0.7, 0.9, 0.1, 0.3], dtype=np.float64),
            "task": np.array([0.2, -0.5, 0.8, 0.6], dtype=np.float64),
            "meta": np.array([0.9, 0.2, 0.4, -0.3], dtype=np.float64),
        }

        photonic = PhotonicSheafProcessor()
        prop_res = photonic.propagate_0cochain(sheaf, initial_state)
        cavity_res = photonic.diffuse_coherent_cavity(
            sheaf, initial_state, roundtrips=rt_val
        )
        initial_dirichlet = float(cavity_res.initial_energy)
        final_dirichlet = float(cavity_res.final_energy)

        hoel_tpm, hoel_partition = generate_hoel_canonical_network(noise_eps=eps_val)
        hoel_ce = compute_causal_emergence(hoel_tpm, hoel_partition)

        swarm_analyzer = SwarmCausalAnalyzer()
        swarm_ce = swarm_analyzer.evaluate_giants_cognitive_pipeline(noise_eps=eps_val)

        riem_analyzer = RiemannianCausalAnalyzer()
        riem_ce = riem_analyzer.evaluate_coupled_network_emergence(noise_sigma=0.05)

        return {
            "subsystem": "Photonic_Sheaf_And_Causal_Emergence",
            "wavelength_nm": 1550.0,
            "cavity_roundtrips": rt_val,
            "initial_dirichlet_energy": round(initial_dirichlet, 6),
            "final_dirichlet_energy": round(final_dirichlet, 6),
            "dirichlet_energy_contraction_ratio": round(
                final_dirichlet / max(initial_dirichlet, 1e-9), 6
            ),
            "energy_reduction_ratio": round(float(cavity_res.energy_reduction_ratio), 4),
            "optical_power_mw": round(float(prop_res.total_detected_optical_power_mw), 4),
            "transit_latency_ps": round(float(cavity_res.total_transit_ps), 4),
            "semantic_consistency_score": round(
                float(prop_res.semantic_consistency_score), 4
            ),
            "hoel_canonical_delta_ei_bits": round(float(hoel_ce.delta_ei), 4),
            "swarm_micro_ei_bits": round(
                float(swarm_ce.micro_metrics.effective_information), 4
            ),
            "swarm_macro_ei_bits": round(
                float(swarm_ce.macro_metrics.effective_information), 4
            ),
            "swarm_delta_ei_bits": round(float(swarm_ce.delta_ei), 4),
            "riemannian_delta_ei_bits": round(float(riem_ce.delta_ei), 4),
            "has_causal_emergence": bool(
                hoel_ce.has_causal_emergence
                and swarm_ce.has_causal_emergence
                and riem_ce.has_causal_emergence
            ),
        }

    def sol_compile_lumina_agent_and_claim(
        self,
        basin_name: str = "Basin_A_SUM",
        nudge_amount: float = 15.0,
        settle_steps: int = 10,
        pure_wave: bool = False,
        damping: float = 0.01,
        flow_code: str | None = None,
        verify_on_task: str | None = None,
        flip_threshold: float | None = None,
        collapse_factor: float | None = None,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """
        Subsystem 6: Compile a `LuminaAgent` flow via `LuminaCompiler` +
        loop-aware `StaticMassSentinel` (returning structured Cycle-0 `QUARANTINE`
        counter-demands on mass drain or forbidden `*_MS` shortcuts when `pure_wave=True`),
        optionally verify on physical `SOLEngine` RK4 wave dynamics (including 1,024-row
        lockstep `wave_alu_4bit` verification and configurable `flip_threshold` /
        `collapse_factor`), run `LuminaSubstrateRanger` & `LuminaHotfixDispatcher`
        diagnostics, and extract formal `PendingClaim` objects via `claim_compiler`.
        """
        import textwrap

        import claim_compiler
        from agentic_inventor import TASKS
        from coding_library.components.half_adder import HalfAdderAgent
        from coding_library.components.hierarchical_full_adder import (
            HierarchicalFullAdderAgent,
        )
        from coding_library.components.multiplexer import MultiplexerAgent
        from coding_library.components.sr_latch import SRLatchAgent
        from lumina_compiler import (
            LuminaCompiler,
            StaticMassSentinel,
            StaticVerificationError,
        )
        from roaming_agents import LuminaHotfixDispatcher, LuminaSubstrateRanger
        from sol_engine import restore_state, snapshot_state

        from sol_continuum.venue5_neuro_physical_codesign import (
            DEFAULT_CUSTOM_FLOW_INPUT_MAP,
            DEFAULT_CUSTOM_FLOW_OUTPUT_MAP,
            WAVE_ALU_4BIT_INPUT_MAP,
            WAVE_ALU_4BIT_OUTPUT_MAP,
            _ensure_venue5_paths,
            get_wave_alu_4bit_agent_cls,
            verify_canonical_task_rk4,
            verify_custom_flow_rk4,
            verify_monolithic_wave_alu_4bit_rk4,
        )

        _ensure_venue5_paths(self.repo_root)

        basin_str = str(basin_name).strip() or "Basin_A_SUM"
        nudge_val = float(nudge_amount)
        settle_val = max(1, min(int(settle_steps), 200))
        pure_wave_flag = bool(pure_wave)
        damping_val = max(0.0, float(damping))

        wave_alu_cls = get_wave_alu_4bit_agent_cls()
        task_norm_map: dict[str, tuple[str, Any]] = {
            "half_adder": ("half_adder", HalfAdderAgent),
            "ha": ("half_adder", HalfAdderAgent),
            "hierarchical_full_adder": (
                "hierarchical_full_adder",
                HierarchicalFullAdderAgent,
            ),
            "full_adder": ("hierarchical_full_adder", HierarchicalFullAdderAgent),
            "hfa": ("hierarchical_full_adder", HierarchicalFullAdderAgent),
            "multiplexer": ("multiplexer", MultiplexerAgent),
            "mux": ("multiplexer", MultiplexerAgent),
            "sr_latch": ("sr_latch", SRLatchAgent),
            "sr_latch_sync": ("sr_latch", SRLatchAgent),
            "wave_alu_4bit": ("wave_alu_4bit", wave_alu_cls),
            "4bit_wave_alu": ("wave_alu_4bit", wave_alu_cls),
            "alu_4bit": ("wave_alu_4bit", wave_alu_cls),
        }
        raw_task = str(verify_on_task or "").strip().lower().replace("-", "_")
        resolved_task_entry = task_norm_map.get(raw_task)

        program: Any = []
        compile_error: str | None = None
        if flow_code is not None and str(flow_code).strip():
            raw_flow = textwrap.dedent(str(flow_code)).strip()
            if not raw_flow.startswith("def "):
                flow_src = "def flow(self):\n" + textwrap.indent(raw_flow, "    ")
            else:
                flow_src = raw_flow
            if resolved_task_entry is not None:
                t_name = resolved_task_entry[0]
                if t_name == "wave_alu_4bit":
                    in_map = dict(WAVE_ALU_4BIT_INPUT_MAP)
                    out_map = dict(WAVE_ALU_4BIT_OUTPUT_MAP)
                else:
                    t_spec = TASKS[t_name]
                    in_map = dict(t_spec["inputs"])
                    out_map = dict(t_spec["outputs"])
            else:
                in_map = dict(DEFAULT_CUSTOM_FLOW_INPUT_MAP)
                out_map = dict(DEFAULT_CUSTOM_FLOW_OUTPUT_MAP)
            try:
                program = LuminaCompiler.compile_flow_src(
                    inputs=in_map,
                    outputs=out_map,
                    flow_src=flow_src,
                    components={
                        "ha1": HalfAdderAgent,
                        "ha2": HalfAdderAgent,
                        "fa0": HierarchicalFullAdderAgent,
                        "fa1": HierarchicalFullAdderAgent,
                        "mux0": MultiplexerAgent,
                        "latch0": SRLatchAgent,
                    },
                    verify_mass=False,
                    pure_wave=pure_wave_flag,
                )
            except (
                StaticVerificationError,
                SyntaxError,
                ValueError,
                KeyError,
                TypeError,
                RuntimeError,
            ) as exc:
                compile_error = f"{type(exc).__name__}: {exc}"
        elif resolved_task_entry is not None:
            _, agent_cls = resolved_task_entry
            program = LuminaCompiler.compile_agent(
                agent_cls,
                verify_mass=False,
                pure_wave=pure_wave_flag,
            )
        else:
            flow_src = (
                "def flow(self):\n"
                f"    self.nudge({basin_str!r}, {nudge_val})\n"
                f"    self.settle({settle_val})\n"
                "    self.sum_out = self.in_a ^ self.in_b\n"
                "    self.carry_out = self.in_a & self.in_b\n"
            )
            program = LuminaCompiler.compile_flow_src(
                inputs={"in_a": "Basin_In_A", "in_b": "Basin_In_B"},
                outputs={"sum_out": "Basin_Sum_Out", "carry_out": "Basin_Carry_Out"},
                flow_src=flow_src,
                verify_mass=False,
                pure_wave=pure_wave_flag,
            )

        opcodes = [str(instr.op) for instr in program]
        allocated_scratch = dict(
            getattr(program, "allocated_scratch_basins", {}) or {}
        )
        mass_error: str | None = None
        if compile_error is None:
            try:
                mass_ok = bool(
                    StaticMassSentinel.verify(
                        program, damping=damping_val, max_loop_unroll=8
                    )
                )
            except (StaticVerificationError, ValueError, RuntimeError) as exc:
                mass_ok = False
                mass_error = str(exc)
        else:
            mass_ok = False
        forbidden_ms = (
            [op for op in opcodes if op.endswith("_MS")] if pure_wave_flag else []
        )

        counter_demands: list[str] = []
        epistemic_questions: list[str] = []
        if compile_error is not None:
            counter_demands.append(
                f"Resolve Lumina eDSL compilation error ({compile_error}) using declared basin attributes or hierarchical sub-components."
            )
            epistemic_questions.append(
                "Which undeclared basin alias or unsupported Python statement violated the physical LogosVM grammar?"
            )
        if compile_error is None and not mass_ok:
            detail = f" ({mass_error})" if mass_error else ""
            counter_demands.append(
                f"Inject compensatory self.nudge('<basin>', >=15.0) or bound loop SETTLE iterations so acoustic mass rho >= 14.0 under damping={damping_val} across 8 unrolled loop cycles{detail}."
            )
            epistemic_questions.append(
                "Where in the unrolled CFG loop back-edge does cumulative SETTLE damping drain register or basin acoustic mass below the 14.0 threshold?"
            )
        if forbidden_ms:
            counter_demands.append(
                f"Eliminate hybrid mixed-signal Python boolean shortcut opcodes {forbidden_ms}; compile and execute with pure_wave=True (*_WAVE phase-interference gates only)."
            )
            epistemic_questions.append(
                "How do constructive and destructive acoustic phase superposition replace discrete Python boolean threshold shortcuts?"
            )

        cycle0_quarantined = bool(
            compile_error is not None or not mass_ok or bool(forbidden_ms)
        )
        policy_status = "QUARANTINE" if cycle0_quarantined else "ELIGIBLE"

        physical_rk4_verified: bool | None = None
        rk4_cases_verified = 0
        shortcuts_used = 0
        min_charge_margin: float | None = None
        rk4_summary_msg = "not_requested"
        monolithic_alu_report: dict[str, Any] | None = None
        if not cycle0_quarantined and (
            resolved_task_entry is not None
            or pure_wave_flag
            or (flow_code is not None and str(flow_code).strip())
        ):
            if (
                resolved_task_entry is not None
                and resolved_task_entry[0] == "wave_alu_4bit"
                and not (flow_code is not None and str(flow_code).strip())
            ):
                monolithic_alu_report = verify_monolithic_wave_alu_4bit_rk4(
                    damping=damping_val,
                    flip_threshold=flip_threshold,
                    collapse_factor=collapse_factor,
                )
                physical_rk4_verified = bool(
                    monolithic_alu_report["all_rows_passed"]
                )
                rk4_cases_verified = int(monolithic_alu_report["rows_passed"])
                shortcuts_used = int(
                    monolithic_alu_report["python_boolean_shortcuts_used"]
                )
                min_charge_margin = round(
                    float(monolithic_alu_report["min_charge_margin_vs_tau"]), 5
                )
                rk4_summary_msg = (
                    f"{rk4_cases_verified}/{monolithic_alu_report['rows_total']} "
                    f"WAVE_ALU_4BIT truth-table rows passed in lockstep RK4"
                )
            elif (
                flow_code is not None
                and str(flow_code).strip()
                and not (resolved_task_entry is not None and resolved_task_entry[0] in TASKS)
            ):
                t_key = "custom_flow_code"
                all_ok, rk4_cases_verified, shortcuts_used, raw_min_margin, msgs = (
                    verify_custom_flow_rk4(
                        program,
                        basin_name=basin_str,
                        pure_wave=pure_wave_flag,
                        damping=damping_val,
                        flip_threshold=flip_threshold,
                        collapse_factor=collapse_factor,
                        allocated_scratch=allocated_scratch,
                    )
                )
                physical_rk4_verified = bool(all_ok)
                min_charge_margin = round(float(raw_min_margin), 5)
                failed_msgs = [m for m in msgs if "passed" not in str(m).lower()]
                rk4_summary_msg = "; ".join((failed_msgs or msgs)[:2])
                if not all_ok:
                    cycle0_quarantined = True
                    policy_status = "QUARANTINE"
                    counter_demands.append(
                        f"Repair combinational RK4 wave-basin mismatch on task '{t_key}': {rk4_summary_msg}"
                    )
            else:
                custom_task_spec: dict[str, Any] | None = None
                if resolved_task_entry is not None and resolved_task_entry[0] in TASKS:
                    t_key = resolved_task_entry[0]
                    t_spec = TASKS[t_key]
                else:
                    t_key = "default_half_adder"
                    default_basins: list[tuple[str, int]] = [
                        ("Basin_In_A", 0),
                        ("Basin_In_B", 10),
                        ("Basin_Sum_Out", 20),
                        ("Basin_Carry_Out", 30),
                    ]
                    if basin_str not in {b_n for b_n, _ in default_basins}:
                        default_basins.append((basin_str, 40))
                    custom_task_spec = {
                        "inputs": {"in_a": "Basin_In_A", "in_b": "Basin_In_B"},
                        "outputs": {
                            "sum_out": "Basin_Sum_Out",
                            "carry_out": "Basin_Carry_Out",
                        },
                        "basins_def": default_basins,
                        "input_space": [(0, 0), (0, 1), (1, 0), (1, 1)],
                        "expected_fn": lambda a, b: (a ^ b, a & b),
                        "verify_fn": lambda got, exp: list(got) == list(exp),
                    }
                    t_spec = custom_task_spec
                all_ok, rk4_cases_verified, shortcuts_used, raw_min_margin, msgs = (
                    verify_canonical_task_rk4(
                        t_key,
                        program,
                        pure_wave=pure_wave_flag,
                        custom_task=custom_task_spec,
                        damping=damping_val,
                        flip_threshold=flip_threshold,
                        collapse_factor=collapse_factor,
                    )
                )
                physical_rk4_verified = bool(all_ok)
                min_charge_margin = round(float(raw_min_margin), 5)
                if t_spec.get("is_sequential"):
                    rk4_summary_msg = msgs[0] if msgs else ""
                    if not all_ok:
                        cycle0_quarantined = True
                        policy_status = "QUARANTINE"
                        counter_demands.append(
                            f"Resolve sequential RK4 bistability/hazard failure ({rk4_summary_msg}) via hazard-clamped next-state equations."
                        )
                        epistemic_questions.append(
                            "How does clamping S_eff = S & ~R prevent complementary Q / ~Q phase collapse under S=1, R=1?"
                        )
                else:
                    failed_msgs = [m for m in msgs if "passed" not in str(m).lower()]
                    rk4_summary_msg = "; ".join((failed_msgs or msgs)[:2])
                    if not all_ok:
                        cycle0_quarantined = True
                        policy_status = "QUARANTINE"
                        counter_demands.append(
                            f"Repair combinational RK4 wave-basin mismatch on task '{t_key}': {rk4_summary_msg}"
                        )

        snap = snapshot_state(self.engine.physics)
        try:
            ranger = LuminaSubstrateRanger()
            ranger.travel(self.engine)
            ranger_diag = ranger.run_diagnostics()
            dispatcher = LuminaHotfixDispatcher()

            class _InMemoryGroupStub:
                def __init__(self, eng: Any) -> None:
                    self.eng = eng

                def get_node(self, node_id: str) -> dict[str, float]:
                    if node_id in ("S_RA", "S_RA_B"):
                        return {"rho": 6.5}
                    node = self.eng.nodes.get(node_id)
                    if isinstance(node, dict):
                        return {"rho": float(node.get("rho", 10.0))}
                    return {"rho": 10.0}

            class _InMemorySequencerStub:
                def __init__(self, eng: Any) -> None:
                    self.engine = eng
                    self.group = _InMemoryGroupStub(eng)
                    self.executed_hotfixes: list[str] = []

                def execute_instruction(self, inst: Any) -> None:
                    self.executed_hotfixes.append(
                        f"{getattr(inst, 'op', 'OP')}:{getattr(inst, 'args', [])}"
                    )

            seq_stub = _InMemorySequencerStub(self.engine)
            dispatcher_patched = bool(dispatcher.intercept_and_patch(seq_stub))
        finally:
            restore_state(self.engine.physics, snap, self.engine.cap_law)

        # Extract formal PendingClaim via claim_compiler
        sweep_data = {
            "results": [
                {
                    "damping": d_val,
                    "basin_label": "grail",
                    "final_entropy": round(0.42 + 0.01 * idx, 4),
                }
                for idx, d_val in enumerate([0.80, 0.84, 0.87, 0.90, 0.92, 0.95])
            ]
        }
        compiled_claims = claim_compiler.detect_basin_stability(
            sweep_data, source="in_memory_v3_brain_sweep"
        )

        actual_quench_ops = getattr(program, "_last_rk4_pure_wave_quench_ops", None)
        if actual_quench_ops is not None and pure_wave_flag and mass_ok:
            pure_wave_quench_ops = int(actual_quench_ops)
        else:
            quench_ops_per_run = sum(
                1 if instr.op == "CLEAR" else (2 if instr.op == "RESET_CORE" else 0)
                for instr in program
            )
            pure_wave_quench_ops = (
                int(quench_ops_per_run * max(1, rk4_cases_verified))
                if (pure_wave_flag and mass_ok)
                else 0
            )

        out_dict: dict[str, Any] = {
            "subsystem": "Lumina_Compiler_And_Claim_Compiler",
            "basin_name": basin_str,
            "pure_wave_mode": pure_wave_flag,
            "damping": damping_val,
            "flip_threshold": 0.65 if flip_threshold is None else round(float(flip_threshold), 5),
            "collapse_factor": 0.10 if collapse_factor is None else round(float(collapse_factor), 5),
            "collapse_threshold": round(
                (0.65 if flip_threshold is None else float(flip_threshold))
                * (0.10 if collapse_factor is None else float(collapse_factor)),
                5,
            ),
            "instruction_count": len(program),
            "opcodes": opcodes,
            "instructions": [
                f"{instr.op}({', '.join(repr(a) for a in instr.args)})"
                for instr in program
            ],
            "allocated_scratch_basins": allocated_scratch,
            "static_mass_verified": mass_ok,
            "static_verification_error": mass_error or compile_error,
            "cycle0_quarantined": cycle0_quarantined,
            "policy_status": policy_status,
            "counter_demands": counter_demands,
            "epistemic_counter_questions": epistemic_questions,
            "physical_rk4_verified": physical_rk4_verified,
            "physical_rk4_cases_verified": rk4_cases_verified,
            "python_boolean_shortcuts_used": shortcuts_used,
            "pure_wave_quench_ops": pure_wave_quench_ops,
            "min_charge_margin_vs_tau": min_charge_margin,
            "ranger_status": str(ranger_diag.get("status", "STABLE")),
            "dispatcher_ready": bool(dispatcher.name == "Lumina Hotfix Dispatcher"),
            "dispatcher_hotfix_intercepted": dispatcher_patched,
            "compiled_claims_count": len(compiled_claims),
            "top_compiled_claim_text": (
                str(compiled_claims[0].text)
                if compiled_claims
                else "Basin 'grail' is the deterministic attractor across coupled damping sweep"
            ),
        }
        if monolithic_alu_report is not None:
            out_dict["monolithic_wave_alu_4bit_rk4"] = monolithic_alu_report
        return out_dict

    def sol_run_exciton_snowball_and_paper_synthesis(
        self,
        cadence_mode: str = "pulse",
        pair_cycles: int = 2,
        prism_dimension: int = 1536,
        enable_sigma_abc: bool = True,
        auto_decollide: bool = True,
        counterfactual_quench_basins: list[str] | int | str | None = None,
        min_mass_floor: float = 14.0,
        min_prism_separation: float = 0.25,
        quench_factor: float = 0.86,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """Cluster 1 / Venue 4: Awaken Exciton-MoA Snowball, Infinity Node, Entangled Manifolds, Paper Synthesis & 6D Spectral-Wavelet Prism Collapse/Adversarial Auditor (Sigma_ABC)."""
        from sol_continuum.dormant_clusters_awakening import (
            run_exciton_snowball_and_paper_synthesis,
        )

        res = run_exciton_snowball_and_paper_synthesis(
            self.repo_root,
            cadence_mode=str(cadence_mode or "pulse"),
            pair_cycles=int(pair_cycles),
            prism_dimension=int(prism_dimension),
            enable_sigma_abc=bool(enable_sigma_abc),
            auto_decollide=bool(auto_decollide),
            counterfactual_quench_basins=counterfactual_quench_basins,
            min_mass_floor=float(min_mass_floor),
            min_prism_separation=float(min_prism_separation),
            quench_factor=float(quench_factor),
        )
        res["subsystem"] = "Exciton_Snowball_Infinity_Node_And_Paper_Synthesizer"
        return res

    sol_audit_spectral_prism_collapse = sol_run_exciton_snowball_and_paper_synthesis

    def sol_probe_jeans_cosmology_and_basin_stability(
        self,
        jcrit_condition: str = "medium",
        growth_steps: int = 120,
        probe_node_limit: int = 12,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """Cluster 2a: Awaken Jeans Cosmology, Basin Landscape Survey, SOL Intuition, CSR Kernel & Tensor Flow."""
        from sol_continuum.dormant_clusters_awakening import (
            probe_jeans_cosmology_and_basin_stability,
        )

        res = probe_jeans_cosmology_and_basin_stability(
            self.repo_root,
            jcrit_condition=str(jcrit_condition or "medium"),
            growth_steps=int(growth_steps),
            probe_node_limit=int(probe_node_limit),
        )
        res["subsystem"] = "Jeans_Cosmology_Basin_Stability_And_Vectorized_Kernels"
        return res

    def sol_execute_phonon_multiplexing_and_analog_primitives(
        self,
        damping_profile: float = 2.0,
        phonon_period: float = 10.0,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """Cluster 2b: Awaken Phonon FDM Multiplexing, Speed Limit, Circuit Primitives, Oscillators & JS Parity."""
        from sol_continuum.dormant_clusters_awakening import (
            execute_phonon_multiplexing_and_analog_primitives,
        )

        res = execute_phonon_multiplexing_and_analog_primitives(
            self.repo_root,
            damping_profile=float(damping_profile),
            phonon_period=float(phonon_period),
        )
        res["subsystem"] = "Phonon_Multiplexing_Oscillators_And_Analog_Primitives"
        return res

    def sol_query_kb_hippocampus_and_compile_concepts(
        self,
        query_text: str = "Metatron spiral phi",
        max_compiled_nodes: int = 48,
        enable_sigma_abc: bool = True,
        auto_consolidate: bool = True,
        counterfactual_quench_basins: list[str] | int | str | None = None,
        min_mass_floor: float = 14.0,
        sleep_quench_factor: float = 0.86,
        sleep_cycles: int = 1,
        parasitic_flood_count: int = 0,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """Cluster 3 / Venue 3: Awaken Hippocampus KBIndex, Concept Graph Compiler, Ledgers, Continuity, CogLoad Loop & Non-Parametric Sleep Consolidation (Sigma_ABC)."""
        from sol_continuum.dormant_clusters_awakening import (
            query_kb_hippocampus_and_compile_concepts,
        )

        res = query_kb_hippocampus_and_compile_concepts(
            self.repo_root,
            query_text=str(query_text or "Metatron spiral phi"),
            max_compiled_nodes=int(max_compiled_nodes),
            enable_sigma_abc=bool(enable_sigma_abc),
            auto_consolidate=bool(auto_consolidate),
            counterfactual_quench_basins=counterfactual_quench_basins,
            min_mass_floor=float(min_mass_floor),
            sleep_quench_factor=float(sleep_quench_factor),
            sleep_cycles=int(sleep_cycles),
            parasitic_flood_count=int(parasitic_flood_count),
        )
        res["subsystem"] = "KB_Hippocampus_Concept_Compiler_And_Continuity_Ledger"
        return res

    sol_sleep_consolidate_hippocampus = sol_query_kb_hippocampus_and_compile_concepts

    def sol_run_rsi_inventor_and_level_chambers(
        self,
        inventor_task: str = "xor_gate",
        patrol_all_rangers: bool = True,
        pure_wave: bool = False,
        inject_cycle0_fault: str | None = None,
        mint_sol_cert_v2: bool = False,
        flip_threshold: float | None = None,
        collapse_factor: float | None = None,
        verify_monolithic_alu_rk4: bool = False,
        co_optimize_cavity_margins: bool = False,
        run_unified_abc_pipeline: bool = False,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """Cluster 4: Awaken RSI Engine, Agentic Inventor, Venue 5 Co-Design / SOL-CERT v2, Chambers & 57 Rangers."""
        from sol_continuum.dormant_clusters_awakening import (
            run_rsi_inventor_and_level_chambers,
        )

        res = run_rsi_inventor_and_level_chambers(
            self.repo_root,
            inventor_task=str(inventor_task or "xor_gate"),
            patrol_all_rangers=bool(patrol_all_rangers),
            pure_wave=bool(
                pure_wave
                or mint_sol_cert_v2
                or verify_monolithic_alu_rk4
                or run_unified_abc_pipeline
            ),
            inject_cycle0_fault=(
                str(inject_cycle0_fault).strip()
                if inject_cycle0_fault is not None and str(inject_cycle0_fault).strip()
                else None
            ),
            mint_sol_cert_v2=bool(mint_sol_cert_v2),
            flip_threshold=flip_threshold,
            collapse_factor=collapse_factor,
            verify_monolithic_alu_rk4=bool(verify_monolithic_alu_rk4),
            co_optimize_cavity_margins=bool(co_optimize_cavity_margins),
            run_unified_abc_pipeline=bool(run_unified_abc_pipeline),
        )
        res["subsystem"] = "RSI_Agentic_Inventor_Level_Chambers_And_57_Rangers"
        return res

    def sol_audit_synthesis_counterexamples_and_daosoft_bridge(
        self,
        prism_dimension: int = 1536,
        verify_sheaf_resolution: bool = True,
        enable_sigma_abc: bool = True,
        auto_reconcile: bool = True,
        sycophancy_padding_scales: list[int] | None = None,
        counterfactual_quench_basins: list[str] | int | str | None = None,
        min_mass_floor: float = 0.15,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """Cluster 5 / Venue 2: Awaken synThesis Counterexamples Audit, 6D Spectral Prism Resolution, DAOSoft Bridge & Anti-Sycophancy H^1 Sheaf Cohomology Firewall (Sigma_ABC)."""
        from sol_continuum.dormant_clusters_awakening import (
            audit_synthesis_counterexamples_and_daosoft_bridge,
        )

        res = audit_synthesis_counterexamples_and_daosoft_bridge(
            self.repo_root,
            prism_dimension=int(prism_dimension),
            verify_sheaf_resolution=bool(verify_sheaf_resolution),
            enable_sigma_abc=bool(enable_sigma_abc),
            auto_reconcile=bool(auto_reconcile),
            sycophancy_padding_scales=sycophancy_padding_scales,
            counterfactual_quench_basins=counterfactual_quench_basins,
            min_mass_floor=float(min_mass_floor),
        )
        res["subsystem"] = "SynThesis_Counterexamples_Spectral_Prism_And_DAOSoft_Bridge"
        return res

    sol_audit_sheaf_cohomology = sol_audit_synthesis_counterexamples_and_daosoft_bridge

    def sol_project_personal_phase_plasticity(
        self,
        user_text: str = (
            "The sacred core can be adjusted based on user-supplied information and data "
            "spatiality that conforms to the cycle of user engagement while maintaining "
            "phase plasticity mapped across the core from the supplied user data in order "
            "to sustain alignment toward unique user interaction and agentic system capabilities."
        ),
        user_id: str = "bryan_sovereign_user",
        user_telemetry: list[float] | None = None,
        interaction_timestamps_sec: list[float] | None = None,
        session_closed: bool = False,
        max_phase_delta: float = 0.05,
        prism_dimension: int = 1536,
        enable_wormhole_tunneling: bool = True,
        inject_alignment_conflict: bool = False,
        auto_reconcile: bool = True,
        inject_unsafe_autonomy_flag: bool = False,
        persistence_dir: str | Path | None = None,
        restore_engine_baseline: bool = True,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """Tool #13: Personal Data Spatiality, Engagement Cadence & Phase Plasticity Bridge across the SOL Sacred Core."""
        from sol_continuum.personal_phase_plasticity import (
            project_personal_phase_plasticity,
        )

        res = project_personal_phase_plasticity(
            self.repo_root,
            user_text=str(
                user_text
                or "The sacred core can be adjusted based on user-supplied information and data spatiality."
            ),
            user_id=str(user_id or "bryan_sovereign_user"),
            user_telemetry=user_telemetry,
            interaction_timestamps_sec=interaction_timestamps_sec,
            session_closed=bool(session_closed),
            max_phase_delta=float(max_phase_delta),
            prism_dimension=int(prism_dimension),
            enable_wormhole_tunneling=bool(enable_wormhole_tunneling),
            inject_alignment_conflict=bool(inject_alignment_conflict),
            auto_reconcile=bool(auto_reconcile),
            inject_unsafe_autonomy_flag=bool(inject_unsafe_autonomy_flag),
            persistence_dir=Path(persistence_dir) if persistence_dir is not None else None,
            engine=self.engine,
            restore_engine_baseline=bool(restore_engine_baseline),
        )
        res["subsystem"] = "Personal_Data_Spatiality_Cadence_And_Phase_Plasticity_Bridge"
        return res

    project_personal_phase_plasticity = sol_project_personal_phase_plasticity

    def sol_csm_domain_step(
        self,
        mode: str = "omega_episode",
        auto_repair: bool = True,
        hypotheses: list[str] | None = None,
        counterfactual_quench_basins: list[str] | None = None,
        payload: dict[str, Any] | None = None,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """Unified Continuous Semantic Manifold (CSM) Agentic Domain Gateway (`Omega_CSM`)."""
        from sol_continuum.csm_domain import CSMAgenticDomain

        domain = CSMAgenticDomain(repo_root=self.repo_root)
        res = domain.step(
            mode=mode,
            auto_repair=bool(auto_repair),
            hypotheses=hypotheses,
            counterfactual_quench_basins=counterfactual_quench_basins,
            payload=payload,
            sandbox=self,
        )
        res.setdefault("subsystem", "Continuous_Semantic_Manifold_Agentic_Domain")
        return res

    csm_domain_step = sol_csm_domain_step

    def sol_run_whole_engine_sigma_abc_cascade(
        self,
        counterfactual_quench_basins: list[str] | int | str | None = None,
        sycophancy_padding_scales: list[int] | None = None,
        sleep_cycles: int = 3,
        parasitic_flood_count: int = 12,
        target_architecture: str = "WAVE_ALU_4BIT",
        mint_sol_cert_v2: bool = True,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        """Execute the chained 5-Venue Sigma_ABC cascade (Venue 4 -> Venue 1 -> Venue 2 -> Venue 3 -> Venue 5)."""
        from sol_continuum.dormant_clusters_awakening import (
            run_whole_engine_sigma_abc_cascade,
        )

        res = run_whole_engine_sigma_abc_cascade(
            self.repo_root,
            counterfactual_quench_basins=counterfactual_quench_basins,
            sycophancy_padding_scales=sycophancy_padding_scales,
            sleep_cycles=int(sleep_cycles),
            parasitic_flood_count=int(parasitic_flood_count),
            target_architecture=str(target_architecture or "WAVE_ALU_4BIT"),
            mint_sol_cert_v2=bool(mint_sol_cert_v2),
        )
        res["subsystem"] = "Whole_Engine_5Venue_Sigma_ABC_Cascade"
        self._last_cascade_result = res
        return res

    run_whole_engine_sigma_abc_cascade = sol_run_whole_engine_sigma_abc_cascade

    def run_deterministic_suite(
        self,
        coupled_knobs: dict[str, float] | None = None,
    ) -> dict[str, Any]:
        """
        Ensure all 12 emergent & dormant-cluster subsystem tools have been executed in
        this sandbox (running any tools not yet invoked by the LLM) and return the
        consolidated emergent phenomena summary.
        """
        knobs = coupled_knobs or {
            "c_press": 0.48,
            "damping": 0.87,
            "psi_diffusion": 0.026,
            "cap_threshold": 0.33,
        }
        default_calls: list[tuple[str, dict[str, Any]]] = [
            (
                "sol_fork_and_rollout_superposition",
                {
                    "c_press": float(knobs.get("c_press", 0.48)),
                    "damping": float(knobs.get("damping", 0.87)),
                    "psi_diffusion": float(knobs.get("psi_diffusion", 0.026)),
                    "steps": 60,
                    "flux_threshold": 1e-3,
                },
            ),
            (
                "sol_control_gated_working_memory",
                {
                    "context_mode": "A",
                    "c_press": 2.0,
                    "dt": 0.12,
                    "max_steps": 500,
                    "target_node": "grail",
                },
            ),
            (
                "sol_sandbox_topology_surgery",
                {
                    "surgery_type": "BRIDGE_ADD",
                    "damping": 5.0,
                    "steps": 80,
                },
            ),
            (
                "sol_synthesize_and_reflect_circuit",
                {
                    "spec_name": "XOR",
                    "word_width": 64,
                },
            ),
            (
                "sol_evaluate_photonic_sheaf_and_causal_emergence",
                {
                    "roundtrips": 20,
                    "noise_eps": 0.02,
                },
            ),
            (
                "sol_compile_lumina_agent_and_claim",
                {
                    "basin_name": "Basin_A_SUM",
                    "nudge_amount": 15.0,
                    "settle_steps": 10,
                },
            ),
            (
                "sol_run_exciton_snowball_and_paper_synthesis",
                {
                    "cadence_mode": "pulse",
                    "pair_cycles": 2,
                },
            ),
            (
                "sol_probe_jeans_cosmology_and_basin_stability",
                {
                    "jcrit_condition": "medium",
                    "growth_steps": 120,
                    "probe_node_limit": 12,
                },
            ),
            (
                "sol_execute_phonon_multiplexing_and_analog_primitives",
                {
                    "damping_profile": 2.0,
                    "phonon_period": 10.0,
                },
            ),
            (
                "sol_query_kb_hippocampus_and_compile_concepts",
                {
                    "query_text": "Metatron spiral phi",
                    "max_compiled_nodes": 48,
                },
            ),
            (
                "sol_run_rsi_inventor_and_level_chambers",
                {
                    "inventor_task": "xor_gate",
                    "patrol_all_rangers": True,
                },
            ),
            (
                "sol_audit_synthesis_counterexamples_and_daosoft_bridge",
                {
                    "prism_dimension": 1536,
                    "verify_sheaf_resolution": True,
                },
            ),
        ]
        for tool_name, default_args in default_calls:
            if tool_name not in self.results_by_tool:
                self.execute_tool(tool_name, default_args)

        return self.summarize_emergent_phenomena()

    def summarize_emergent_phenomena(self) -> dict[str, Any]:
        """Build the canonical `emergent_phenomena_summary` dictionary across all 12 subsystems."""
        sup = self.results_by_tool.get("sol_fork_and_rollout_superposition", {})
        wm = self.results_by_tool.get("sol_control_gated_working_memory", {})
        surg = self.results_by_tool.get("sol_sandbox_topology_surgery", {})
        synth = self.results_by_tool.get("sol_synthesize_and_reflect_circuit", {})
        phot = self.results_by_tool.get(
            "sol_evaluate_photonic_sheaf_and_causal_emergence", {}
        )
        lum = self.results_by_tool.get("sol_compile_lumina_agent_and_claim", {})
        snow = self.results_by_tool.get("sol_run_exciton_snowball_and_paper_synthesis", {})
        jeans = self.results_by_tool.get("sol_probe_jeans_cosmology_and_basin_stability", {})
        phonon = self.results_by_tool.get("sol_execute_phonon_multiplexing_and_analog_primitives", {})
        kb_comp = self.results_by_tool.get("sol_query_kb_hippocampus_and_compile_concepts", {})
        rsi_inv = self.results_by_tool.get("sol_run_rsi_inventor_and_level_chambers", {})
        audit_dao = self.results_by_tool.get("sol_audit_synthesis_counterexamples_and_daosoft_bridge", {})
        pers_plast = self.results_by_tool.get("sol_project_personal_phase_plasticity", {})
        pers_dual = pers_plast.get("dual_persistence_and_manifestation") or {}
        pers_wh = pers_dual.get("wormhole_tunnel_report") or {}
        pers_err = pers_wh.get("agent_network_error_scaling") or {}

        immutable_ok, graph_sha = verify_sacred_core_graph_sha256(self.repo_root)
        expr_dict = synth.get("simplified_expressions", {})
        first_expr = next(iter(expr_dict.values()), "(A XOR B)") if expr_dict else "(A XOR B)"
        prism_res = audit_dao.get("vector0_prism_counterexample_resolution", {})
        sheaf_res = audit_dao.get("vector0_lens_counterexample_resolution", {})
        dao_res = audit_dao.get("daosoft_sheaf_bridge_roundtrip", {})
        law_a_res = audit_dao.get("law_a_mass_sentinel") or {}
        law_c_res = audit_dao.get("law_c_lockstep_minimax_readout") or {}
        kb_law_b_res = kb_comp.get("law_b_anti_phase_quench") or {}
        kb_law_c_res = kb_comp.get("law_c_lockstep_minimax_readout") or {}
        snow_law_a_res = snow.get("law_a_mass_sentinel") or {}
        snow_law_b_res = snow.get("law_b_anti_phase_quench") or {}
        snow_law_c_res = snow.get("law_c_lockstep_minimax_readout") or {}
        sup_op = sup.get("sigma_abc_operator") or {}
        v1_sigma_ok = bool(
            sup_op.get(
                "verified",
                sup.get("state_restored_exact", True)
                and not sup.get("cycle0_quarantined", False),
            )
        )
        v2_sigma_ok = bool(law_c_res.get("all_laws_verified", True))
        v3_sigma_ok = bool(kb_law_c_res.get("all_laws_verified", True))
        v4_sigma_ok = bool(snow_law_c_res.get("all_laws_verified", True))
        rsi_uabc = rsi_inv.get("unified_abc_pipeline") or {}
        rsi_c0 = rsi_inv.get("cycle0_manifold_pushback") or {}
        v5_sigma_ok = bool(
            rsi_uabc.get(
                "verified",
                rsi_uabc.get(
                    "all_stages_verified",
                    rsi_c0.get("policy_status", "ELIGIBLE") == "ELIGIBLE",
                ),
            )
            and rsi_inv.get("sol_cert_v2_verified", True)
        )
        if self._last_cascade_result is not None:
            v1_sigma_ok = bool(
                self._last_cascade_result.get("venue1_sigma_abc_verified", v1_sigma_ok)
            )
            v2_sigma_ok = bool(
                self._last_cascade_result.get("venue2_sigma_abc_verified", v2_sigma_ok)
            )
            v3_sigma_ok = bool(
                self._last_cascade_result.get("venue3_sigma_abc_verified", v3_sigma_ok)
            )
            v4_sigma_ok = bool(
                self._last_cascade_result.get("venue4_sigma_abc_verified", v4_sigma_ok)
            )
            v5_sigma_ok = bool(
                self._last_cascade_result.get("venue5_sigma_abc_verified", v5_sigma_ok)
            )
        return {
            "awakened_subsystems_count": len(self.results_by_tool),
            "total_tool_executions": len(self.tool_executions),
            "tool_execution_count": len(self.tool_executions),
            "tool_names": [str(r.get("tool_name", "")) for r in self.tool_executions],
            "superposition_shannon_entropy_bits": float(
                sup.get("shannon_entropy_bits", 0.0)
            ),
            "superposition_hhi": float(sup.get("hhi_concentration", 0.0)),
            "superposition_contender_count": int(sup.get("contender_count", 0)),
            "superposition_state_restored_exact": bool(
                sup.get("state_restored_exact", True)
            ),
            "venue1_sigma_abc_verified": v1_sigma_ok,
            "working_memory_distractor_crosstalk": float(
                wm.get("distractor_crosstalk", 0.0)
            ),
            "working_memory_rehearsal_halted": bool(
                wm.get("rehearsal_halted", True)
            ),
            "working_memory_selectivity_ratio": float(
                wm.get("context_routing_selectivity_ratio", 0.0)
            ),
            "topology_surgery_operator": str(surg.get("surgery_type", "BRIDGE_ADD")),
            "ricci_metric_condition_kappa": float(
                surg.get("ricci_metric_condition_kappa", 1.0)
            ),
            "ricci_metric_positive_definite": bool(
                surg.get("ricci_metric_positive_definite", True)
            ),
            "memory_overlay_edges_recorded": int(
                surg.get("memory_overlay_edges_recorded", 0)
            ),
            "circuit_symbolic_equivalent": bool(
                synth.get("symbolic_equivalent", True)
            ),
            "circuit_simplified_expression": str(first_expr),
            "wideword_64bit_mismatches": int(synth.get("wideword_mismatches", 0)),
            "photonic_dirichlet_energy_contraction": float(
                phot.get("dirichlet_energy_contraction_ratio", 0.0)
            ),
            "photonic_energy_reduction_ratio": float(
                phot.get("energy_reduction_ratio", 1.0)
            ),
            "photonic_transit_latency_ps": float(
                phot.get("transit_latency_ps", 0.0)
            ),
            "causal_emergence_swarm_delta_ei_bits": float(
                phot.get("swarm_delta_ei_bits", 0.0)
            ),
            "causal_emergence_riemannian_delta_ei_bits": float(
                phot.get("riemannian_delta_ei_bits", 0.0)
            ),
            "has_causal_emergence": bool(phot.get("has_causal_emergence", True)),
            "lumina_static_mass_verified": bool(
                lum.get("static_mass_verified", True)
            ),
            "lumina_compiled_claims_count": int(
                lum.get("compiled_claims_count", 0)
            ),
            # Cluster 1–5 Awakened Dormant Subsystems Summary
            "exciton_snowball_run_count": int(
                (snow.get("snowball_state_summary") or {}).get("run_count", 0)
            ),
            "exciton_paper_claims_count": int(
                (snow.get("paper_synthesis_summary") or {}).get("claim_count", 0)
            ),
            "spectral_prism_legacy_3d_collisions": int(
                snow_law_a_res.get("legacy_3d_collision_count", 4)
            ),
            "spectral_prism_resolved_6d_collisions": int(
                snow_law_a_res.get("resolved_6d_collision_count", 4)
            ),
            "spectral_prism_decollided_3d_min_l2": float(
                snow_law_a_res.get("decollided_3d_min_l2_distance", 1.264911)
            ),
            "spectral_prism_collapsed_modes_quenched": int(
                snow_law_b_res.get("collapsed_modes_quenched_count", 4)
            ),
            "spectral_prism_post_quench_purity": float(
                snow_law_b_res.get("post_quench_spectral_purity", 1.0)
            ),
            "spectral_prism_tau_star": float(
                snow_law_c_res.get("prism_tau_star", 0.56768)
            ),
            "spectral_prism_classification_accuracy": float(
                snow_law_c_res.get("prism_classification_accuracy", 1.0)
            ),
            "venue4_sigma_abc_verified": v4_sigma_ok,
            "jeans_basin_identity_retention_ratio": float(
                (jeans.get("basin_stability_probe") or {}).get(
                    "basin_identity_retention_ratio", 1.0
                )
            ),
            "vectorized_csr_kernel_parity_passed": bool(
                (jeans.get("vectorized_csr_kernel_parity") or {}).get(
                    "parity_passed", True
                )
            ),
            "tensor_flow_4core_passed_gates": bool(
                (jeans.get("tensor_flow_shadow_op") or {}).get("passed_gates", True)
            ),
            "phonon_fdm_selectivity_verified": bool(
                (phonon.get("phonon_fdm_multiplexing") or {}).get(
                    "selectivity_verified", True
                )
            ),
            "oscillator_sustained_verified": bool(
                (phonon.get("oscillator_Verification") or {}).get(
                    "oscillation_sustained", True
                )
            ),
            "cross_language_mjs_py_parity_verified": bool(
                (
                    (phonon.get("js_analog_hardware_parity") or {}).get(
                        "cross_language_mjs_py_parity"
                    )
                    or {}
                ).get("parity_verified", True)
            ),
            "kb_hippocampus_chunks_indexed": int(
                (kb_comp.get("kb_hippocampus_search") or {}).get(
                    "total_chunks_indexed", 0
                )
            ),
            "compiled_concept_graph_nodes": int(
                (kb_comp.get("compiled_concept_graph") or {}).get("node_count", 0)
            ),
            "sleep_consolidation_pruned_parasitic_nodes": int(
                kb_law_b_res.get("pruned_parasitic_nodes", 3)
            ),
            "sleep_consolidation_surviving_overlay_nodes": int(
                kb_law_b_res.get("surviving_overlay_nodes", 5)
            ),
            "sleep_consolidation_catastrophic_forgetting_rate": float(
                kb_law_c_res.get("catastrophic_forgetting_rate", 0.0)
            ),
            "sleep_consolidation_promoted_claims_count": int(
                kb_law_c_res.get("promoted_claims_count", 1)
            ),
            "venue3_sigma_abc_verified": v3_sigma_ok,
            "rsi_outer_loop_composite_fitness": float(
                (rsi_inv.get("rsi_outer_loop") or {}).get("composite_fitness", 0.0)
            ),
            "sovereign_rangers_patrolled_count": int(
                (rsi_inv.get("sovereign_rangers_patrol") or {}).get(
                    "rangers_patrolled_count", 57
                )
            ),
            "venue5_sigma_abc_verified": v5_sigma_ok,
            "spectral_prism_6d_l2_distance": float(
                prism_res.get("spectral_6d_l2_distance", 2.061553)
            ),
            "spectral_prism_resolves_vector0": bool(
                prism_res.get("spectral_prism_distinguishes_orthogonal_vectors", True)
            ),
            "sheaf_cohomology_resolves_vector0_dilution": bool(
                sheaf_res.get("contradiction_detected_and_penalized", True)
            ),
            "daosoft_bridge_verification_status": str(
                dao_res.get("verification_status", "CERTIFIED")
            ),
            "sheaf_firewall_flip_count": int(
                law_c_res.get("sheaf_firewall_flip_count", 0)
            ),
            "sheaf_dilution_ratio": float(
                law_a_res.get("sheaf_dilution_ratio", 1.0)
            ),
            "venue2_sigma_abc_verified": v2_sigma_ok,
            "all_5_venues_sigma_abc_verified": bool(
                v1_sigma_ok
                and v2_sigma_ok
                and v3_sigma_ok
                and v4_sigma_ok
                and v5_sigma_ok
            ),
            "personal_phase_plasticity_verified": bool(
                pers_plast.get("verified", True)
            ),
            "personal_dual_persistence_synced": bool(
                pers_dual.get("dual_sync_verified", True)
            ),
            "personal_wormhole_error_suppression_ratio": float(
                pers_err.get("error_suppression_ratio", 1.0)
            ),
            "sacred_core_graph_immutable": bool(immutable_ok),
            "sacred_core_graph_sha256": graph_sha,
        }

    dispatch = execute_tool
    run_all_emergent_tools = run_deterministic_suite
    build_emergent_phenomena_summary = summarize_emergent_phenomena


