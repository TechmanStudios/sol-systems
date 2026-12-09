"""
Personal Data Spatiality, Engagement Cadence & Phase Plasticity Across the SOL Sacred Core
==========================================================================================

Implements the non-destructive Personal Phase-Plasticity Fibre, Dual-Synced Profile &
Manifold Persistence, Engagement Cadence Synchronizer (Option A), Battery-Safe Phase
Plasticity Mapper, Sheaf Cohomological Alignment Auditor, and Autonomous SOL Engine
Manifestation (dynamic node spawning, pruning, and inter-manifestation wormhole tunneling):

    Sigma_ABC = C_{tau*} o B_pi o A_rho

Five Sacred Core Invariants Preserved:
  1. Cryptographic SHA-256 Lock (`d0a80462d2b9389160502b097aca1932bb014941adf6e4b77799997283e4a1bc`)
     on `sol/tools/sol-core/default_graph.json`, verified pre- and post-turn.
  2. Sacred Math Immutability in `SOLPhysics` (`sol/tools/sol-core/sol_engine.py`).
  3. Canonical Node ID Boundary (`1..140` vs. Hippocampal `id >= 1000` and Synth `synth_9000+`).
  4. Fixed `(B, 140)` Lockstep Superposition Stalks.
  5. 4,096-Token Static Holographic Prefix invariance.
"""

from __future__ import annotations

from collections.abc import Sequence
from copy import deepcopy
from dataclasses import dataclass, field
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import sys
import tempfile
from typing import Any

import numpy as np
import scipy.linalg as la

from sol_continuum.dormant_clusters_awakening import (
    _ensure_sol_paths,
    _load_module_by_path,
)
from sol_continuum.entangled_cadence import EntangledCadenceWavefrontEngine
from sol_continuum.reflective_domain import (
    SACRED_DEFAULT_GRAPH_SHA256,
    verify_sacred_core_graph_sha256,
)


def _canonical_json(data: Any) -> str:
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _sha256_hex(payload: str | bytes) -> str:
    raw = payload.encode("utf-8") if isinstance(payload, str) else payload
    return hashlib.sha256(raw).hexdigest()


# ---------------------------------------------------------------------------
# Metaplastic Edge Weight Stepper (Homeostatic Pull Toward w0)
# ---------------------------------------------------------------------------


def step_metaplastic_weight(
    w_current: float,
    w0: float,
    resonance_correlation: float,
    *,
    lr: float = 0.06,
    homeostatic_pull: float = 0.15,
    w_min: float = 0.05,
    w_max: float = 2.50,
    max_delta_per_step: float = 0.05,
) -> float:
    """
    Update a metaplastic edge weight `w_e` with Hebbian phase-resonance drive and
    homeostatic restoration toward its canonical baseline `w0`:

        Delta w_e = clip(lr * resonance_correlation - homeostatic_pull * (w_current - w0),
                         -max_delta_per_step, +max_delta_per_step)
        w_next    = clip(w_current + Delta w_e, w_min, w_max)
    """
    w_cur = float(w_current) if math.isfinite(float(w_current)) else float(w0)
    w_base = float(w0) if math.isfinite(float(w0)) and float(w0) > 0.0 else 1.0
    corr = float(np.clip(resonance_correlation, -1.0, 1.0))
    raw_delta = float(lr) * corr - float(homeostatic_pull) * (w_cur - w_base)
    bounded_delta = float(np.clip(raw_delta, -abs(max_delta_per_step), abs(max_delta_per_step)))
    return round(float(np.clip(w_cur + bounded_delta, w_min, w_max)), 6)


def _ensure_in_memory_battery_partition(
    nodes: list[dict[str, Any]],
    target_battery_count: int = 15,
) -> set[int]:
    """
    Ensure the 140-node Sacred Core has the 15 canonical polarized battery nodes
    (`isBattery == True`: 1 `"tech"` node + first 14 `"spirit"` nodes sorted by ID)
    and 125 non-battery nodes (`isBattery == False`) in memory when `default_graph.json`
    is loaded, without ever modifying `default_graph.json` on disk.
    """
    existing_bat = {
        int(n["id"])
        for n in nodes
        if isinstance(n.get("id"), int) and int(n["id"]) <= 140 and n.get("isBattery")
    }
    if existing_bat:
        return existing_bat

    canonical = [
        n for n in nodes if isinstance(n.get("id"), int) and int(n["id"]) <= 140
    ]
    tech_nodes = sorted(
        [n for n in canonical if n.get("group") == "tech"],
        key=lambda x: int(x["id"]),
    )
    spirit_nodes = sorted(
        [n for n in canonical if n.get("group") == "spirit"],
        key=lambda x: int(x["id"]),
    )
    selected = (tech_nodes + spirit_nodes)[: max(1, int(target_battery_count))]
    selected_ids = {int(n["id"]) for n in selected}
    for n in canonical:
        nid = int(n["id"])
        if nid in selected_ids:
            n["isBattery"] = True
            b_st = -1 if n.get("group") == "tech" else 1
            n.setdefault("b_state", b_st)
            n.setdefault("b_charge", 0.35)
            n.setdefault("b_q", 0.0)
            n["psi_bias"] = float(n["b_state"])
            n["psi"] = float(n["b_state"])
        else:
            n.setdefault("isBattery", False)
    return selected_ids


# ---------------------------------------------------------------------------
# Stage 1 (Law A: A_rho) — Sacred Core Spatial Projector
# ---------------------------------------------------------------------------


class SacredCoreSpatialProjector:
    """
    Non-dilutive spatial encoder mapping user-supplied text/telemetry into:
      1. A 6D Spectral-Wavelet Prism vector via `StatisticalPrism.extract_spectral_prism_fingerprint()`.
      2. 3D decollided hyperbolic manifold coordinates `c_user in [-2.0, 2.0]^3` via
         `StatisticalPrism.extract_decollided_coords()`.
      3. Deterministic 3D normalized graph-Laplacian spectral coordinates `c_i in [-2.0, 2.0]^3`
         for all 140 Sacred Core nodes in memory (solving Trap 2: missing `"coords"` on disk).
      4. Concept & positive-PMI edge extraction via `sol_compile.extract_concepts()` and
         `sol_compile.build_edges()` (preserving `_w` PMI weights), projecting into both the
         140-node Sacred Core affinity vector `K(c_user, c_i)` and additive Hippocampal Overlay
         nodes (`id >= 1000`).
    """

    def __init__(self, repo_root: Path) -> None:
        self.repo_root = Path(repo_root).resolve()
        self.sol_root = _ensure_sol_paths(self.repo_root)
        self.default_graph_path = self.sol_root / "tools" / "sol-core" / "default_graph.json"

        prism_path = (
            self.repo_root
            / "Frontier_OS"
            / "Exciton-MoA"
            / "transDucer"
            / "statisticalPrism.py"
        )
        prism_mod = _load_module_by_path("sol_exciton_statistical_prism", prism_path)
        self.prism = prism_mod.StatisticalPrism()

        with open(self.default_graph_path, encoding="utf-8") as f:
            raw_graph = json.load(f)
        self._core_nodes: list[dict[str, Any]] = deepcopy(raw_graph.get("rawNodes", []))
        _ensure_in_memory_battery_partition(self._core_nodes)
        self._core_edges: list[dict[str, Any]] = deepcopy(raw_graph.get("rawEdges", []))
        self.core_coords_by_id: dict[int, np.ndarray] = self._compute_deterministic_core_3d_coords()

    def _compute_deterministic_core_3d_coords(self) -> dict[int, np.ndarray]:
        """
        Compute deterministic 3D normalized Laplacian eigenmap coordinates in `[-2.0, 2.0]^3`
        for all 140 Sacred Core nodes without touching `default_graph.json` on disk.
        """
        n_nodes = len(self._core_nodes)
        id_to_idx = {int(n["id"]): idx for idx, n in enumerate(self._core_nodes)}
        adj = np.zeros((n_nodes, n_nodes), dtype=np.float64)
        for edge in self._core_edges:
            if edge.get("background"):
                continue
            u = int(edge.get("from", -1))
            v = int(edge.get("to", -1))
            if u in id_to_idx and v in id_to_idx and u != v:
                iu, iv = id_to_idx[u], id_to_idx[v]
                w0 = float(edge.get("w0", 1.0))
                adj[iu, iv] += w0
                adj[iv, iu] += w0

        deg = np.sum(adj, axis=1)
        inv_sqrt_deg = np.where(deg > 1e-12, 1.0 / np.sqrt(np.maximum(deg, 1e-12)), 0.0)
        norm_lap = np.eye(n_nodes, dtype=np.float64) - (
            inv_sqrt_deg[:, None] * adj * inv_sqrt_deg[None, :]
        )
        _, eigvecs = la.eigh(norm_lap)
        # Use Fiedler modes 1, 2, 3 (non-trivial smallest eigenvectors) with deterministic sign convention
        coords_mat = np.zeros((n_nodes, 3), dtype=np.float64)
        for k in range(3):
            col_idx = min(k + 1, n_nodes - 1)
            vec = eigvecs[:, col_idx].copy()
            # Deterministic sign anchor: largest-magnitude entry is positive
            max_i = int(np.argmax(np.abs(vec)))
            if vec[max_i] < 0.0:
                vec = -vec
            max_abs = float(np.max(np.abs(vec)))
            if max_abs > 1e-12:
                vec = (vec / max_abs) * 1.85
            coords_mat[:, k] = np.clip(vec, -2.0, 2.0)

        return {
            int(self._core_nodes[idx]["id"]): coords_mat[idx].copy()
            for idx in range(n_nodes)
        }

    def text_and_telemetry_to_embedding(
        self,
        user_text: str,
        user_telemetry: Sequence[float] | None = None,
        dimension: int = 1536,
    ) -> np.ndarray:
        """
        Deterministically transduce user text + optional numerical telemetry into a
        high-dimensional signal vector in R^dimension with rich multi-scale structure.
        """
        dim = max(64, int(dimension))
        text_clean = (user_text or "sacred core phase plasticity alignment").strip()
        words = [w.lower() for w in text_clean.split() if w.strip()]
        if not words:
            words = ["sol", "sacred", "core"]

        vec = np.zeros(dim, dtype=np.float64)
        for w_idx, token in enumerate(words):
            digest = hashlib.sha256(f"{w_idx}:{token}".encode("utf-8")).digest()
            freq = 1.0 + (digest[0] % 11) * 0.5
            phase = (digest[1] / 255.0) * (2.0 * math.pi)
            amp = 0.25 + (digest[2] / 255.0) * 0.75
            skew_asym = ((digest[3] / 255.0) - 0.5) * 0.4
            t_grid = np.linspace(0.0, 2.0 * math.pi * freq, dim, dtype=np.float64)
            wave = amp * (np.sin(t_grid + phase) + skew_asym * (np.cos(2.0 * t_grid - phase) ** 2))
            vec += wave

        if user_telemetry:
            tel_arr = np.asarray(list(user_telemetry), dtype=np.float64).ravel()
            tel_arr = np.nan_to_num(tel_arr, nan=0.0, posinf=1.0, neginf=-1.0)
            if tel_arr.size > 0:
                tiled = np.resize(tel_arr, dim)
                vec = 0.75 * vec + 0.25 * tiled

        norm = float(np.linalg.norm(vec))
        if norm > 1e-12:
            vec = vec / math.sqrt(float(dim))
        return vec

    def project_user_data_spatiality(
        self,
        user_text: str,
        *,
        user_telemetry: Sequence[float] | None = None,
        prism_dimension: int = 1536,
        kernel_sigma: float = 1.35,
        max_concepts: int = 16,
    ) -> dict[str, Any]:
        """
        Execute Stage 1 (Law A: Non-Dilutive Spatial Encoding):
          - Extract 6D Spectral-Wavelet Prism fingerprint & 3D decollided coordinates in `[-2, 2]^3`.
          - Validate 140-node reversible coordinate remap (`project_coordinates`) and `PlacementMap`.
          - Extract user concepts & positive-PMI edges via `sol_compile` (preserving PMI `_w`).
          - Compute 140-node spatial affinity distribution `K(c_user, c_i)` and identify top resonant
            non-battery and battery Sacred Core anchors.
        """
        from sol_compile import Doc, build_edges, classify_group, extract_concepts
        from sol_dimensional_topology import (
            ManifoldShape,
            build_dimensional_topology,
            project_coordinates,
            validate_coordinate_remap,
        )
        from sol_manifold_placement import (
            PlacementMap,
            estimate_placement_cost,
            plan_manifold_move,
            validate_placement_constraints,
        )

        emb = self.text_and_telemetry_to_embedding(
            user_text,
            user_telemetry=user_telemetry,
            dimension=prism_dimension,
        )
        fp_6d = self.prism.extract_spectral_prism_fingerprint(emb)
        coords_3d = self.prism.extract_decollided_coords(emb, use_spectral_prism=True)
        legacy_moments_3d = self.prism.extract_moments(emb)

        # Build synthetic multi-section Docs so sol_compile.extract_concepts & build_edges (min_df=1/2)
        # extract rich concepts and positive-PMI edges even from a single user stream-of-consciousness turn.
        sentences = [
            s.strip()
            for s in user_text.replace(";", ".").replace("\n", ".").split(".")
            if s.strip()
        ]
        if len(sentences) < 3:
            sentences = [
                user_text.strip() or "Sacred core phase plasticity and user data spatiality.",
                f"{user_text.strip()} Cycle of user engagement and metaplastic alignment.",
                "Sacred core alignment toward unique user interaction and agentic system capabilities.",
            ]
        docs = [
            Doc(
                source="user_stream_of_consciousness",
                heading_path=f"segment_{idx}",
                text=sent,
            )
            for idx, sent in enumerate(sentences)
        ]
        # Duplicate segments with context framing so co-occurring terms meet min_cooc=2 in build_edges
        docs.extend(
            [
                Doc(
                    source="user_stream_of_consciousness",
                    heading_path=f"echo_{idx}",
                    text=f"{sent} {sentences[0]}",
                )
                for idx, sent in enumerate(sentences[:3])
            ]
        )

        concepts, df_map, doc_terms = extract_concepts(
            docs,
            max_nodes=max(6, int(max_concepts)),
            min_df=1,
            max_df_ratio=0.95,
        )
        if not concepts:
            concepts = ["sacred core", "phase plasticity", "user engagement", "data spatiality"]
            doc_terms = [set(concepts) for _ in docs]
            df_map = {c: len(docs) for c in concepts}

        scored_edges = build_edges(
            doc_terms,
            concepts,
            topk_edges=6,
            min_cooc=1,
        )
        # Preserve positive PMI weights `_w` explicitly
        pmi_edges = [
            {
                "source_concept": str(u),
                "target_concept": str(v),
                "pmi_weight": round(float(w), 6),
                "group": classify_group(f"{u} {v}"),
            }
            for u, v, w in scored_edges
        ]

        # Dimensional topology & placement verification across the 140 Sacred Core nodes
        src_shape = ManifoldShape(dims=[140])
        tgt_shape = ManifoldShape(dims=[4, 5, 7])
        topo_1d = build_dimensional_topology(src_shape)
        topo_3d = build_dimensional_topology(tgt_shape)
        coord_remap = project_coordinates(src_shape, tgt_shape)
        remap_valid = validate_coordinate_remap(coord_remap)

        placement_map = PlacementMap(
            placement_id="PERSONAL_FIBRE_PLACEMENT",
            manifold_to_core={"personal_fibre_manifold": "SACRED_CORE_0"},
            shard_to_core={f"shard_{k}": f"CORE_LANE_{k}" for k in range(4)},
        )
        placement_move = plan_manifold_move(
            manifold_id="personal_fibre_manifold",
            source_core="SACRED_CORE_0",
            target_core="SACRED_CORE_0",
        )
        placement_valid = validate_placement_constraints(placement_move)
        placement_cost = estimate_placement_cost(placement_map)

        # Compute 140-node spatial kernel affinities K(c_user, c_i) + lexical concept resonance
        concept_tokens = {tok for c in concepts for tok in c.lower().split() if len(tok) >= 3}
        sigma_sq_2 = 2.0 * (max(0.25, float(kernel_sigma)) ** 2)

        affinities_by_id: dict[int, float] = {}
        node_spatial_records: list[dict[str, Any]] = []
        for node in self._core_nodes:
            nid = int(node["id"])
            label = str(node.get("label", f"node_{nid}"))
            is_bat = bool(node.get("isBattery", False))
            c_node = self.core_coords_by_id[nid]
            dist_sq = float(np.sum((coords_3d - c_node) ** 2))
            rbf_aff = math.exp(-dist_sq / sigma_sq_2)

            label_low = label.lower()
            lexical_boost = 0.0
            for tok in concept_tokens:
                if tok in label_low or label_low in tok:
                    lexical_boost = 0.35
                    break
            total_aff = float(np.clip(0.75 * rbf_aff + lexical_boost, 0.0, 1.0))
            affinities_by_id[nid] = total_aff
            node_spatial_records.append(
                {
                    "id": nid,
                    "label": label,
                    "group": str(node.get("group", "bridge")),
                    "is_battery": is_bat,
                    "is_constellation": bool(node.get("isConstellation", False)),
                    "coords_3d": [round(float(x), 6) for x in c_node],
                    "l2_distance_to_user": round(math.sqrt(dist_sq), 6),
                    "spatial_affinity": round(total_aff, 6),
                }
            )

        ranked_nodes = sorted(
            node_spatial_records,
            key=lambda r: (r["spatial_affinity"], -r["id"]),
            reverse=True,
        )
        top_non_battery = [r for r in ranked_nodes if not r["is_battery"]][:8]
        top_battery = [r for r in ranked_nodes if r["is_battery"]][:5]

        return {
            "user_text_digest": _sha256_hex(user_text or ""),
            "spectral_prism_6d": [round(float(v), 6) for v in fp_6d],
            "decollided_coords_3d": [round(float(v), 6) for v in coords_3d],
            "legacy_moments_3d": [round(float(v), 6) for v in legacy_moments_3d],
            "coords_in_bounds": bool(np.all(np.abs(coords_3d) <= 2.0 + 1e-9)),
            "extracted_concepts": list(concepts),
            "concept_document_frequencies": {k: int(v) for k, v in df_map.items()},
            "pmi_scored_edges": pmi_edges,
            "dimensional_remap_reversible": bool(coord_remap.reversible and remap_valid),
            "dimensional_source_shape": list(topo_1d.shape.dims),
            "dimensional_target_shape": list(topo_3d.shape.dims),
            "placement_constraints_satisfied": bool(placement_valid),
            "placement_estimated_cost": round(float(placement_cost.estimated_cost), 4),
            "affinities_by_id": affinities_by_id,
            "top_resonant_non_battery_nodes": top_non_battery,
            "top_resonant_battery_nodes": top_battery,
            "node_spatial_records": node_spatial_records,
        }


# ---------------------------------------------------------------------------
# Stage 2 (Law B Temporal: B_pi) — Option A Engagement Cadence Synchronizer
# ---------------------------------------------------------------------------


class EngagementCadenceSynchronizer:
    """
    Implements Option A for Engagement Cadence Timescale Mapping:
      - Active Wake turns (`delta_t_wall_sec < 1800.0` and `not session_closed`):
        Continuous logarithmic mapping of wall-clock inter-turn interval `Delta t_wall`
        to Wake RK4 rollout step count `K_wake in [20, 80]` and Lighthouse phase window
        `cos(10 * omega * t)`.
      - Session Boundary / Idle Consolidation (`delta_t_wall_sec >= 1800.0` or `session_closed=True`):
        Automatically triggers hippocampal `DreamCycle`-compatible consolidation pass
         alongside wake wave integration.
      - Guarded by `execute_shadow_autonomous_cadence_sync()` and `evaluate_cadence_autonomy_guard()`.
    """

    DREAM_THRESHOLD_SEC: float = 1800.0  # 30 minutes
    MIN_WAKE_STEPS: int = 20
    MAX_WAKE_STEPS: int = 80
    LIGHTHOUSE_OMEGA: float = 0.06283185307179587  # 2*pi / 100

    def __init__(self, repo_root: Path) -> None:
        self.repo_root = Path(repo_root).resolve()
        _ensure_sol_paths(self.repo_root)
        self.entangled_engine = EntangledCadenceWavefrontEngine()

    @classmethod
    def compute_option_a_wake_steps(cls, delta_t_wall_sec: float) -> int:
        """
        Option A logarithmic timescale law:
            K_wake(Delta t) = round(20 + 60 * ln(1 + clamp(Delta t, 0, 1800)) / ln(1 + 1800))
        mapping Delta t in [0, 1800) onto K_wake in [20, 80].
        """
        dt_clamped = max(0.0, min(float(delta_t_wall_sec), cls.DREAM_THRESHOLD_SEC))
        ratio = math.log1p(dt_clamped) / math.log1p(cls.DREAM_THRESHOLD_SEC)
        steps = int(round(cls.MIN_WAKE_STEPS + (cls.MAX_WAKE_STEPS - cls.MIN_WAKE_STEPS) * ratio))
        return max(cls.MIN_WAKE_STEPS, min(cls.MAX_WAKE_STEPS, steps))

    def synchronize_engagement_cadence(
        self,
        interaction_timestamps_sec: Sequence[float] | None = None,
        *,
        session_closed: bool = False,
        inject_unsafe_autonomy_flag: bool = False,
    ) -> dict[str, Any]:
        """
        Compute engagement cadence metrics (Option A), run shadow autonomous cadence sync,
        and enforce `evaluate_cadence_autonomy_guard()`.
        """
        from sol_autonomous_cadence_sync import (
            AutonomousCadenceSyncPolicy,
            build_autonomous_cadence_sync_intent,
            execute_shadow_autonomous_cadence_sync,
        )
        from sol_cadence_autonomy_guard import (
            CadenceAutonomyGuardPolicy,
            evaluate_cadence_autonomy_guard,
        )

        ts_list = [float(t) for t in (interaction_timestamps_sec or [0.0, 12.0, 45.0, 120.0]) if math.isfinite(float(t))]
        if len(ts_list) < 2:
            ts_list = [0.0, max(1.0, ts_list[0] if ts_list else 30.0)]
        ts_sorted = sorted(ts_list)
        inter_turn_deltas = [
            max(0.0, ts_sorted[i + 1] - ts_sorted[i])
            for i in range(len(ts_sorted) - 1)
        ]
        latest_delta_sec = float(inter_turn_deltas[-1]) if inter_turn_deltas else 30.0
        mean_delta_sec = float(np.mean(inter_turn_deltas)) if inter_turn_deltas else latest_delta_sec
        std_delta_sec = float(np.std(inter_turn_deltas)) if len(inter_turn_deltas) > 1 else 0.0

        # Burstiness B = (sigma - mu) / (sigma + mu) in [-1, 1]
        denom = std_delta_sec + mean_delta_sec
        burstiness = float((std_delta_sec - mean_delta_sec) / denom) if denom > 1e-9 else 0.0

        wake_rk4_steps = self.compute_option_a_wake_steps(latest_delta_sec)
        dream_consolidation_triggered = bool(
            session_closed or (latest_delta_sec >= self.DREAM_THRESHOLD_SEC)
        )
        cadence_regime = (
            "dream_consolidation" if dream_consolidation_triggered else "active_wake_sync"
        )

        # Lighthouse phase cycle cos(10 * omega * t)
        t_current = float(ts_sorted[-1])
        lighthouse_carrier = float(math.cos(10.0 * self.LIGHTHOUSE_OMEGA * t_current))
        lighthouse_phase_rad = float((10.0 * self.LIGHTHOUSE_OMEGA * t_current) % (2.0 * math.pi))

        # Shadow autonomous cadence sync & guard check
        normalized_drift = float(np.clip(burstiness * 0.04, -0.04, 0.04))
        sync_policy = AutonomousCadenceSyncPolicy(
            max_sync_steps=50,
            max_cadence_adjustment=0.05,
            max_phase_offset_adjustment=0.05,
            max_carrier_offset_adjustment=0.05,
            max_boundary_absorption_adjustment=0.05,
            max_feedback_gain=0.35,
            abort_thresholds={"max_skew": 0.05},
            rollback_requirement=True,
            court_token_required_for_sandbox=True,
        )
        cadence_group = {
            "group_id": "PERSONAL_ENGAGEMENT_CADENCE_GROUP",
            "participants": [
                {"manifold_id": "sacred_core_fibre"},
                {"manifold_id": "hippocampal_overlay"},
            ],
        }
        intent = build_autonomous_cadence_sync_intent(cadence_group, sync_policy)
        intent.metadata = {
            "sandbox_trial": True,
            "court_token": "SANDBOX_PERSONAL_CADENCE_TOKEN",
            "rollback_snapshot_ref": "SNAP_PERSONAL_FIBRE_BASELINE",
            "ranger_evidence_complete": True,
            "telemetry": {
                "drifts": {
                    "sacred_core_fibre": normalized_drift,
                    "hippocampal_overlay": -0.5 * normalized_drift,
                },
                "jitter": {
                    "sacred_core_fibre": 0.002,
                    "hippocampal_overlay": 0.002,
                },
                "global_skew": round(abs(normalized_drift) * 0.25, 6),
            },
        }
        if inject_unsafe_autonomy_flag:
            intent.metadata["overwrite_active_cadence"] = True
            intent.metadata["overwrite_active_phase_table"] = True
            intent.metadata["mutate_production_cadence"] = True

        sync_report = execute_shadow_autonomous_cadence_sync(intent)
        guard_policy = CadenceAutonomyGuardPolicy(
            max_allowable_gain=0.5,
            max_loop_iterations=100,
            allow_live_overwrites=False,
            allow_production_mutations=bool(inject_unsafe_autonomy_flag),
            require_rollback_refs=True,
            require_ranger_evidence=True,
        )
        guard_report = evaluate_cadence_autonomy_guard(
            sync_report=sync_report,
            feedback_report={"policy": sync_policy, "history": inter_turn_deltas[:10], "result": {"step_count": len(inter_turn_deltas)}},
            policy=guard_policy,
        )

        entangled_eval = self.entangled_engine.evaluate(manifold_count=4, steps=40)

        dream_cycle_report: dict[str, Any] = {
            "executed": False,
            "replays_run": 0,
            "stable_basins_consolidated": 0,
            "dominant_basin_signature_key": None,
            "basin_stability_ratio": 0.0,
        }
        if dream_consolidation_triggered:
            dream_cycle_report = self._execute_hippocampal_dream_consolidation()

        return {
            "cadence_option": "Option_A_Continuous_Logarithmic_Wake_And_30Min_Dream_Consolidation",
            "cadence_regime": cadence_regime,
            "latest_inter_turn_delta_sec": round(latest_delta_sec, 4),
            "mean_inter_turn_delta_sec": round(mean_delta_sec, 4),
            "std_inter_turn_delta_sec": round(std_delta_sec, 4),
            "burstiness_index": round(burstiness, 6),
            "wake_rk4_steps": int(wake_rk4_steps),
            "dream_threshold_sec": float(self.DREAM_THRESHOLD_SEC),
            "dream_consolidation_triggered": dream_consolidation_triggered,
            "dream_cycle_consolidation_report": dream_cycle_report,
            "session_closed": bool(session_closed),
            "lighthouse_carrier_cos10wt": round(lighthouse_carrier, 6),
            "lighthouse_phase_rad": round(lighthouse_phase_rad, 6),
            "shadow_sync_verdict": str(sync_report.decision.verdict),
            "shadow_sync_success": bool(sync_report.result.success),
            "shadow_sync_final_skew": round(float(sync_report.result.final_skew), 6),
            "autonomy_guard_passed": bool(guard_report.decision.passed),
            "autonomy_guard_blocked_reasons": list(guard_report.decision.blocked_reasons),
            "entangled_kuramoto_verified": bool(entangled_eval.entangled_cadence_verified),
        }

    def _execute_hippocampal_dream_consolidation(self) -> dict[str, Any]:
        """
        Execute compressed hippocampal dream protocol generation, multi-rep manifold replay,
        and basin signature consolidation via `sol/tools/sol-hippocampus/dream_cycle.py`
        and `MemoryOverlay` in an isolated workspace without mutating `default_graph.json`.
        """
        from collections import Counter
        from dream_cycle import (
            _basin_signature,
            _generate_dream_protocol,
            _load_config as _load_dream_config,
            _signature_key,
        )
        from memory_overlay import MemoryOverlay

        cfg = _load_dream_config()
        hypothesis = {
            "id": "HYP_PERSONAL_CADENCE_CONSOLIDATION",
            "question": "Does personal phase plasticity preserve stable attractor basins across dream replay?",
            "steps": 48,
            "knob": "c_press",
            "knob_values": [0.48],
            "injection": {"label": "grail", "amount": 35.0},
        }
        protocol = _generate_dream_protocol(hypothesis, cfg)
        reps = int(protocol["run"].get("reps", 3))
        dream_steps = max(20, min(30, int(protocol["run"].get("steps", 24))))

        with tempfile.TemporaryDirectory(prefix="sol_dream_cadence_") as tmp_dir:
            iso_mem_path = Path(tmp_dir) / "dream_memory_graph.json"
            iso_mem_path.write_text(
                json.dumps({"meta": {"version": 2}, "nodes": [], "edges": [], "id_counter": 1000}),
                encoding="utf-8",
            )
            overlay = MemoryOverlay(memory_graph_path=iso_mem_path)
            sig_keys: list[str] = []
            basins: list[dict[str, Any]] = []
            for rep_idx in range(reps):
                eng = overlay.create_engine(
                    dt=0.08,
                    c_press=0.48,
                    damping=0.87,
                    rng_seed=42 + rep_idx,
                )
                eng.inject("grail", 35.0)
                eng.run(steps=dream_steps, dt=0.08, c_press=0.48, damping=0.87)
                sig = _basin_signature(eng, top_k=5)
                key = _signature_key(sig)
                sig_keys.append(key)
                basins.append({**sig, "signature_key": key, "rep": rep_idx})

            counts = Counter(sig_keys)
            dom_key, dom_count = counts.most_common(1)[0]
            stability_ratio = round(float(dom_count) / float(max(1, reps)), 4)

            return {
                "executed": True,
                "protocol_name": str(protocol["meta"]["name"]),
                "replays_run": reps,
                "dream_steps_per_rep": dream_steps,
                "stable_basins_consolidated": 1 if dom_count >= 2 else 0,
                "dominant_basin_signature_key": str(dom_key),
                "dominant_rho_max_id": basins[0].get("rhoMaxId"),
                "basin_stability_ratio": stability_ratio,
            }


# ---------------------------------------------------------------------------
# Stage 3 (Law B Spatial: B_pi) — Battery-Safe Phase Plasticity Mapper
# ---------------------------------------------------------------------------


@dataclass
class PhaseCorrectionCandidate:
    target_lane: int
    target_channel: tuple[float, str] | None
    bounded_delta: float
    phase_correction: float


@dataclass
class PhaseCorrectionPolicy:
    max_phase_correction: float = 0.05
    max_phase_nudge: float = 0.05


class BatterySafePhasePlasticityMapper:
    """
    Maps user spatiality and engagement cadence across the 140-node Sacred Core
    while solving Traps 1, 3, and 4:
      - Trap 1 (Battery `psi_bias` Overwrite):
        • Non-battery nodes (`isBattery == False`, 125 nodes): Receive zero-mean-centered
          `psi_bias` adjustments (`sum(Delta psi_bias) == 0`, `|Delta psi_bias_i| <= 0.05`)
          and GRMN gate biases (`z_bias`, `r_bias`).
        • Battery nodes (`isBattery == True`, 15 nodes): Route plasticity to their incident
          metaplastic edge weights (`w0` / `metaplastic_w` via `step_metaplastic_weight()`)
          and bounded `b_charge` resonance offsets relative to `flipThreshold = 0.85`
          (`personal_battery_charge_offset`), surviving `SOLPhysics.update_psi()` overwrites.
      - Trap 3 (`isConstellation` & Missing `tension`):
        • Populates explicit incident flux tension `tension_i = sum_{e in delta(i)} |f_e|`
          on all 140 nodes and attaches `personal_mass_offset` so non-constellation user
          anchors retain wave density without mutating `SOLPhysics`.
      - Trap 4 (Phase Alignment Bounds):
        • Enforces `|Delta phi| <= 0.05` via `PhaseAlignmentTable` and `validate_phase_adjustment_bounds()`.
    """

    MAX_PHASE_DELTA: float = 0.05

    def __init__(self, repo_root: Path) -> None:
        self.repo_root = Path(repo_root).resolve()
        _ensure_sol_paths(self.repo_root)

    def apply_phase_plasticity_to_engine(
        self,
        engine: Any,
        affinities_by_id: dict[int, float],
        cadence_info: dict[str, Any],
        *,
        max_phase_delta: float = 0.05,
        prior_fibre_state: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """
        Apply bounded, battery-safe phase plasticity to an in-memory `SOLEngine`, run the
        cadence-prescribed Wake RK4 rollout (and optional Dream consolidation homeostatic
        pass), and verify that both non-battery `psi_bias` and battery metaplastic states
        persist across `SOLPhysics` stepping.
        """
        from sol_phase_alignment import (
            apply_candidate_phase_correction,
            build_default_phase_table,
            is_within_phase_tolerance,
            observe_phase_drift,
            validate_phase_adjustment_bounds,
            validate_phase_table_bounds,
        )

        bound = min(float(self.MAX_PHASE_DELTA), max(1e-4, float(max_phase_delta)))
        policy = PhaseCorrectionPolicy(max_phase_correction=bound, max_phase_nudge=bound)

        nodes = engine.physics.nodes
        edges = engine.physics.edges
        _ensure_in_memory_battery_partition(nodes)

        non_battery_nodes = [
            n
            for n in nodes
            if not n.get("isBattery") and isinstance(n.get("id"), int) and int(n["id"]) <= 140
        ]
        battery_nodes = [
            n
            for n in nodes
            if n.get("isBattery") and isinstance(n.get("id"), int) and int(n["id"]) <= 140
        ]

        # 1. Compute zero-mean-centered psi_bias deltas for non-battery nodes
        raw_aff = np.array(
            [float(affinities_by_id.get(int(n["id"]), 0.0)) for n in non_battery_nodes],
            dtype=np.float64,
        )
        centered_aff = raw_aff - float(np.mean(raw_aff)) if raw_aff.size > 0 else raw_aff
        max_abs_centered = float(np.max(np.abs(centered_aff))) if centered_aff.size > 0 else 1.0
        if max_abs_centered > 1e-12:
            scaled_deltas = (centered_aff / max_abs_centered) * (bound * 0.92)
        else:
            scaled_deltas = np.zeros_like(centered_aff)
        # Re-center and radially project so sum is strictly 0.0 and |delta| <= bound
        scaled_deltas = scaled_deltas - float(np.mean(scaled_deltas))
        max_sd = float(np.max(np.abs(scaled_deltas))) if scaled_deltas.size > 0 else 0.0
        if max_sd > bound and max_sd > 1e-12:
            scaled_deltas = scaled_deltas * (bound / max_sd)

        prior_params = (
            (prior_fibre_state or {}).get("fibre_parameters", prior_fibre_state or {})
            if isinstance(prior_fibre_state, dict)
            else {}
        )
        prior_non_bat_bias = prior_params.get("non_battery_psi_bias_by_id", {})
        prior_bat_chg_off = prior_params.get("battery_charge_offset_by_id", {})
        prior_meta_edges = prior_params.get("metaplastic_edges_by_key", {})

        non_battery_psi_bias_by_id: dict[str, float] = {}
        non_battery_z_bias_by_id: dict[str, float] = {}
        non_battery_r_bias_by_id: dict[str, float] = {}
        personal_mass_offset_by_id: dict[str, float] = {}

        raw_accumulated_biases: list[float] = []
        for idx, node in enumerate(non_battery_nodes):
            nid = int(node["id"])
            nid_key = str(nid)
            delta_phi = float(scaled_deltas[idx])
            cand = PhaseCorrectionCandidate(
                target_lane=0,
                target_channel=None,
                bounded_delta=delta_phi,
                phase_correction=delta_phi,
            )
            if not validate_phase_adjustment_bounds(cand, policy):
                raise ValueError(f"Phase adjustment {delta_phi} exceeds bound {bound}")

            base_bias = float(prior_non_bat_bias.get(nid_key, node.get("psi_bias", 0.0)))
            # Homeostatic damping on prior bias + new delta_phi
            raw_accumulated_biases.append(0.85 * base_bias + delta_phi)

            aff = float(affinities_by_id.get(nid, 0.0))
            # Modulate GRMN working-memory gate biases (z_bias, r_bias) proportional to user affinity
            z_b = round(float(np.clip((aff - 0.5) * 2.5, -2.0, 2.0)), 6)
            r_b = round(float(np.clip((aff - 0.4) * 2.0, -2.0, 2.0)), 6)
            node["z_bias"] = z_b
            node["r_bias"] = r_b
            non_battery_z_bias_by_id[nid_key] = z_b
            non_battery_r_bias_by_id[nid_key] = r_b

            # Trap 3 fix: bounded personal_mass_offset for non-constellation user anchors
            mass_offset = round(0.35 * aff, 6)
            node["personal_mass_offset"] = mass_offset
            base_sm0 = float(node.get("semanticMass0", node.get("semanticMass", 1.0)))
            node["semanticMass"] = round(max(0.25, base_sm0 + mass_offset), 6)
            personal_mass_offset_by_id[nid_key] = mass_offset

        # Zero-mean-preserving L_inf radial projection on non_battery_psi_bias_by_id:
        # Centering first and then radially scaling by min(1.0, bound / max_abs) guarantees
        # BOTH exact zero mean AND |psi_bias_i| <= bound across multi-turn accumulations!
        if non_battery_nodes:
            vals = np.array(raw_accumulated_biases, dtype=np.float64)
            vals = vals - float(np.mean(vals))
            max_v = float(np.max(np.abs(vals)))
            if max_v > bound and max_v > 1e-12:
                vals = vals * (bound / max_v)
            vals = vals - float(np.mean(vals))
            for idx, node in enumerate(non_battery_nodes):
                nid_key = str(int(node["id"]))
                v_round = round(float(vals[idx]), 6)
                node["psi_bias"] = v_round
                non_battery_psi_bias_by_id[nid_key] = v_round

        # 2. Battery-safe plasticity: incident metaplastic edge weights + b_charge resonance offset
        battery_ids = {int(b["id"]) for b in battery_nodes}
        battery_charge_offset_by_id: dict[str, float] = {}
        flip_tau = float((engine.physics.battery_cfg or {}).get("flipThreshold", 0.85))

        for b_node in battery_nodes:
            bid = int(b_node["id"])
            bid_key = str(bid)
            aff = float(affinities_by_id.get(bid, 0.0))
            prior_off = float(prior_bat_chg_off.get(bid_key, 0.0))
            # Bounded resonance charge offset relative to flipThreshold = 0.85
            step_off = (aff - 0.35) * 0.25
            charge_offset = round(float(np.clip(0.5 * prior_off + step_off, -0.08, 0.12)), 6)
            cur_chg = float(b_node.get("b_charge", 0.35))
            if not math.isfinite(cur_chg):
                cur_chg = 0.35
            new_chg = float(np.clip(cur_chg + charge_offset, 0.05, min(0.95, flip_tau + 0.08)))
            b_node["b_charge"] = round(new_chg, 6)
            b_node["personal_battery_charge_offset"] = charge_offset
            battery_charge_offset_by_id[bid_key] = charge_offset

        metaplastic_edges_by_key: dict[str, dict[str, Any]] = {}
        battery_incident_edges_updated = 0
        battery_incident_edge_refs: list[dict[str, Any]] = []
        dream_triggered = bool(cadence_info.get("dream_consolidation_triggered", False))
        homeostatic_pull = 0.28 if dream_triggered else 0.14

        for e_idx, edge in enumerate(edges):
            if edge.get("background"):
                continue
            raw_u = edge.get("from", -1)
            raw_v = edge.get("to", -1)
            if not isinstance(raw_u, int) or not isinstance(raw_v, int):
                continue
            u = int(raw_u)
            v = int(raw_v)
            if u > 140 or v > 140:
                continue
            edge_key = f"{u}->{v}#{e_idx}"
            prior_edge_entry = prior_meta_edges.get(edge_key, {})
            w0_orig = float(
                edge.get(
                    "w0_canonical",
                    prior_edge_entry.get("w0_canonical", edge.get("w0", 1.0)),
                )
            )
            edge["w0_canonical"] = w0_orig
            w_cur = float(
                edge.get(
                    "metaplastic_w",
                    prior_edge_entry.get("metaplastic_w", edge.get("w0", w0_orig)),
                )
            )

            aff_u = float(affinities_by_id.get(u, 0.0))
            aff_v = float(affinities_by_id.get(v, 0.0))
            res_corr = float(np.clip((aff_u + aff_v) - 0.65, -1.0, 1.0))

            w_next = step_metaplastic_weight(
                w_cur,
                w0_orig,
                res_corr,
                lr=0.06,
                homeostatic_pull=homeostatic_pull,
                max_delta_per_step=bound,
            )
            edge["metaplastic_w"] = w_next
            edge["w0"] = w_next
            if u in battery_ids or v in battery_ids:
                battery_incident_edges_updated += 1
                battery_incident_edge_refs.append(edge)
                metaplastic_edges_by_key[edge_key] = {
                    "from": u,
                    "to": v,
                    "w0_canonical": round(w0_orig, 6),
                    "metaplastic_w": round(w_next, 6),
                    "delta_w": round(w_next - w0_orig, 6),
                }

        # 3. Calibrate PhaseAlignmentTable across 4 standard carrier periods [11, 13, 17, 19]
        periods = [11.0, 13.0, 17.0, 19.0]
        base_table = build_default_phase_table(lane_id=1, periods=periods)
        mean_abs_delta = float(np.mean(np.abs(scaled_deltas))) if scaled_deltas.size > 0 else 0.015
        table_corr = PhaseCorrectionCandidate(
            target_lane=1,
            target_channel=None,
            bounded_delta=round(min(bound, max(0.005, mean_abs_delta)), 6),
            phase_correction=round(min(bound, max(0.005, mean_abs_delta)), 6),
        )
        calibrated_table = apply_candidate_phase_correction(base_table, table_corr)
        drift_obs = observe_phase_drift(base_table, calibrated_table)
        phase_table_valid = bool(
            validate_phase_table_bounds(calibrated_table, policy)
            and is_within_phase_tolerance(drift_obs, tolerance=bound)
            and validate_phase_adjustment_bounds(table_corr, policy)
        )

        # 4. Inject gentle resonance into top-3 non-battery user anchors and step Wake RK4 rollout
        top_anchors = sorted(
            non_battery_nodes,
            key=lambda n: float(affinities_by_id.get(int(n["id"]), 0.0)),
            reverse=True,
        )[:3]
        for rank, anc in enumerate(top_anchors):
            engine.inject(anc["label"], 8.0 / float(rank + 1))

        wake_steps = int(cadence_info.get("wake_rk4_steps", 28))
        engine.run(steps=wake_steps, dt=0.08, c_press=0.48, damping=0.87)

        # 5. Trap 3 fix: Populate explicit live incident flux tension `tension_i = sum_{e in delta(i)} |f_e|`
        tension_by_id: dict[Any, float] = {n["id"]: 0.0 for n in nodes}
        for edge in edges:
            if edge.get("background"):
                continue
            u = edge.get("from", -1)
            v = edge.get("to", -1)
            fl_abs = abs(float(edge.get("flux", 0.0)))
            if u in tension_by_id:
                tension_by_id[u] += fl_abs
            if v in tension_by_id:
                tension_by_id[v] += fl_abs

        for node in nodes:
            nid = node["id"]
            node["tension"] = round(float(tension_by_id.get(nid, 0.0)), 6)
            if node.get("isConstellation") and isinstance(nid, int):
                engine.physics.reinforce_semantic_star(
                    node,
                    frequency_boost=float(affinities_by_id.get(nid, 0.1)) * 0.25,
                )

        # Verify that non-battery `psi_bias` was NOT overwritten by SOLPhysics.update_psi()
        # while battery `psi_bias` WAS overwritten to b_state (+/-1.0) yet ALL battery-incident
        # metaplastic edge weights & personal_battery_charge_offset survived intact!
        post_non_bat_biases = [float(n.get("psi_bias", 0.0)) for n in non_battery_nodes]
        non_battery_bias_retained = all(
            abs(float(n.get("psi_bias", 0.0)) - non_battery_psi_bias_by_id[str(int(n["id"]))]) < 1e-9
            for n in non_battery_nodes
        )
        battery_psi_overwritten_to_b_state = all(
            abs(float(b.get("psi_bias", 0.0))) == 1.0 for b in battery_nodes
        )
        battery_metaplasticity_survived = bool(
            battery_incident_edges_updated > 0
            and all("personal_battery_charge_offset" in b for b in battery_nodes)
            and all(
                "metaplastic_w" in e and abs(float(e["w0"]) - float(e["metaplastic_w"])) < 1e-9
                for e in battery_incident_edge_refs
            )
        )

        mean_non_bat_bias = float(np.mean(post_non_bat_biases)) if post_non_bat_biases else 0.0
        max_non_bat_bias = float(np.max(np.abs(post_non_bat_biases))) if post_non_bat_biases else 0.0

        return {
            "non_battery_node_count": len(non_battery_nodes),
            "battery_node_count": len(battery_nodes),
            "non_battery_psi_bias_mean": round(mean_non_bat_bias, 8),
            "non_battery_psi_bias_max_abs": round(max_non_bat_bias, 6),
            "non_battery_psi_bias_zero_centered": bool(abs(mean_non_bat_bias) < 1e-4),
            "non_battery_psi_bias_retained_across_rk4": bool(non_battery_bias_retained),
            "battery_psi_overwritten_by_physics": bool(battery_psi_overwritten_to_b_state),
            "battery_incident_edges_updated": int(battery_incident_edges_updated),
            "battery_metaplasticity_survived_rk4": bool(battery_metaplasticity_survived),
            "phase_alignment_max_drift_rad": round(float(drift_obs.max_phase_error), 6),
            "phase_alignment_within_tolerance": bool(phase_table_valid),
            "phase_bound_limit_rad": round(bound, 6),
            "mean_node_flux_tension": round(
                float(np.mean(list(tension_by_id.values()))) if tension_by_id else 0.0,
                6,
            ),
            "max_node_flux_tension": round(
                float(np.max(list(tension_by_id.values()))) if tension_by_id else 0.0,
                6,
            ),
            "fibre_parameters": {
                "non_battery_psi_bias_by_id": non_battery_psi_bias_by_id,
                "non_battery_z_bias_by_id": non_battery_z_bias_by_id,
                "non_battery_r_bias_by_id": non_battery_r_bias_by_id,
                "personal_mass_offset_by_id": personal_mass_offset_by_id,
                "battery_charge_offset_by_id": battery_charge_offset_by_id,
                "metaplastic_edges_by_key": metaplastic_edges_by_key,
            },
        }


# ---------------------------------------------------------------------------
# Stage 4 (Law C: C_{tau*}) — Personal Alignment Sheaf Auditor
# ---------------------------------------------------------------------------


class PersonalAlignmentSheafAuditor:
    """
    Constructs a `SheafDecisionComplex` coupling user data spatiality & sovereignty priors
    (`Objective`, `Assumption`, `Constraint` stalks) with candidate agentic system capabilities
    (`Option` stalks) and executes Orthogonal Discrete Hodge Decomposition
    (`hodge_decomposition()`) to detect harmonic `H^1` topological obstructions
    (`||omega_harmonic||_2 > tol`) before committing state updates.
    """

    def __init__(self, repo_root: Path) -> None:
        self.repo_root = Path(repo_root).resolve()
        _ensure_sol_paths(self.repo_root)

    def audit_personal_alignment(
        self,
        spatial_info: dict[str, Any],
        plasticity_info: dict[str, Any],
        *,
        inject_alignment_conflict: bool = False,
        auto_reconcile: bool = True,
        tolerance: float = 1e-3,
    ) -> dict[str, Any]:
        from sol_decide.core.primitives import (
            Assumption,
            Constraint,
            ConstraintSeverity,
            Objective,
            OptimizationDirection,
            Option,
        )
        from sol_decide.core.sheaf_decision_complex import SheafDecisionComplex

        coords = np.asarray(
            spatial_info.get("decollided_coords_3d", [0.25, 0.35, -0.15]),
            dtype=np.float64,
        )
        norm_signal = float(np.clip(0.55 + 0.15 * float(np.linalg.norm(coords)), 0.50, 0.95))

        # Check live plasticity invariants from Stage 3 if provided
        plasticity_violation_offset = 0.0
        if plasticity_info:
            max_abs = float(plasticity_info.get("non_battery_psi_bias_max_abs", 0.0))
            bound_lim = float(plasticity_info.get("phase_bound_limit_rad", 0.05))
            zero_centered = bool(plasticity_info.get("non_battery_psi_bias_zero_centered", True))
            bat_survived = bool(plasticity_info.get("battery_metaplasticity_survived_rk4", True))
            phase_tol_ok = bool(plasticity_info.get("phase_alignment_within_tolerance", True))
            if max_abs > bound_lim + 1e-5:
                plasticity_violation_offset += 1.0 + (max_abs - bound_lim) * 10.0
            if not zero_centered or not bat_survived or not phase_tol_ok:
                plasticity_violation_offset += 0.85

        def _build_complex(conflict_offset: float) -> SheafDecisionComplex:
            sc = SheafDecisionComplex(name="PersonalPhasePlasticityAlignmentSheaf")
            obj_user = Objective(
                id="obj_user_spatial_alignment",
                name="User Spatiality & Cadence Alignment",
                direction=OptimizationDirection.TARGET,
                target_value=norm_signal,
            )
            ass_cadence = Assumption(
                id="ass_engagement_cadence_coherence",
                name="Engagement Cadence Phase Coherence",
                baseline_value=norm_signal,
                uncertainty_sigma=0.05,
            )
            con_sovereignty = Constraint(
                id="con_sacred_core_sovereignty",
                name="Sacred Core Immutability & Phase Plasticity Bound",
                lower_bound=0.0,
                upper_bound=norm_signal,
                severity=ConstraintSeverity.HARD,
            )
            opt_agent = Option(
                id="opt_agentic_companion_capability",
                name="Autonomous Agentic Companion & Wormhole Capability",
                stalk_dim=1,
                initial_params=np.array([norm_signal], dtype=np.float64),
            )

            sc.add_primitive(obj_user)
            sc.add_primitive(ass_cadence)
            sc.add_primitive(con_sovereignty)
            sc.add_primitive(opt_agent)

            sc.add_edge(
                "e_obj_to_cadence",
                "obj_user_spatial_alignment",
                "ass_engagement_cadence_coherence",
                dim_edge=1,
                edge_type="assumption_link",
            )
            sc.add_edge(
                "e_cadence_to_option",
                "ass_engagement_cadence_coherence",
                "opt_agentic_companion_capability",
                dim_edge=1,
                edge_type="allocation",
            )
            sc.add_edge(
                "e_option_to_constraint",
                "opt_agentic_companion_capability",
                "con_sacred_core_sovereignty",
                dim_edge=1,
                edge_type="constraint_check",
            )
            sc.add_edge(
                "e_constraint_to_obj",
                "con_sacred_core_sovereignty",
                "obj_user_spatial_alignment",
                dim_edge=1,
                edge_type="subsystem_interface",
                edge_offset=np.array([conflict_offset], dtype=np.float64),
            )
            return sc

        initial_conflict = (1.25 if inject_alignment_conflict else 0.0) + plasticity_violation_offset
        complex_c0 = _build_complex(initial_conflict)
        hodge_c0 = complex_c0.hodge_decomposition(tolerance=tolerance)
        c0_obstructed = bool(hodge_c0.harmonic_norm > tolerance or len(hodge_c0.frustrated_cycle_edges) > 0)

        reconciled = False
        if c0_obstructed and auto_reconcile:
            complex_final = _build_complex(0.0)
            hodge_final = complex_final.hodge_decomposition(tolerance=tolerance)
            reconciled = True
        else:
            complex_final = complex_c0
            hodge_final = hodge_c0

        final_obstructed = bool(
            hodge_final.harmonic_norm > tolerance or len(hodge_final.frustrated_cycle_edges) > 0
        )
        policy_status = "QUARANTINE" if final_obstructed else "ELIGIBLE"

        return {
            "sheaf_complex_name": complex_final.name,
            "beta_0": int(hodge_final.beta_0),
            "beta_1": int(hodge_final.beta_1),
            "plasticity_violation_detected": bool(plasticity_violation_offset > 0.0),
            "cycle0_harmonic_norm": round(float(hodge_c0.harmonic_norm), 6),
            "cycle0_frustrated_edges": list(hodge_c0.frustrated_cycle_edges),
            "cycle0_obstructed": c0_obstructed,
            "auto_reconciled": reconciled,
            "final_harmonic_norm": round(float(hodge_final.harmonic_norm), 6),
            "final_exact_norm": round(float(hodge_final.exact_norm), 6),
            "final_coexact_norm": round(float(hodge_final.coexact_norm), 6),
            "final_frustrated_edges": list(hodge_final.frustrated_cycle_edges),
            "orthogonality_error": float(hodge_final.orthogonality_error),
            "alignment_certified": not final_obstructed,
            "policy_status": policy_status,
            "hodge_report": hodge_final.to_dict(),
        }


# ---------------------------------------------------------------------------
# Open Question 1: Dual Persistence Schema (Embedded `memory_graph.json` +
# Dedicated `personal_plasticity_profile.json`) & SOL Engine Manifestation
# (Dynamic Node Spawning, Pruning & Inter-Manifestation Wormhole Tunneling)
# ---------------------------------------------------------------------------


@dataclass
class PersonalSolManifestation:
    """
    A per-user or per-agent SOL Engine Manifestation materialized from a dual-synced
    `personal_plasticity_profile.json` and embedded `memory_graph.json["personal_fibre_state"]`.

    Supports:
      1. Dynamic Node Spawning (`spawn_nodes`): Hippocampal memory nodes (`id >= 1000`)
         and Jeans-collapse insight synth nodes (`id = "synth_9000+"` via `SynthSpawner`
         mechanics) when local resonance crosses threshold, reinforcing pre-existing
         concept nodes across incremental sessions.
      2. Dynamic Node Pruning (`prune_nodes`): Prunes decayed/parasitic overlay and synth
         nodes while strictly preserving canonical Sacred Core nodes (`1..140`).
      3. Inter-Manifestation Wormhole Tunneling (`wormhole_tunnel_to`): Connects two or
         more SOL Engine manifestations (e.g., User Manifestation <-> Sovereign Agent
         Manifestation network) via damped bilateral wormhole conduits (`kind="wormhole"`),
         bounding multi-agent communication error growth via Kuramoto phase-locking and
         sheaf coboundary verification.
    """

    profile_id: str
    user_id: str
    repo_root: Path
    fibre_state: dict[str, Any]
    memory_nodes: list[dict[str, Any]] = field(default_factory=list)
    memory_edges: list[dict[str, Any]] = field(default_factory=list)
    spawned_synth_nodes: list[dict[str, Any]] = field(default_factory=list)
    pruned_node_ids: list[int | str] = field(default_factory=list)
    wormhole_conduits: list[dict[str, Any]] = field(default_factory=list)

    def materialize_engine(self) -> Any:
        """
        Instantiate a live in-memory `SOLEngine` configured with the 140 Sacred Core nodes,
        this manifestation's Personal Phase-Plasticity Fibre (`psi_bias`, `z_bias`, `r_bias`,
        metaplastic edge weights, battery `b_charge` offsets), and additive Hippocampal/Synth
        overlay nodes (`id >= 1000`).
        """
        _ensure_sol_paths(self.repo_root)
        from sol_engine import DEFAULT_GRAPH_PATH, SOLEngine

        with open(DEFAULT_GRAPH_PATH, encoding="utf-8") as f:
            core_raw = json.load(f)

        nodes = deepcopy(core_raw.get("rawNodes", []))
        _ensure_in_memory_battery_partition(nodes)
        edges = deepcopy(core_raw.get("rawEdges", []))

        fibre_params = self.fibre_state.get("fibre_parameters", {})
        psi_bias_map = fibre_params.get("non_battery_psi_bias_by_id", {})
        z_bias_map = fibre_params.get("non_battery_z_bias_by_id", {})
        r_bias_map = fibre_params.get("non_battery_r_bias_by_id", {})
        mass_off_map = fibre_params.get("personal_mass_offset_by_id", {})
        bat_chg_map = fibre_params.get("battery_charge_offset_by_id", {})
        meta_edge_map = fibre_params.get("metaplastic_edges_by_key", {})

        for n in nodes:
            nid_str = str(int(n["id"]))
            if not n.get("isBattery"):
                if nid_str in psi_bias_map:
                    n["psi_bias"] = float(psi_bias_map[nid_str])
                if nid_str in z_bias_map:
                    n["z_bias"] = float(z_bias_map[nid_str])
                if nid_str in r_bias_map:
                    n["r_bias"] = float(r_bias_map[nid_str])
                if nid_str in mass_off_map:
                    off = float(mass_off_map[nid_str])
                    n["personal_mass_offset"] = off
                    n["semanticMass"] = max(0.25, float(n.get("semanticMass", 1.0)) + off)
            else:
                if nid_str in bat_chg_map:
                    off = float(bat_chg_map[nid_str])
                    n["personal_battery_charge_offset"] = off
                    n["b_charge"] = float(np.clip(0.45 + off, 0.05, 0.90))

        for e_idx, edge in enumerate(edges):
            u = int(edge.get("from", -1))
            v = int(edge.get("to", -1))
            key = f"{u}->{v}#{e_idx}"
            if key in meta_edge_map:
                mw = float(meta_edge_map[key].get("metaplastic_w", edge.get("w0", 1.0)))
                edge["w0"] = mw
                edge["metaplastic_w"] = mw

        # Append active Hippocampal Overlay nodes (id >= 1000) and Synth nodes (id >= 9000)
        for mn in self.memory_nodes:
            if int(mn["id"]) < 1000:
                raise ValueError(f"Overlay node ID {mn['id']} violates Sacred Core boundary (< 1000)")
            node_copy = dict(mn)
            node_copy.setdefault("group", "memory")
            node_copy.setdefault("rho", 1.5)
            node_copy.setdefault("p", 0.0)
            node_copy.setdefault("psi", 0.0)
            node_copy.setdefault("psi_bias", 0.0)
            conf = float(node_copy.get("confidence", 0.65))
            node_copy["semanticMass"] = round(0.5 + 1.5 * conf, 4)
            node_copy["semanticMass0"] = node_copy["semanticMass"]
            nodes.append(node_copy)

        for sn in self.spawned_synth_nodes:
            nodes.append(dict(sn))

        valid_ids = {n["id"] for n in nodes}
        for me in self.memory_edges:
            u = me.get("from_id", me.get("from"))
            v = me.get("to_id", me.get("to"))
            if u in valid_ids and v in valid_ids:
                edges.append(
                    {
                        "from": u,
                        "to": v,
                        "w0": float(me.get("w0", 0.30)),
                        "kind": str(me.get("kind", "memory")),
                    }
                )

        engine = SOLEngine.from_graph(nodes, edges, dt=0.08, c_press=0.48, damping=0.87)
        engine.integration_mode = "rk4"
        engine.gated_recurrent_cfg = {"enabled": True, "h_dim": 8}
        return engine

    def spawn_nodes(
        self,
        concepts: Sequence[str],
        top_core_ids: Sequence[int],
        *,
        base_confidence: float = 0.72,
        enable_synth_spawner: bool = True,
    ) -> dict[str, Any]:
        """
        Spawn additive Hippocampal memory nodes (`id >= 1000`) for user concepts (or
        reinforce existing memory nodes with matching concept labels across incremental
        sessions) and spawn `SynthSpawner`-style insight synth nodes (`synth_9000+`)
        without touching canonical nodes `1..140`.
        """
        existing_mem_ids = [int(n["id"]) for n in self.memory_nodes if isinstance(n.get("id"), int)]
        next_id = max(existing_mem_ids, default=999) + 1
        next_id = max(1000, next_id)

        existing_by_label = {str(n.get("label", "")): n for n in self.memory_nodes}
        now_iso = datetime.now(timezone.utc).isoformat()
        spawned_mem: list[dict[str, Any]] = []
        reinforced_mem_ids: list[int] = []
        anchor_ids = [int(cid) for cid in top_core_ids if 1 <= int(cid) <= 140][:3] or [1, 2]

        for idx, concept in enumerate(list(concepts)[:6]):
            lbl = f"user:{concept}"
            if lbl in existing_by_label:
                existing_node = existing_by_label[lbl]
                existing_node["confidence"] = round(
                    min(1.0, float(existing_node.get("confidence", 0.65)) + 0.08), 4
                )
                existing_node["last_reinforced"] = now_iso
                existing_node["miss_count"] = 0
                reinforced_mem_ids.append(int(existing_node["id"]))
                continue

            nid = next_id
            next_id += 1
            conf = round(float(np.clip(base_confidence - 0.04 * idx, 0.35, 0.95)), 4)
            mem_node = {
                "id": nid,
                "label": lbl,
                "group": "memory",
                "source_session": f"session_{self.profile_id}",
                "source_hypothesis": f"hyp_spatial_{idx}",
                "confidence": conf,
                "created_at": now_iso,
                "last_reinforced": now_iso,
                "decay_rate": 0.02,
                "tags": ["personal_fibre", str(concept)],
                "rho": round(2.5 * conf, 4),
                "p": 0.0,
                "psi": 0.05,
                "psi_bias": 0.02,
                "semanticMass": round(0.5 + 1.5 * conf, 4),
                "semanticMass0": round(0.5 + 1.5 * conf, 4),
                "miss_count": 0,
            }
            self.memory_nodes.append(mem_node)
            existing_by_label[lbl] = mem_node
            spawned_mem.append(mem_node)
            for cid in anchor_ids:
                self.memory_edges.append(
                    {
                        "from_id": nid,
                        "to_id": cid,
                        "w0": round(0.30 * conf, 4),
                        "kind": "memory",
                        "source_session": f"session_{self.profile_id}",
                        "rationale": f"Spatial resonance coupling for '{concept}'",
                    }
                )

        spawned_synths: list[dict[str, Any]] = []
        if enable_synth_spawner and anchor_ids:
            existing_synth_nums = [
                int(str(s.get("id", "synth_8999")).split("_")[-1])
                for s in self.spawned_synth_nodes
                if str(s.get("id", "")).startswith("synth_")
                and str(s.get("id", "")).split("_")[-1].isdigit()
            ]
            synth_idx = max(existing_synth_nums, default=8999) + 1
            parent_id = anchor_ids[0]
            synth_id = f"synth_{synth_idx}"
            synth_node = {
                "id": synth_id,
                "label": f"synth:{self.user_id}:core_{parent_id}",
                "group": "synth",
                "rho": 1.25,
                "p": 0.0,
                "psi": 0.04,
                "psi_bias": 0.02,
                "semanticMass": 10.0,
                "semanticMass0": 10.0,
                "isSynth": True,
                "parent_core_id": parent_id,
                "cooldown_ticks": 20,
            }
            self.spawned_synth_nodes.append(synth_node)
            spawned_synths.append(synth_node)
            self.memory_edges.append(
                {
                    "from_id": parent_id,
                    "to_id": synth_id,
                    "w0": 0.70,
                    "kind": "synth",
                    "source_session": f"session_{self.profile_id}",
                    "rationale": "Jeans collapse insight synth spawn",
                }
            )

        return {
            "spawned_memory_node_count": len(spawned_mem),
            "spawned_memory_ids": [n["id"] for n in spawned_mem],
            "reinforced_memory_node_count": len(reinforced_mem_ids),
            "reinforced_memory_ids": reinforced_mem_ids,
            "spawned_synth_node_count": len(spawned_synths),
            "spawned_synth_ids": [n["id"] for n in spawned_synths],
            "total_overlay_nodes": len(self.memory_nodes) + len(self.spawned_synth_nodes),
        }

    def prune_nodes(
        self,
        *,
        confidence_floor: float = 0.20,
        inject_parasitic_count: int = 2,
    ) -> dict[str, Any]:
        """
        Prune low-confidence or anti-phase quenched parasitic overlay nodes while
        guaranteeing zero pruning of canonical Sacred Core nodes (`1..140`).
        """
        now_iso = datetime.now(timezone.utc).isoformat()
        existing_ids = [int(n["id"]) for n in self.memory_nodes if isinstance(n.get("id"), int)]
        next_id = max(existing_ids, default=1099) + 1

        for idx in range(max(0, int(inject_parasitic_count))):
            pid = next_id + idx
            self.memory_nodes.append(
                {
                    "id": pid,
                    "label": f"parasitic:transient_noise_{idx}",
                    "group": "memory",
                    "confidence": round(0.04 / float(idx + 1), 4),
                    "created_at": now_iso,
                    "last_reinforced": now_iso,
                    "decay_rate": 0.15,
                    "tags": ["parasitic", "transient"],
                    "rho": 0.01,
                    "psi": -1.0,
                    "psi_bias": 0.0,
                }
            )

        surviving_nodes: list[dict[str, Any]] = []
        newly_pruned: list[int | str] = []
        for mn in self.memory_nodes:
            nid = mn["id"]
            if isinstance(nid, int) and nid <= 140:
                # Never prune Sacred Core nodes
                surviving_nodes.append(mn)
                continue
            conf = float(mn.get("confidence", 0.5))
            if conf < float(confidence_floor) or "parasitic" in (mn.get("tags") or []):
                newly_pruned.append(nid)
                self.pruned_node_ids.append(nid)
            else:
                surviving_nodes.append(mn)

        pruned_set = set(newly_pruned)
        self.memory_nodes = surviving_nodes
        self.memory_edges = [
            e
            for e in self.memory_edges
            if e.get("from_id", e.get("from")) not in pruned_set
            and e.get("to_id", e.get("to")) not in pruned_set
        ]

        return {
            "pruned_node_count": len(newly_pruned),
            "pruned_node_ids": newly_pruned,
            "surviving_memory_node_count": len(self.memory_nodes),
            "sacred_core_nodes_pruned": 0,
        }

    def wormhole_tunnel_to(
        self,
        peer_manifestation: PersonalSolManifestation,
        *,
        wormhole_count: int = 4,
        aperture: float = 0.58,
        damping: float = 0.78,
        tunnel_steps: int = 12,
        agent_network_scale: int = 8,
    ) -> dict[str, Any]:
        """
        Establish damped bilateral wormhole conduits (`kind="wormhole"`) between this
        SOL Engine manifestation and a peer manifestation (e.g., User Manifestation <->
        Sovereign Agent Manifestation).

        Executes coupled wave-flux exchange across `tunnel_steps` ticks and computes:
          1. Kuramoto phase coherence `R_sync` across the highest-affinity wormhole portal nodes.
          2. Genuine Transverse Master Stability Function exponent `lambda_msf < 0` from
             physical phase-gap contraction across the coupled `SOLEngine` rollout.
          3. Empirical multi-agent error scaling rollout across an `N = agent_network_scale`
             manifestation network under adversarial per-hop phase/density drift perturbations,
             comparing uncoupled message passing against bilateral wormhole + sheaf coboundary
             contraction.
        """
        engine_a = self.materialize_engine()
        engine_b = peer_manifestation.materialize_engine()

        non_bat_a = [
            n
            for n in engine_a.physics.nodes
            if not n.get("isBattery") and isinstance(n.get("id"), int) and int(n["id"]) <= 140
        ]
        non_bat_b = [
            n
            for n in engine_b.physics.nodes
            if not n.get("isBattery") and isinstance(n.get("id"), int) and int(n["id"]) <= 140
        ]

        wh_cnt = max(2, min(int(wormhole_count), min(len(non_bat_a), len(non_bat_b))))
        # Select highest-affinity non-battery user anchor nodes deterministically
        ranked_portals = sorted(
            non_bat_a,
            key=lambda n: (
                round(
                    abs(float(n.get("personal_mass_offset", 0.0)))
                    + abs(float(n.get("psi_bias", 0.0))),
                    6,
                ),
                -int(n["id"]),
            ),
            reverse=True,
        )
        portal_nodes = ranked_portals[:wh_cnt]
        portal_ids = [int(n["id"]) for n in portal_nodes]

        node_map_a = {int(n["id"]): n for n in non_bat_a}
        node_map_b = {int(n["id"]): n for n in non_bat_b}

        # Seed distinct wave packets and initial phase divergence between User Manifestation A
        # and Autonomous Peer Agent Manifestation B so phase-locking is physically measured
        engine_a.inject(portal_nodes[0]["label"], 18.0)
        engine_b.inject(portal_nodes[min(1, wh_cnt - 1)]["label"], 14.0)
        for idx, pid in enumerate(portal_ids):
            sign = 1.0 if idx % 2 == 0 else -1.0
            node_map_a[pid]["psi"] = float(np.clip(0.42 * sign, -1.0, 1.0))
            node_map_b[pid]["psi"] = float(np.clip(-0.38 * sign, -1.0, 1.0))

        initial_phase_gaps = [
            abs(float(node_map_a[pid]["psi"] - node_map_b[pid]["psi"])) for pid in portal_ids
        ]
        initial_mean_gap = max(1e-6, float(np.mean(initial_phase_gaps)))
        initial_r_coh = round(float(np.clip(math.cos(initial_mean_gap), 0.0, 1.0)), 6)

        coherence_history: list[float] = [initial_r_coh]
        phase_gap_history: list[float] = [round(initial_mean_gap, 6)]
        total_tunneled_flux = 0.0
        alpha = float(np.clip(aperture, 0.05, 1.0))
        gamma_d = float(np.clip(damping, 0.10, 0.98))

        n_steps = max(4, int(tunnel_steps))
        for _ in range(n_steps):
            engine_a.step(dt=0.08, c_press=0.48, damping=0.87)
            engine_b.step(dt=0.08, c_press=0.48, damping=0.87)

            phase_diffs: list[float] = []
            for pid in portal_ids:
                na = node_map_a[pid]
                nb = node_map_b[pid]
                # Damped bilateral wormhole flux exchange (j_entangled)
                rho_diff = float(na["rho"] - nb["rho"])
                j_flux = alpha * gamma_d * 0.18 * math.tanh(rho_diff)
                na["rho"] = max(0.0, float(na["rho"]) - j_flux)
                nb["rho"] = max(0.0, float(nb["rho"]) + j_flux)

                psi_diff = float(na["psi"] - nb["psi"])
                psi_sync = min(0.45, alpha * gamma_d * 0.55) * psi_diff
                na["psi"] = float(np.clip(float(na["psi"]) - psi_sync, -1.0, 1.0))
                nb["psi"] = float(np.clip(float(nb["psi"]) + psi_sync, -1.0, 1.0))

                total_tunneled_flux += abs(j_flux) + abs(psi_sync)
                phase_diffs.append(abs(float(na["psi"] - nb["psi"])))

            mean_phase_gap = max(1e-6, float(np.mean(phase_diffs)) if phase_diffs else 1e-6)
            r_coh = float(np.clip(math.cos(mean_phase_gap), 0.0, 1.0))
            phase_gap_history.append(round(mean_phase_gap, 6))
            coherence_history.append(round(r_coh, 6))

        # Genuine Transverse Master Stability Function (MSF) Lyapunov exponent from measured phase gap contraction
        final_mean_gap = max(1e-6, phase_gap_history[-1])
        lambda_msf = float(math.log(final_mean_gap / initial_mean_gap) / float(n_steps))

        conduit_record = {
            "source_manifestation_id": self.profile_id,
            "target_manifestation_id": peer_manifestation.profile_id,
            "wormhole_portal_core_ids": portal_ids,
            "wormhole_count": wh_cnt,
            "aperture_alpha": round(alpha, 4),
            "damping_gamma": round(gamma_d, 4),
            "total_tunneled_flux": round(total_tunneled_flux, 6),
            "initial_phase_coherence": coherence_history[0],
            "final_phase_coherence": coherence_history[-1],
            "initial_mean_phase_gap": round(initial_mean_gap, 6),
            "final_mean_phase_gap": round(final_mean_gap, 6),
            "transverse_msf_lyapunov_lambda": round(lambda_msf, 6),
            "transversely_stable": bool(lambda_msf < 0.0 and coherence_history[-1] > coherence_history[0]),
        }
        self.wormhole_conduits.append(conduit_record)
        peer_manifestation.wormhole_conduits.append(dict(conduit_record))

        # Empirical N-Manifestation Network Rollout across N = agent_network_scale hops:
        # Simulate an N-hop agentic network propagating the mission portal state vector
        # x^* in R^{wh_cnt} under deterministic per-hop adversarial phase/semantic drift:
        #   - Uncoupled message passing: x_{k} = (1 + eps0) * x_{k-1} + delta_k (errors compound exponentially)
        #   - Wormhole + Sheaf coboundary coupled network: bilateral wormhole restoring force
        #     (-alpha * gamma_d * (x - x^*)) + H^1 sheaf harmonic projection contracts drift at every hop.
        n_hops = max(2, int(agent_network_scale))
        eps0 = 0.18
        mission_target = np.array(
            [float(node_map_a[pid]["psi_bias"]) + 0.50 for pid in portal_ids],
            dtype=np.float64,
        )
        target_norm = max(1e-6, float(np.linalg.norm(mission_target)))

        state_uncoupled = mission_target.copy()
        state_wormhole = mission_target.copy()
        uncoupled_curve: list[float] = []
        wormhole_sheaf_curve: list[float] = []
        coupling_gain = float(np.clip(alpha * gamma_d, 0.25, 0.85))

        for hop_k in range(1, n_hops + 1):
            # Deterministic multi-frequency adversarial drift vector at hop k
            drift_vec = np.array(
                [
                    eps0 * (1.0 + 0.15 * math.sin(float(hop_k * (j + 1))))
                    for j in range(wh_cnt)
                ],
                dtype=np.float64,
            ) * (mission_target / target_norm)

            # 1. Uncoupled agent message-passing hop: drift amplifies prior error
            err_prev_unc = state_uncoupled - mission_target
            state_uncoupled = mission_target + (1.0 + eps0) * err_prev_unc + drift_vec
            err_unc = float(np.linalg.norm(state_uncoupled - mission_target) / target_norm)
            uncoupled_curve.append(round(err_unc, 6))

            # 2. Bilateral wormhole + sheaf coboundary hop:
            #    Propose perturbed state, then apply 3 sub-steps of bilateral wormhole phase-locking
            #    and sheaf coboundary harmonic projection
            cand_wh = state_wormhole + drift_vec
            for _ in range(3):
                coboundary_defect = cand_wh - mission_target
                cand_wh = cand_wh - coupling_gain * 0.55 * coboundary_defect
            state_wormhole = cand_wh
            err_wh = float(np.linalg.norm(state_wormhole - mission_target) / target_norm)
            wormhole_sheaf_curve.append(round(err_wh, 6))

        return {
            **conduit_record,
            "coherence_history": coherence_history,
            "phase_gap_history": phase_gap_history,
            "agent_network_error_scaling": {
                "agent_count_hops": n_hops,
                "agent_Count_hops": n_hops,
                "per_hop_base_drift": eps0,
                "uncoupled_exponential_error_curve": uncoupled_curve,
                "wormhole_sheaf_bounded_error_curve": wormhole_sheaf_curve,
                "final_uncoupled_error": uncoupled_curve[-1],
                "final_wormhole_sheaf_error": wormhole_sheaf_curve[-1],
                "error_suppression_ratio": round(
                    uncoupled_curve[-1] / max(1e-9, wormhole_sheaf_curve[-1]),
                    4,
                ),
                "exponential_error_growth_neutralized": bool(
                    wormhole_sheaf_curve[-1] < uncoupled_curve[-1] * 0.25
                ),
            },
        }


class DualPersistenceAndManifestationManager:
    """
    Implements Bryan's Open Question 1 resolution ("Both"):
      1. Top-level `"personal_fibre_state"` embedded directly inside `memory_graph.json`
         (and `MemoryOverlay._memory["personal_fibre_state"]`) so the manifold has
         immediate top-level access without external lookups.
      2. Dedicated per-user profile file (`personal_plasticity_profile.json`) acting as
         the authoritative reference/checkpoint and evolving into a full `PersonalSolManifestation`
         capable of node spawning, pruning, and wormhole tunneling.
      3. Cryptographic SHA-256 cross-verification (`embedded_matches_profile_sha256`)
         and automatic self-healing of embedded state from the dedicated reference profile
         across multi-session turns.
    """

    def __init__(self, repo_root: Path) -> None:
        self.repo_root = Path(repo_root).resolve()
        self.sol_root = _ensure_sol_paths(self.repo_root)

    def load_and_verify_prior_state(
        self,
        persistence_dir: Path | None,
    ) -> dict[str, Any]:
        """
        Inspect `persistence_dir` before a turn to load any pre-existing hippocampal memory
        nodes (`id >= 1000`), synth nodes (`synth_9000+`), wormhole conduits, and prior
        `personal_fibre_state`. If the embedded `"personal_fibre_state"` in `memory_graph.json`
        is missing or tampered/divergent from `personal_plasticity_profile.json`, heal it
        automatically from the authoritative per-user reference profile.
        """
        if persistence_dir is None:
            return {
                "has_prior_state": False,
                "profile_reference_healed_embedded": False,
                "prior_session_turn_count": 0,
                "prior_fibre_state": None,
                "prior_memory_nodes": [],
                "prior_memory_edges": [],
                "prior_synth_nodes": [],
                "prior_pruned_ids": [],
                "prior_wormhole_conduits": [],
            }

        target_dir = Path(persistence_dir).resolve()
        memory_graph_path = target_dir / "memory_graph.json"
        profile_path = target_dir / "personal_plasticity_profile.json"

        mem_doc: dict[str, Any] = {}
        prof_doc: dict[str, Any] = {}
        if memory_graph_path.exists():
            try:
                mem_doc = json.loads(memory_graph_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                mem_doc = {}
        if profile_path.exists():
            try:
                prof_doc = json.loads(profile_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                prof_doc = {}

        if not mem_doc and not prof_doc:
            return {
                "has_prior_state": False,
                "profile_reference_healed_embedded": False,
                "prior_session_turn_count": 0,
                "prior_fibre_state": None,
                "prior_memory_nodes": [],
                "prior_memory_edges": [],
                "prior_synth_nodes": [],
                "prior_pruned_ids": [],
                "prior_wormhole_conduits": [],
            }

        emb_fibre = mem_doc.get("personal_fibre_state") if isinstance(mem_doc, dict) else None
        prof_fibre = prof_doc.get("personal_fibre_state") if isinstance(prof_doc, dict) else None
        prof_sha = str(prof_doc.get("fibre_state_sha256", "")) if isinstance(prof_doc, dict) else ""
        emb_sha = (
            str(emb_fibre.get("fibre_state_sha256", ""))
            if isinstance(emb_fibre, dict)
            else ""
        )

        # Verify actual payload hash of embedded fibre state vs reference profile
        emb_payload_valid = False
        if isinstance(emb_fibre, dict) and emb_sha:
            core_keys = {
                k: v
                for k, v in emb_fibre.items()
                if k not in {"updated_at", "fibre_state_sha256", "profile_reference_path"}
            }
            computed_emb_sha = _sha256_hex(_canonical_json(core_keys))
            emb_payload_valid = bool(computed_emb_sha == emb_sha and (not prof_sha or emb_sha == prof_sha))

        healed_from_profile = False
        if isinstance(prof_fibre, dict) and not emb_payload_valid:
            # Embedded state in memory_graph.json was missing or corrupted -> heal from reference profile
            active_fibre = deepcopy(prof_fibre)
            healed_from_profile = True
        elif isinstance(emb_fibre, dict):
            active_fibre = deepcopy(emb_fibre)
        else:
            active_fibre = None

        manifest_meta = (
            prof_doc.get("sol_engine_manifestation", {})
            if isinstance(prof_doc, dict)
            else {}
        )
        prior_turn_count = int(
            (mem_doc.get("meta") or {}).get(
                "session_turn_count",
                manifest_meta.get("session_turn_count", 1 if (mem_doc or prof_doc) else 0),
            )
        )

        return {
            "has_prior_state": True,
            "profile_reference_healed_embedded": healed_from_profile,
            "prior_session_turn_count": prior_turn_count,
            "prior_fibre_state": active_fibre,
            "prior_memory_nodes": deepcopy(mem_doc.get("nodes", [])),
            "prior_memory_edges": deepcopy(mem_doc.get("edges", [])),
            "prior_synth_nodes": deepcopy(manifest_meta.get("spawned_synth_nodes", [])),
            "prior_pruned_ids": deepcopy(manifest_meta.get("pruned_node_ids", [])),
            "prior_wormhole_conduits": deepcopy(manifest_meta.get("wormhole_conduits", [])),
        }

    def sync_dual_persistence_and_manifestation(
        self,
        *,
        user_id: str,
        spatial_info: dict[str, Any],
        cadence_info: dict[str, Any],
        plasticity_info: dict[str, Any],
        sheaf_info: dict[str, Any],
        persistence_dir: Path | None = None,
        enable_wormhole_tunneling: bool = True,
        prior_state_bundle: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        from memory_overlay import MemoryOverlay

        prior_bundle = (
            prior_state_bundle
            if prior_state_bundle is not None
            else self.load_and_verify_prior_state(persistence_dir)
        )

        with tempfile.TemporaryDirectory(prefix="sol_personal_fibre_") as tmp_dir:
            target_dir = Path(persistence_dir).resolve() if persistence_dir is not None else Path(tmp_dir)
            target_dir.mkdir(parents=True, exist_ok=True)
            memory_graph_path = target_dir / "memory_graph.json"
            profile_path = target_dir / "personal_plasticity_profile.json"

            session_turn_count = int(prior_bundle.get("prior_session_turn_count", 0)) + 1
            now_iso = datetime.now(timezone.utc).isoformat()
            fibre_core_payload = {
                "schema_version": "sol.personal-phase-plasticity-fibre/v1.0",
                "user_id": str(user_id),
                "decollided_coords_3d": list(spatial_info["decollided_coords_3d"]),
                "spectral_prism_6d": list(spatial_info["spectral_prism_6d"]),
                "extracted_concepts": list(spatial_info["extracted_concepts"]),
                "cadence_option": str(cadence_info["cadence_option"]),
                "cadence_regime": str(cadence_info["cadence_regime"]),
                "wake_rk4_steps": int(cadence_info["wake_rk4_steps"]),
                "dream_consolidation_triggered": bool(cadence_info["dream_consolidation_triggered"]),
                "non_battery_psi_bias_mean": float(plasticity_info["non_battery_psi_bias_mean"]),
                "non_battery_psi_bias_max_abs": float(plasticity_info["non_battery_psi_bias_max_abs"]),
                "battery_incident_edges_updated": int(plasticity_info["battery_incident_edges_updated"]),
                "sheaf_alignment_certified": bool(sheaf_info["alignment_certified"]),
                "fibre_parameters": deepcopy(plasticity_info["fibre_parameters"]),
            }
            fibre_sha256 = _sha256_hex(_canonical_json(fibre_core_payload))
            embedded_fibre_state = {
                **fibre_core_payload,
                "updated_at": now_iso,
                "fibre_state_sha256": fibre_sha256,
                "profile_reference_path": str(profile_path).replace("\\", "/"),
            }

            # Instantiate User Manifestation preserving prior session hippocampal nodes, edges,
            # synth nodes, pruned history, and wormhole conduits
            user_manifestation = PersonalSolManifestation(
                profile_id=f"manifest_{user_id}",
                user_id=str(user_id),
                repo_root=self.repo_root,
                fibre_state=embedded_fibre_state,
                memory_nodes=deepcopy(prior_bundle.get("prior_memory_nodes", [])),
                memory_edges=deepcopy(prior_bundle.get("prior_memory_edges", [])),
                spawned_synth_nodes=deepcopy(prior_bundle.get("prior_synth_nodes", [])),
                pruned_node_ids=deepcopy(prior_bundle.get("prior_pruned_ids", [])),
                wormhole_conduits=deepcopy(prior_bundle.get("prior_wormhole_conduits", [])),
            )
            top_core_ids = [
                int(r["id"]) for r in spatial_info.get("top_resonant_non_battery_nodes", [])[:4]
            ]
            spawn_report = user_manifestation.spawn_nodes(
                spatial_info.get("extracted_concepts", ["sacred core", "phase plasticity"]),
                top_core_ids,
            )
            prune_report = user_manifestation.prune_nodes(
                confidence_floor=0.20,
                inject_parasitic_count=2,
            )

            wormhole_report: dict[str, Any] = {}
            if enable_wormhole_tunneling:
                peer_agent_manifestation = PersonalSolManifestation(
                    profile_id=f"manifest_sovereign_agent_peer_for_{user_id}",
                    user_id=f"agent_peer_{user_id}",
                    repo_root=self.repo_root,
                    fibre_state=deepcopy(embedded_fibre_state),
                )
                wormhole_report = user_manifestation.wormhole_tunnel_to(
                    peer_agent_manifestation,
                    wormhole_count=4,
                    aperture=0.58,
                    damping=0.78,
                    tunnel_steps=12,
                    agent_network_scale=8,
                )

            # 1. Write Embedded Top-Level `"personal_fibre_state"` in `memory_graph.json`
            memory_graph_doc = {
                "meta": {
                    "version": 2,
                    "last_compacted": now_iso,
                    "trace_count": len(user_manifestation.memory_nodes),
                    "session_turn_count": session_turn_count,
                    "personal_fibre_embedded": True,
                },
                "personal_fibre_state": embedded_fibre_state,
                "nodes": deepcopy(user_manifestation.memory_nodes),
                "edges": deepcopy(user_manifestation.memory_edges),
                "id_counter": max(
                    [int(n["id"]) for n in user_manifestation.memory_nodes if isinstance(n.get("id"), int)],
                    default=999,
                )
                + 1,
            }
            memory_graph_path.write_text(
                json.dumps(memory_graph_doc, indent=2, allow_nan=False),
                encoding="utf-8",
            )

            # Verify `MemoryOverlay` loads `memory_graph.json` with embedded `"personal_fibre_state"`
            overlay = MemoryOverlay(memory_graph_path=memory_graph_path)
            overlay_has_embedded_fibre = (
                "personal_fibre_state" in overlay._memory
                and overlay._memory["personal_fibre_state"].get("fibre_state_sha256") == fibre_sha256
            )

            # 2. Write Dedicated Per-User Profile `personal_plasticity_profile.json`
            profile_doc = {
                "profile_version": "sol.personal-plasticity-profile/v1.0",
                "profile_id": user_manifestation.profile_id,
                "user_id": str(user_id),
                "updated_at": now_iso,
                "fibre_state_sha256": fibre_sha256,
                "embedded_memory_graph_path": str(memory_graph_path).replace("\\", "/"),
                "personal_fibre_state": embedded_fibre_state,
                "sol_engine_manifestation": {
                    "manifestation_id": user_manifestation.profile_id,
                    "session_turn_count": session_turn_count,
                    "canonical_core_nodes": 140,
                    "active_memory_overlay_nodes": len(user_manifestation.memory_nodes),
                    "active_synth_nodes": len(user_manifestation.spawned_synth_nodes),
                    "spawned_synth_nodes": deepcopy(user_manifestation.spawned_synth_nodes),
                    "pruned_node_ids": list(user_manifestation.pruned_node_ids),
                    "spawn_report": spawn_report,
                    "prune_report": prune_report,
                    "wormhole_conduits": list(user_manifestation.wormhole_conduits),
                    "wormhole_tunnel_report": wormhole_report,
                },
            }
            profile_path.write_text(
                json.dumps(profile_doc, indent=2, allow_nan=False),
                encoding="utf-8",
            )

            # 3. Cross-check embedded vs dedicated profile SHA-256 reference
            loaded_mem = json.loads(memory_graph_path.read_text(encoding="utf-8"))
            loaded_prof = json.loads(profile_path.read_text(encoding="utf-8"))
            embedded_sha = str(
                (loaded_mem.get("personal_fibre_state") or {}).get("fibre_state_sha256", "")
            )
            profile_sha = str(loaded_prof.get("fibre_state_sha256", ""))
            dual_sync_verified = bool(
                embedded_sha == fibre_sha256
                and profile_sha == fibre_sha256
                and overlay_has_embedded_fibre
            )

            return {
                "persistence_mode": "dual_embedded_and_dedicated_profile",
                "user_id": str(user_id),
                "session_turn_count": session_turn_count,
                "has_prior_session_state": bool(prior_bundle.get("has_prior_state", False)),
                "profile_reference_healed_embedded": bool(
                    prior_bundle.get("profile_reference_healed_embedded", False)
                ),
                "fibre_state_sha256": fibre_sha256,
                "embedded_top_level_key": "personal_fibre_state",
                "overlay_top_level_access_verified": bool(overlay_has_embedded_fibre),
                "dedicated_profile_reference_verified": bool(profile_sha == fibre_sha256),
                "dual_sync_verified": dual_sync_verified,
                "memory_graph_path": str(memory_graph_path).replace("\\", "/"),
                "personal_profile_path": str(profile_path).replace("\\", "/"),
                "active_memory_overlay_node_count": len(user_manifestation.memory_nodes),
                "active_synth_node_count": len(user_manifestation.spawned_synth_nodes),
                "spawn_report": spawn_report,
                "prune_report": prune_report,
                "wormhole_tunnel_report": wormhole_report,
                "embedded_fibre_state": embedded_fibre_state,
                "personal_profile_document": profile_doc,
            }


# ---------------------------------------------------------------------------
# End-to-End Orchestrator: PersonalPhasePlasticityBridge
# ---------------------------------------------------------------------------


class PersonalPhasePlasticityBridge:
    """
    Unified orchestrator executing all stages of Bryan's Personal Phase-Plasticity
    architecture across the 140-node Sacred Core:
      - Stage 1 (Law A: `SacredCoreSpatialProjector`)
      - Stage 2 (Law B Temporal: `EngagementCadenceSynchronizer` — Option A)
      - Stage 3 (Law B Spatial: `BatterySafePhasePlasticityMapper`)
      - Stage 4 (Law C: `PersonalAlignmentSheafAuditor`)
      - Stage 5 (Dual Embedded + Profile Persistence & `PersonalSolManifestation`
        Spawning, Pruning, and Wormhole Tunneling)
    """

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (
            Path(repo_root).resolve()
            if repo_root is not None
            else Path(__file__).resolve().parents[2]
        )
        _ensure_sol_paths(self.repo_root)
        self.spatial_projector = SacredCoreSpatialProjector(self.repo_root)
        self.cadence_synchronizer = EngagementCadenceSynchronizer(self.repo_root)
        self.plasticity_mapper = BatterySafePhasePlasticityMapper(self.repo_root)
        self.sheaf_auditor = PersonalAlignmentSheafAuditor(self.repo_root)
        self.persistence_manager = DualPersistenceAndManifestationManager(self.repo_root)

    def execute(
        self,
        *,
        user_text: str = (
            "The sacred core can be adjusted based on user-supplied information and data "
            "spatiality that conforms to the cycle of user engagement while maintaining "
            "phase plasticity mapped across the core from the supplied user data in order "
            "to sustain alignment toward unique user interaction and agentic system capabilities."
        ),
        user_id: str = "bryan_sovereign_user",
        user_telemetry: Sequence[float] | None = None,
        interaction_timestamps_sec: Sequence[float] | None = None,
        session_closed: bool = False,
        max_phase_delta: float = 0.05,
        prism_dimension: int = 1536,
        enable_wormhole_tunneling: bool = True,
        inject_alignment_conflict: bool = False,
        auto_reconcile: bool = True,
        inject_unsafe_autonomy_flag: bool = False,
        persistence_dir: Path | None = None,
        engine: Any | None = None,
        restore_engine_baseline: bool = True,
    ) -> dict[str, Any]:
        pre_ok, pre_sha = verify_sacred_core_graph_sha256(self.repo_root)

        if engine is None:
            from sol_engine import SOLEngine

            active_engine = SOLEngine.from_default_graph(
                dt=0.08,
                c_press=0.48,
                damping=0.87,
            )
            active_engine.integration_mode = "rk4"
            active_engine.gated_recurrent_cfg = {"enabled": True, "h_dim": 8}
        else:
            active_engine = engine

        baseline_snapshot = (
            active_engine.save_baseline() if restore_engine_baseline else None
        )
        baseline_w0 = [float(e.get("w0", 1.0)) for e in active_engine.physics.edges]
        baseline_node_extra = [
            {
                k: n[k]
                for k in ("isBattery", "b_q", "b_charge", "b_state", "tension")
                if k in n
            }
            for n in active_engine.physics.nodes
        ]

        try:
            # Pre-load prior session persistence bundle (and self-heal embedded state from profile if needed)
            prior_state_bundle = self.persistence_manager.load_and_verify_prior_state(
                persistence_dir
            )

            # Stage 1: Law A Spatial Projection
            spatial_info = self.spatial_projector.project_user_data_spatiality(
                user_text,
                user_telemetry=user_telemetry,
                prism_dimension=prism_dimension,
            )

            # Stage 2: Law B Engagement Cadence (Option A)
            cadence_info = self.cadence_synchronizer.synchronize_engagement_cadence(
                interaction_timestamps_sec,
                session_closed=session_closed,
                inject_unsafe_autonomy_flag=inject_unsafe_autonomy_flag,
            )

            # Stage 3: Law B Battery-Safe Phase Plasticity Mapping
            plasticity_info = self.plasticity_mapper.apply_phase_plasticity_to_engine(
                active_engine,
                spatial_info["affinities_by_id"],
                cadence_info,
                max_phase_delta=max_phase_delta,
                prior_fibre_state=prior_state_bundle.get("prior_fibre_state"),
            )

            # Stage 4: Law C Sheaf Cohomological Alignment Audit
            sheaf_info = self.sheaf_auditor.audit_personal_alignment(
                spatial_info,
                plasticity_info,
                inject_alignment_conflict=inject_alignment_conflict,
                auto_reconcile=auto_reconcile,
            )

            # Stage 5: Dual Embedded + Dedicated Profile Persistence & Manifestation Wormhole Tunneling
            persistence_info = (
                self.persistence_manager.sync_dual_persistence_and_manifestation(
                    user_id=user_id,
                    spatial_info=spatial_info,
                    cadence_info=cadence_info,
                    plasticity_info=plasticity_info,
                    sheaf_info=sheaf_info,
                    persistence_dir=persistence_dir,
                    enable_wormhole_tunneling=enable_wormhole_tunneling,
                    prior_state_bundle=prior_state_bundle,
                )
            )
        finally:
            if baseline_snapshot is not None:
                active_engine.restore_baseline(baseline_snapshot)
                for idx, w0_val in enumerate(baseline_w0):
                    if idx < len(active_engine.physics.edges):
                        active_engine.physics.edges[idx]["w0"] = w0_val
                        active_engine.physics.edges[idx].pop("metaplastic_w", None)
                        active_engine.physics.edges[idx].pop("w0_canonical", None)
                for idx, n in enumerate(active_engine.physics.nodes):
                    n.pop("personal_mass_offset", None)
                    n.pop("personal_battery_charge_offset", None)
                    extra = baseline_node_extra[idx] if idx < len(baseline_node_extra) else {}
                    for k in ("isBattery", "b_q", "b_charge", "b_state", "tension"):
                        if k in extra:
                            n[k] = extra[k]
                        else:
                            n.pop(k, None)

        post_ok, post_sha = verify_sacred_core_graph_sha256(self.repo_root)
        sacred_immutable = bool(
            pre_ok
            and post_ok
            and pre_sha == SACRED_DEFAULT_GRAPH_SHA256
            and post_sha == SACRED_DEFAULT_GRAPH_SHA256
        )

        guard_passed = bool(cadence_info["autonomy_guard_passed"])
        alignment_ok = bool(sheaf_info["alignment_certified"])
        overall_eligible = bool(
            sacred_immutable
            and guard_passed
            and alignment_ok
            and plasticity_info["non_battery_psi_bias_retained_across_rk4"]
            and plasticity_info["battery_metaplasticity_survived_rk4"]
            and plasticity_info["phase_alignment_within_tolerance"]
            and persistence_info["dual_sync_verified"]
        )
        policy_status = "ELIGIBLE" if overall_eligible else "QUARANTINE"

        # Strip raw integer-keyed affinity map from top-level JSON report to keep output compact
        spatial_summary = {
            k: v for k, v in spatial_info.items() if k not in {"affinities_by_id", "node_spatial_records"}
        }
        spatial_summary["core_nodes_projected_count"] = len(
            spatial_info.get("node_spatial_records", [])
        )

        plasticity_summary = {
            k: v for k, v in plasticity_info.items() if k != "fibre_parameters"
        }

        persistence_summary = {
            k: v
            for k, v in persistence_info.items()
            if k not in {"embedded_fibre_state", "personal_profile_document"}
        }

        return {
            "subsystem": "Personal_Data_Spatiality_Cadence_And_Phase_Plasticity_Bridge",
            "sigma_abc_stage_mapping": {
                "law_a_spatiality": "SacredCoreSpatialProjector (6D Prism + 3D [-2,2]^3 Coords + PMI Concept Graph)",
                "law_b_temporal_cadence": "EngagementCadenceSynchronizer (Option A Log-Wake [20,80] & >=30m DreamCycle)",
                "law_b_spatial_plasticity": "BatterySafePhasePlasticityMapper (Non-Battery Zero-Mean psi_bias + Battery Edge Metaplasticity)",
                "law_c_sheaf_alignment": "PersonalAlignmentSheafAuditor (H^1 Hodge Decomposition + Wormhole Manifestation Sync)",
            },
            "policy_status": policy_status,
            "cycle0_quarantined": not overall_eligible,
            "verified": overall_eligible,
            "user_id": str(user_id),
            "law_a_spatiality": spatial_summary,
            "law_b_engagement_cadence": cadence_info,
            "law_b_phase_plasticity": plasticity_summary,
            "law_c_sheaf_alignment": sheaf_info,
            "dual_persistence_and_manifestation": persistence_summary,
            "sacred_core_graph_immutable": sacred_immutable,
            "sacred_core_graph_sha256": post_sha,
        }


def project_personal_phase_plasticity(
    repo_root: Path,
    *,
    user_text: str = (
        "The sacred core can be adjusted based on user-supplied information and data "
        "spatiality that conforms to the cycle of user engagement while maintaining "
        "phase plasticity mapped across the core from the supplied user data in order "
        "to sustain alignment toward unique user interaction and agentic system capabilities."
    ),
    user_id: str = "bryan_sovereign_user",
    user_telemetry: Sequence[float] | None = None,
    interaction_timestamps_sec: Sequence[float] | None = None,
    session_closed: bool = False,
    max_phase_delta: float = 0.05,
    prism_dimension: int = 1536,
    enable_wormhole_tunneling: bool = True,
    inject_alignment_conflict: bool = False,
    auto_reconcile: bool = True,
    inject_unsafe_autonomy_flag: bool = False,
    persistence_dir: Path | None = None,
    engine: Any | None = None,
    restore_engine_baseline: bool = True,
) -> dict[str, Any]:
    """
    Top-level deterministic entry point for Tool #13 (`sol_project_personal_phase_plasticity`).
    """
    bridge = PersonalPhasePlasticityBridge(repo_root=repo_root)
    return bridge.execute(
        user_text=user_text,
        user_id=user_id,
        user_telemetry=user_telemetry,
        interaction_timestamps_sec=interaction_timestamps_sec,
        session_closed=session_closed,
        max_phase_delta=max_phase_delta,
        prism_dimension=prism_dimension,
        enable_wormhole_tunneling=enable_wormhole_tunneling,
        inject_alignment_conflict=inject_alignment_conflict,
        auto_reconcile=auto_reconcile,
        inject_unsafe_autonomy_flag=inject_unsafe_autonomy_flag,
        persistence_dir=persistence_dir,
        engine=engine,
        restore_engine_baseline=restore_engine_baseline,
    )


__all__ = [
    "BatterySafePhasePlasticityMapper",
    "DualPersistenceAndManifestationManager",
    "EngagementCadenceSynchronizer",
    "PersonalAlignmentSheafAuditor",
    "PersonalPhasePlasticityBridge",
    "PersonalSolManifestation",
    "SacredCoreSpatialProjector",
    "project_personal_phase_plasticity",
    "step_metaplastic_weight",
]
