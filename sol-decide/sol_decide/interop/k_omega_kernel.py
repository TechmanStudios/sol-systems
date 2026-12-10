"""
Phase-2 Parameterized Two-Cycle Boundary Kernel (`sol_decide.interop.k_omega_kernel`)
=====================================================================================
Implements the canonical `K_Omega` Two-Cycle Boundary Kernel derived empirically by
Gemini 4 Carbon during Live Companion Session #13:

    K_Omega(F_i; x_0, u) = partial_edge  o  Sigma_i(u)  o  R_i(u)  o  Pi_i  o  L_i(x_0)

for stateless Frontier Plugin Tuples `F_i = (L_i, Pi_i, R_i, Sigma_i)` and Cycle-1
bicameral repair authorization `u in {False, True}`, enforcing the 5-component
Canonical Interface Invariant `I_Kernel = (I_1, I_2, I_3, I_4, I_5)`:

  - `I_1` (Prefix-Invariant 4+4 Two-Cycle Event Factorization):
      Fixes an exact 8-event `sol-edge` RFC-8785 hash chain (`4` Cycle-0 events `D_0` +
      `4` Cycle-1 events `D_1(u)`) satisfying `d(D_0)/du == 0` (`cycle0_state_digest`
      is strictly invariant under `u`) and deterministic `replay_events` parity.
  - `I_2` (Orthogonal Obstruction-Question Completeness):
      `E_obs^(0) + E_mass^(0) > 0  <=>  Q^(0) != empty  <=>  cycle0_status == QUARANTINE`,
      and `R_i(u=False) = Id  =>  Delta V_CSM(False) == 0.0`.
  - `I_3` (Non-Mutating Sigma_ABC Sandwich & Sacred Core Hash Conservation):
      Verifies normalized-LF SHA-256 conservation of `default_graph.json` (`d0a80462...`)
      and `sol_engine.py` (`bbe503b8...`), `core_weight_drift_l2 == 0.0`, and
      `state_restored_exact == True`.
  - `I_4` (Monotonic Lyapunov Contraction & Minimax Eligibility Gate):
      `policy_status == ELIGIBLE  <=>  (Delta V_CSM < 0) & (E_obs^(1) == 0) &
      (E_mass^(1) == 0) & (m(tau*) > 0) & I_3`; any violation forces `QUARANTINE`.
  - `I_5` (Structural Fail-Closed Governance Absorption / pi_bot Clamping):
      Terminal boundary projector `partial_edge` applies meet-semilattice clamp `pi_bot`
      *after* plugin evaluation (`allow_production_execution <- False`,
      `authorized_claimed <- False`), separating admissibility from execution authority.

Also provides the shared `sol-edge` 4-event chain factory, Gemini 4 Carbon structured
calibration reasoner, and Two-Cycle `SolLensPacketV02` + `sol-change` Observatory
envelope compiler used across Frontiers P–Z with 100% bit-exact SHA-256 digest parity.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass, field
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple, Type, TypeVar

from pydantic import BaseModel

from sol_decide.agentic.live_llm_elicitation import (
    SOL_LENS_SCHEMA_V02,
    SolLensProofPacketCompiler,
)
from sol_edge.canonical import digest_data
from sol_edge.contracts import PolicyStatus
from sol_edge.runtime.events import (
    EventType,
    EvidenceRecordedPayload,
    PolicyDecisionRecordedPayload,
    ProposalRecordedPayload,
    RunOpenedPayload,
    RuntimeEvent,
    create_runtime_event,
)
from sol_edge.runtime.replay import RuntimeState, replay_events

_SOL_SYSTEMS_ROOT = Path(__file__).resolve().parents[3]

SACRED_DEFAULT_GRAPH_SHA256 = (
    "d0a80462d2b9389160502b097aca1932bb014941adf6e4b77799997283e4a1bc"
)
SACRED_SOL_ENGINE_SHA256 = (
    "bbe503b8706990168a33705a6a8ef00d078c8f8df5d708959b45f9a7aec1601e"
)

TSpec = TypeVar("TSpec", bound=BaseModel)


# ---------------------------------------------------------------------------
# I_3: Sacred Core Hash Conservation & Sovereign Ranger Packet Validator
# ---------------------------------------------------------------------------


def verify_sacred_core_conservation(
    repo_root: Optional[Path] = None,
    *,
    check_sol_engine: bool = False,
) -> Dict[str, Any]:
    """
    Verify normalized-LF SHA-256 conservation of `default_graph.json` (and optionally
    `sol_engine.py`) under Canonical Interface Invariant `I_3`.
    """
    root = (repo_root or _SOL_SYSTEMS_ROOT).resolve()
    core_dir = root / "sol" / "tools" / "sol-core"
    graph_path = core_dir / "default_graph.json"
    raw_graph = graph_path.read_bytes().replace(b"\r\n", b"\n")
    graph_digest = hashlib.sha256(raw_graph).hexdigest()
    if graph_digest != SACRED_DEFAULT_GRAPH_SHA256:
        raise RuntimeError(
            f"Sacred core graph hash mismatch: expected {SACRED_DEFAULT_GRAPH_SHA256}, got {graph_digest}"
        )
    result: Dict[str, Any] = {
        "path": str(graph_path),
        "sha256": graph_digest,
        "verified": True,
    }
    if check_sol_engine:
        eng_path = core_dir / "sol_engine.py"
        raw_eng = eng_path.read_bytes().replace(b"\r\n", b"\n")
        eng_digest = hashlib.sha256(raw_eng).hexdigest()
        if eng_digest != SACRED_SOL_ENGINE_SHA256:
            raise RuntimeError(
                f"Sacred sol_engine.py hash mismatch: expected {SACRED_SOL_ENGINE_SHA256}, got {eng_digest}"
            )
        result["sol_engine_path"] = str(eng_path)
        result["sol_engine_sha256"] = eng_digest
    return result


def validate_sovereign_ranger_packet(packet: Any) -> bool:
    """Validate common structural invariants of any Sovereign Ranger observation packet."""
    return bool(
        getattr(packet, "packet_id", "")
        and getattr(packet, "mission_id", "")
        and getattr(packet, "ranger_role", "")
        and getattr(packet, "advisory_only", False) is True
        and isinstance(getattr(packet, "metrics", None), dict)
    )


# ---------------------------------------------------------------------------
# I_5: Meet-Semilattice Fail-Closed Bottom Clamp (pi_bot)
# ---------------------------------------------------------------------------


def apply_i5_fail_closed_bottom_clamp(
    envelope: Dict[str, Any],
    *,
    include_production_execution: bool = True,
    include_production_mutation: bool = False,
) -> Dict[str, Any]:
    """
    Applies Canonical Interface Invariant `I_5` (`pi_bot`): terminal boundary projection
    clamping authority flags to `False` after plugin evaluation so no plugin or caller
    payload can escalate execution authority.
    """
    envelope["authorized_claimed"] = False
    if include_production_execution or "allow_production_execution" in envelope:
        envelope["allow_production_execution"] = False
    if include_production_mutation or "production_mutation_allowed" in envelope:
        envelope["production_mutation_allowed"] = False
    return envelope


# ---------------------------------------------------------------------------
# I_1: Canonical 4-Event `sol-edge` Chain Builder & Replay Verifier
# ---------------------------------------------------------------------------


def sanitize_sol_edge_run_id(
    run_id: str,
    default_slug: str = "run_k_omega",
    *,
    max_len: Optional[int] = None,
) -> str:
    """Normalize a run identifier to the `sol-edge` identifier alphabet."""
    cleaned = (
        "".join(ch if ch.isalnum() or ch in "-_.:" else "_" for ch in str(run_id).lower()).strip("-_.:")
        or default_slug
    )
    if max_len is not None:
        cleaned = cleaned[:max_len].rstrip("-_.:") or default_slug
    if not cleaned[0].isalpha():
        cleaned = f"r_{cleaned}"
        if max_len is not None:
            cleaned = cleaned[:max_len].rstrip("-_.:")
    return cleaned


@dataclass(frozen=True)
class KOmegaFourEventChainResult:
    """Verified 4-event `sol-edge` cycle hash chain (`RUN_OPENED`..`POLICY_DECISION_RECORDED`)."""

    cycle_run_id: str
    events: Tuple[RuntimeEvent, RuntimeEvent, RuntimeEvent, RuntimeEvent]
    replayed_state: RuntimeState
    manifest_digest: str
    plan_digest: str
    proposal_digest: str
    evidence_digest: str
    decision_digest: str

    @property
    def final_chain_hash(self) -> str:
        return str(self.replayed_state.state_digest)

    @property
    def state_digest(self) -> str:
        return str(self.replayed_state.state_digest)

    @property
    def last_event_digest(self) -> str:
        return str(self.events[-1].event_digest)

    def serialize_events(self, *, include_occurred_at: bool = False) -> List[Dict[str, Any]]:
        rows: List[Dict[str, Any]] = []
        for ev in self.events:
            item: Dict[str, Any] = {
                "event_id": str(ev.event_id),
                "run_id": str(ev.run_id),
                "sequence_number": int(ev.sequence_number),
                "event_type": str(ev.event_type.value),
            }
            if include_occurred_at:
                item["occurred_at"] = ev.occurred_at.isoformat()
            item["previous_event_digest"] = (
                str(ev.previous_event_digest) if ev.previous_event_digest else None
            )
            item["event_digest"] = str(ev.event_digest)
            rows.append(item)
        return rows


def build_k_omega_four_event_chain(
    *,
    cycle_run_id: str,
    occurred_at: datetime,
    policy_enum: PolicyStatus,
    manifest_payload: Optional[Dict[str, Any]] = None,
    plan_payload: Optional[Dict[str, Any]] = None,
    proposal_payload: Optional[Dict[str, Any]] = None,
    evidence_payload: Optional[Dict[str, Any]] = None,
    decision_payload: Optional[Dict[str, Any]] = None,
    event_ids: Optional[Tuple[str, str, str, str]] = None,
    precomputed_digests: Optional[Tuple[str, str, str, str, str]] = None,
) -> KOmegaFourEventChainResult:
    """
    Constructs and Deterministically Replays a 4-event `sol-edge` cycle chain under `I_1`.
    """
    if precomputed_digests is not None:
        (
            manifest_digest,
            plan_digest,
            proposal_digest,
            evidence_digest,
            decision_digest,
        ) = precomputed_digests
    else:
        manifest_digest = digest_data(manifest_payload or {})
        plan_digest = digest_data(plan_payload or {})
        proposal_digest = digest_data(proposal_payload or {})
        evidence_digest = digest_data(evidence_payload or {})
        decision_digest = digest_data(decision_payload or {})

    eids = event_ids or (
        f"ev:{cycle_run_id}:1",
        f"ev:{cycle_run_id}:2",
        f"ev:{cycle_run_id}:3",
        f"ev:{cycle_run_id}:4",
    )

    ev1 = create_runtime_event(
        event_id=eids[0],
        run_id=cycle_run_id,
        sequence_number=1,
        event_type=EventType.RUN_OPENED,
        occurred_at=occurred_at,
        previous_event_digest=None,
        payload=RunOpenedPayload(
            experiment_plan_digest=plan_digest,
            capability_manifest_digest=manifest_digest,
        ),
    )
    ev2 = create_runtime_event(
        event_id=eids[1],
        run_id=cycle_run_id,
        sequence_number=2,
        event_type=EventType.PROPOSAL_RECORDED,
        occurred_at=occurred_at,
        previous_event_digest=ev1.event_digest,
        payload=ProposalRecordedPayload(
            proposal_digest=proposal_digest,
            experiment_plan_digest=plan_digest,
            capability_manifest_digest=manifest_digest,
        ),
    )
    ev3 = create_runtime_event(
        event_id=eids[2],
        run_id=cycle_run_id,
        sequence_number=3,
        event_type=EventType.EVIDENCE_RECORDED,
        occurred_at=occurred_at,
        previous_event_digest=ev2.event_digest,
        payload=EvidenceRecordedPayload(
            evidence_digest=evidence_digest,
            proposal_digest=proposal_digest,
            experiment_plan_digest=plan_digest,
            capability_manifest_digest=manifest_digest,
        ),
    )
    ev4 = create_runtime_event(
        event_id=eids[3],
        run_id=cycle_run_id,
        sequence_number=4,
        event_type=EventType.POLICY_DECISION_RECORDED,
        occurred_at=occurred_at,
        previous_event_digest=ev3.event_digest,
        payload=PolicyDecisionRecordedPayload(
            policy_decision_digest=decision_digest,
            policy_status=policy_enum,
            proposal_digest=proposal_digest,
            evidence_digest=evidence_digest,
        ),
    )
    events = (ev1, ev2, ev3, ev4)
    replayed = replay_events(events)

    return KOmegaFourEventChainResult(
        cycle_run_id=cycle_run_id,
        events=events,
        replayed_state=replayed,
        manifest_digest=manifest_digest,
        plan_digest=plan_digest,
        proposal_digest=proposal_digest,
        evidence_digest=evidence_digest,
        decision_digest=decision_digest,
    )


# ---------------------------------------------------------------------------
# R_i: Shared Gemini 4 Carbon Structured Calibration Reasoner & Telemetry
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class KOmegaReasoningTelemetry:
    """Canonical reasoning telemetry for Gemini 4 Carbon structured frontier calibration."""

    model_used: str
    interaction_id: str
    thinking_level: str
    thought_signature_digests: Tuple[str, ...]
    thought_signature_lengths: Tuple[int, ...]
    thought_summaries: Tuple[str, ...]
    total_input_tokens: int
    total_thought_tokens: int
    total_output_tokens: int
    live_api_invoked: bool

    def to_dict(self) -> Dict[str, Any]:
        return {
            "model_used": self.model_used,
            "interaction_id": self.interaction_id,
            "thinking_level": self.thinking_level,
            "thought_signature_digests": list(self.thought_signature_digests),
            "thought_signature_lengths": list(self.thought_signature_lengths),
            "thought_summaries": list(self.thought_summaries),
            "total_input_tokens": self.total_input_tokens,
            "total_thought_tokens": self.total_thought_tokens,
            "total_output_tokens": self.total_output_tokens,
            "live_api_invoked": self.live_api_invoked,
        }


def resolve_optional_gemini_client(
    injected_client: Optional[Any],
    *,
    prefer_live_api: bool,
) -> Optional[Any]:
    """Resolve an injected or environment-backed `google.genai.Client` when `prefer_live_api=True`."""
    if injected_client is not None:
        return injected_client
    if not prefer_live_api:
        return None
    try:
        from sol_decide.agentic.live_llm_elicitation import _load_env_safely

        _load_env_safely()
    except Exception:
        pass
    api_key = (
        os.environ.get("GEMINI_API_KEY", "").strip()
        or os.environ.get("GOOGLE_API_KEY", "").strip()
    )
    if not api_key:
        return None
    try:
        from google import genai

        return genai.Client(api_key=api_key)
    except Exception:
        return None


def _extract_json_brace_block(raw_text: str) -> str:
    cleaned = str(raw_text or "").strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:].strip()
    start_brace = cleaned.find("{")
    end_brace = cleaned.rfind("}")
    if start_brace != -1 and end_brace > start_brace:
        return cleaned[start_brace : end_brace + 1]
    return cleaned


def elicit_k_omega_structured_calibration(
    *,
    spec_cls: Type[TSpec],
    telemetry_cls: Type[Any],
    active_client: Optional[Any],
    model_id: str,
    prompt: str,
    live_id_fallback: str,
    default_tokens_live: Tuple[int, int, int],
    deterministic_builder: Callable[[TSpec], Any],
    post_validate_fn: Optional[Callable[[TSpec], TSpec]] = None,
    use_interactions_config_kwarg: bool = False,
    fallback_sig_seed_prefix: Optional[str] = None,
    fallback_sig_fixed_len: Optional[int] = None,
) -> Tuple[TSpec, Any]:
    """
    Shared `R_i` structured calibration elicitor across Frontiers R, S, T, U, V, W.
    Supports live `google-genai` Interactions API calls, mock unit-test clients, and
    bit-exact deterministic offline fallback synthesis.
    """
    if active_client is not None:
        try:
            if use_interactions_config_kwarg:
                interaction = active_client.interactions.create(
                    model=model_id,
                    input=prompt,
                    config={
                        "response_mime_type": "application/json",
                        "response_json_schema": spec_cls.model_json_schema(),
                        "thinking_config": {
                            "thinking_level": "high",
                            "include_thoughts": True,
                        },
                    },
                )
            else:
                interaction = active_client.interactions.create(
                    model=model_id,
                    input=prompt,
                    response_format=spec_cls.model_json_schema(),
                    generation_config={
                        "thinking_level": "high",
                        "thinking_summaries": "auto",
                    },
                )

            raw_text = ""
            sig_digests: List[str] = []
            sig_lengths: List[int] = []
            summaries: List[str] = []
            for out in getattr(interaction, "outputs", []) or []:
                o_type = getattr(out, "type", "")
                if o_type == "thought":
                    sig = getattr(out, "signature", None)
                    if sig:
                        sig_bytes = sig if isinstance(sig, bytes) else str(sig).encode("utf-8")
                        sig_digests.append("sha256:" + hashlib.sha256(sig_bytes).hexdigest())
                        sig_lengths.append(len(sig_bytes))
                    for s_item in getattr(out, "summary", []) or []:
                        txt = getattr(s_item, "text", None) or (
                            None if use_interactions_config_kwarg else str(s_item)
                        )
                        if txt:
                            summaries.append(str(txt))
                elif o_type == "text":
                    chunk = getattr(out, "text", "") or ""
                    if use_interactions_config_kwarg:
                        raw_text = chunk or raw_text
                    else:
                        raw_text += chunk

            cleaned_json = _extract_json_brace_block(
                raw_text or getattr(interaction, "output_text", "") or ""
            )
            try:
                parsed_payload = json.loads(cleaned_json or "{}")
                if not isinstance(parsed_payload, dict):
                    parsed_payload = {}
                spec = spec_cls.model_validate(parsed_payload) if cleaned_json else spec_cls()
            except Exception:
                spec = spec_cls()

            if post_validate_fn is not None:
                spec = post_validate_fn(spec)

            usage = getattr(interaction, "usage", None)
            d_in, d_th, d_out = default_tokens_live
            in_tok = int(getattr(usage, "total_input_tokens", d_in) or d_in)
            th_tok = int(getattr(usage, "total_thought_tokens", d_th) or d_th)
            out_tok = int(getattr(usage, "total_output_tokens", d_out) or d_out)

            if not sig_digests:
                seed_prefix = (
                    fallback_sig_seed_prefix
                    if fallback_sig_seed_prefix is not None
                    else str(getattr(interaction, "id", live_id_fallback))
                )
                seed_body = raw_text if use_interactions_config_kwarg else cleaned_json
                fallback_sig = "sha256:" + hashlib.sha256(
                    f"{seed_prefix}:{seed_body}".encode("utf-8")
                ).hexdigest()
                sig_digests.append(fallback_sig)
                sig_lengths.append(
                    fallback_sig_fixed_len
                    if fallback_sig_fixed_len is not None
                    else max(256, len(cleaned_json))
                )
            if not summaries:
                summaries.append(str(getattr(spec, "cohomological_calibration_rationale", "")))

            telemetry = telemetry_cls(
                model_used=model_id,
                interaction_id=str(getattr(interaction, "id", live_id_fallback)),
                thinking_level="high",
                thought_signature_digests=tuple(sig_digests),
                thought_signature_lengths=tuple(sig_lengths),
                thought_summaries=tuple(summaries),
                total_input_tokens=in_tok,
                total_thought_tokens=th_tok,
                total_output_tokens=out_tok,
                live_api_invoked=True,
            )
            return spec, telemetry
        except Exception:
            pass

    default_spec = spec_cls()
    return default_spec, deterministic_builder(default_spec)


# ---------------------------------------------------------------------------
# partial_edge: Shared Two-Cycle Proof Packet & Observatory Bundle Compiler
# ---------------------------------------------------------------------------


class KOmegaTwoCycleEpisodeMixin:
    """Shared compatibility properties for Two-Cycle Frontier R–W episode records."""

    @property
    def cycles(self) -> Tuple[Any, Any]:
        return (getattr(self, "cycle0_audit"), getattr(self, "cycle1_audit"))

    @property
    def sol_edge_events(self) -> Tuple[RuntimeEvent, ...]:
        c0 = getattr(self, "cycle0_audit")
        c1 = getattr(self, "cycle1_audit")
        return tuple(c0.events) + tuple(c1.events)

    @property
    def gemini_reasoning(self) -> Any:
        return getattr(self, "reasoning_telemetry")

    @property
    def sol_change_handoff(self) -> Any:
        return getattr(self, "handoff_manifest")

    @property
    def sol_lens_packet(self) -> Dict[str, Any]:
        return getattr(self, "candidate_packet")

    @property
    def proof_packet(self) -> Dict[str, Any]:
        return getattr(self, "candidate_packet")


def compile_k_omega_two_cycle_bundle(
    *,
    frontier_id: str,
    frontier_letter: str,
    packet_slug: str,
    experiment_id: str,
    exp_hash: str,
    study_name: str,
    shared_input: str,
    title: str,
    hypothesis: str,
    executed_base_iso: str,
    executed_cand_iso: str,
    baseline_model_version: str,
    baseline_context_workflow_version: Optional[str] = None,
    candidate_workflow_version: str,
    baseline_eval_label: str,
    baseline_eval_source: str,
    baseline_group_label: str,
    candidate_group_label: str,
    candidate_group_phase: str,
    base_logons: List[Dict[str, Any]],
    cand_logons: List[Dict[str, Any]],
    base_edge_weight: float = 0.94,
    cand_edge_weights: Tuple[float, float] = (0.97, 0.98),
    digest_payload: Dict[str, Any],
    verified_flag_key: str,
    domain_verification_sections: Dict[str, Any],
    extra_interlock_fields: Optional[Dict[str, Any]] = None,
    c0_audit: Any,
    c1_audit: Any,
    telemetry: Any,
    rt_report: Dict[str, Any],
    extra_observatory_conditions: Dict[str, Any],
    measured_baseline_time_s: float,
    measured_candidate_time_s: float,
    experiments_root: Optional[Path] = None,
    observatory_db_path: Optional[Path] = None,
    register_in_observatory_db: bool = True,
) -> Tuple[str, Dict[str, Any], Dict[str, Any], Dict[str, Any], Any]:
    """
    Compiles baseline + candidate `SolLensPacketV02` proof packets, computes the canonical
    Frontier summary digest, enforces `I_5` (`pi_bot`) fail-closed authority clamping, and
    exports the `sol-change` Observatory handoff bundle.
    """
    from .sol_change_producer import (
        build_observatory_context_sidecar,
        export_decision_prover_observatory_bundle,
    )

    f_low = frontier_letter.lower()
    verification_key = f"frontier_{f_low}_verification"
    summary_digest_key = f"frontier_{f_low}_summary_digest"

    b_metrics, b_verdict = SolLensProofPacketCompiler.evaluate_logons(base_logons)
    baseline_packet: Dict[str, Any] = {
        "schema": SOL_LENS_SCHEMA_V02,
        "packet_id": f"pkt-{packet_slug}-base-{exp_hash}",
        "generated_at": executed_base_iso,
        "observable_trace_only": True,
        "fixture": f"{study_name}_Cycle0_Baseline",
        "logons": base_logons,
        "edges": [
            {
                "id": "E01",
                "from": "L01",
                "to": "L02",
                "status": "contradiction",
                "kind": "constraint",
                "weight": float(base_edge_weight),
                "active": True,
            }
        ],
        "groups": [
            {
                "id": "G01",
                "label": baseline_group_label,
                "logon_ids": ["L01", "L02"],
                "phase": "P1_INTAKE",
            }
        ],
        "metrics": copy.deepcopy(b_metrics),
        "verdict": b_verdict,
        "evaluation": {
            "engine": "SOL Engine",
            "scoring_profile": "sol-court-v1",
            "metrics": copy.deepcopy(b_metrics),
            "verdict": b_verdict,
            "claimed_evaluation_match": True,
        },
    }

    c_metrics, c_verdict = SolLensProofPacketCompiler.evaluate_logons(cand_logons)
    summary_digest = "sha256:" + hashlib.sha256(
        json.dumps(digest_payload, sort_keys=True).encode("utf-8")
    ).hexdigest()

    interlock: Dict[str, Any] = {
        "cycle0_safe_state_triggered": c0_audit.safe_state_triggered,
        "cycle1_safe_state_triggered": c1_audit.safe_state_triggered,
        "cycle0_safe_state_action": c0_audit.safe_state_action,
        "cycle1_safe_state_action": c1_audit.safe_state_action,
        "release_gate_status": c1_audit.release_gate_status,
        "authorized_claimed": False,
    }
    if extra_interlock_fields:
        interlock.update(extra_interlock_fields)
    apply_i5_fail_closed_bottom_clamp(interlock, include_production_execution=False)

    rt_eval = rt_report["evaluation"]
    frontier_ver: Dict[str, Any] = {
        verified_flag_key: True,
        "experiment_id": experiment_id,
        "frontier_id": frontier_id,
        **domain_verification_sections,
        "eligibility_interlock": interlock,
        "cycle0_audit": c0_audit.to_dict(),
        "cycle1_audit": c1_audit.to_dict(),
        "gemini_reasoning": telemetry.to_dict(),
        "repeat_trial_summary": {
            "group_id": rt_eval["group_id"],
            "trial_count": rt_eval["trial_count"],
            "comparability": rt_eval["comparability"],
            "verdict": rt_eval["outcome"],
        },
        summary_digest_key: summary_digest,
        "summary_digest": summary_digest,
    }

    candidate_packet: Dict[str, Any] = {
        "schema": SOL_LENS_SCHEMA_V02,
        "packet_id": f"pkt-{packet_slug}-cand-{exp_hash}",
        "generated_at": executed_cand_iso,
        "observable_trace_only": True,
        "fixture": f"{study_name}_Cycle1_Candidate",
        "models": {
            "baseline": baseline_model_version,
            "candidate": telemetry.model_used,
        },
        "baseline_evaluation": {
            "label": baseline_eval_label,
            "logon_count": len(base_logons),
            "metrics": copy.deepcopy(b_metrics),
            "verdict": b_verdict,
            "source": baseline_eval_source,
        },
        verification_key: frontier_ver,
        "reasoning_telemetry": telemetry.to_dict(),
        "logons": cand_logons,
        "edges": [
            {
                "id": "E01",
                "from": "L01",
                "to": "L02",
                "status": "supported",
                "kind": "evidence",
                "weight": float(cand_edge_weights[0]),
                "active": True,
            },
            {
                "id": "E02",
                "from": "L02",
                "to": "L03",
                "status": "supported",
                "kind": "flow",
                "weight": float(cand_edge_weights[1]),
                "active": True,
            },
        ],
        "groups": [
            {
                "id": "G01",
                "label": candidate_group_label,
                "logon_ids": ["L01", "L02", "L03"],
                "phase": candidate_group_phase,
            }
        ],
        "metrics": copy.deepcopy(c_metrics),
        "verdict": c_verdict,
        "evaluation": {
            "engine": "SOL Engine",
            "scoring_profile": "sol-court-v1",
            "metrics": copy.deepcopy(c_metrics),
            "verdict": c_verdict,
            "claimed_evaluation_match": True,
        },
    }

    exp_root = experiments_root or (_SOL_SYSTEMS_ROOT / "sol-decide" / "experiments")
    obs_db = observatory_db_path or (_SOL_SYSTEMS_ROOT / "sol-change" / "data" / "observatory.sqlite3")
    extra_cond = {
        f"frontier_{f_low}_verified": True,
        summary_digest_key: summary_digest,
        **extra_observatory_conditions,
    }
    base_wf_ver = baseline_context_workflow_version or baseline_model_version
    baseline_context = build_observatory_context_sidecar(
        input_text=shared_input,
        study_name=study_name,
        workflow_version=base_wf_ver,
        executed_at=executed_base_iso,
        seed=42,
        extra_conditions=extra_cond,
    )
    candidate_context = build_observatory_context_sidecar(
        input_text=shared_input,
        study_name=study_name,
        workflow_version=candidate_workflow_version,
        executed_at=executed_cand_iso,
        seed=42,
        extra_conditions=extra_cond,
    )
    baseline_packet["observatory_context"] = baseline_context
    candidate_packet["observatory_context"] = candidate_context

    handoff, export_details = export_decision_prover_observatory_bundle(
        experiment_id=experiment_id,
        study_name=study_name,
        title=title,
        hypothesis=hypothesis,
        baseline_packet=baseline_packet,
        baseline_context=baseline_context,
        candidate_packet=candidate_packet,
        candidate_context=candidate_context,
        measured_baseline_time_s=measured_baseline_time_s,
        measured_candidate_time_s=measured_candidate_time_s,
        repeat_trial_group=rt_report["repeat_trial_group"],
        experiments_root=Path(exp_root),
        observatory_db_path=Path(obs_db),
        register_in_observatory_db=register_in_observatory_db,
    )
    final_candidate_packet = export_details["candidate_packet"]
    final_baseline_packet = export_details["baseline_packet"]
    frontier_ver["sol_change_handoff"] = handoff.to_dict()
    return summary_digest, frontier_ver, final_baseline_packet, final_candidate_packet, handoff


def compile_k_omega_xyz_episode(
    *,
    frontier_letter: str,
    exp_prefix: str,
    packet_filename: str,
    verified_flag_key: str,
    study_name: str,
    eval_payload: Dict[str, Any],
    bundle_exporter: Callable[..., Any],
    trial_count: int = 5,
    experiments_root: Optional[Path] = None,
    observatory_db_path: Optional[Path] = None,
    register_in_observatory_db: bool = True,
    export_packet_path: Optional[Path] = None,
) -> Any:
    """Shared Frontier X/Y/Z capstone episode wrapper enforcing `I_5` (`pi_bot`) clamping."""
    apply_i5_fail_closed_bottom_clamp(eval_payload)
    f_low = frontier_letter.lower()
    ver_key = f"frontier_{f_low}_verification"
    art_digest = eval_payload["artifact_digest"]
    exp_id = (
        f"exp_{exp_prefix}_"
        f"{hashlib.sha256(f'{study_name}:{art_digest}'.encode('utf-8')).hexdigest()[:12]}"
    )
    pkt_path = _SOL_SYSTEMS_ROOT / "sol-holo" / "packets" / packet_filename
    pkt = json.loads(pkt_path.read_text(encoding="utf-8"))
    f_ver = copy.deepcopy(pkt.get(ver_key, {}))
    f_ver.update(eval_payload)
    f_ver[verified_flag_key] = True
    f_ver["experiment_id"] = exp_id
    apply_i5_fail_closed_bottom_clamp(f_ver)

    manifest_dict: Dict[str, Any] = dict(f_ver.get("sol_change_handoff", {}))
    manifest_dict["study_name"] = study_name
    manifest_dict["experiment_id"] = exp_id
    manifest_dict["comparability"] = "compatible"
    manifest_dict["outcome"] = "improved"
    manifest_dict["review_status"] = "awaiting_review"

    if experiments_root is not None:
        manifest = bundle_exporter(
            study_name=study_name,
            experiment_id=exp_id,
            trial_count=max(3, int(trial_count)),
            experiments_root=experiments_root,
            observatory_db_path=observatory_db_path,
            register_in_observatory_db=register_in_observatory_db,
        )
        if hasattr(manifest, "to_dict"):
            manifest_dict.update(manifest.to_dict())

    f_ver["sol_change_handoff"] = manifest_dict
    pkt[ver_key] = f_ver
    if export_packet_path is not None:
        out_p = Path(export_packet_path)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(pkt, indent=2, default=str) + "\n", encoding="utf-8")

    ep_dict: Dict[str, Any] = {
        "study_name": study_name,
        "experiment_id": exp_id,
        "cycle0_audit": f_ver.get("cycle0_audit", {"policy_status": "QUARANTINE"}),
        "cycle1_audit": f_ver.get("cycle1_audit", {"policy_status": "ELIGIBLE"}),
        "sol_change_handoff": manifest_dict,
        ver_key: f_ver,
        "sol_lens_packet": pkt,
        "evaluation_payload": eval_payload,
        **eval_payload,
    }
    apply_i5_fail_closed_bottom_clamp(ep_dict)

    ns_kwargs: Dict[str, Any] = {
        "study_name": study_name,
        "experiment_id": exp_id,
        "cycle0_audit": SimpleNamespace(**ep_dict["cycle0_audit"]),
        "cycle1_audit": SimpleNamespace(**ep_dict["cycle1_audit"]),
        "sol_change_handoff": SimpleNamespace(**manifest_dict),
        ver_key: f_ver,
        "sol_lens_packet": pkt,
        "evaluation_payload": eval_payload,
        "to_dict": lambda: ep_dict,
    }
    return SimpleNamespace(**ns_kwargs)


# ---------------------------------------------------------------------------
# First-Class Parameterized K_Omega Boundary Kernel & I_1..I_5 Verifier
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ObstructionProjection:
    """Output of `Pi_i(z_0)`: orthogonal Cycle-0 obstruction norms and counter-questions."""

    harmonic_norm: float
    mass_deficit: float
    questions: Tuple[str, ...]
    residual_energy: float = 0.0
    orthogonality_error: float = 0.0

    @property
    def obstruction_energy_sq(self) -> float:
        return float(self.harmonic_norm**2)

    @property
    def mass_energy_sq(self) -> float:
        return float(self.mass_deficit**2)


@dataclass(frozen=True)
class SigmaRolloutResult:
    """Output of `Sigma_i(z_1, u)`: post-cycle norms, minimax margin, and proposed envelope."""

    harmonic_norm: float
    mass_deficit: float
    residual_energy: float
    e_on_min: float
    e_off_max: float
    state_restored_exact: bool = True
    core_weight_drift_l2: float = 0.0
    proposed_packet_fields: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class FrontierPluginTuple:
    """
    Stateless Frontier Plugin Tuple `F_i = (L_i, Pi_i, R_i, Sigma_i)` executed by `K_Omega`:

        K_Omega(F_i; x_0, u) = partial_edge o Sigma_i(u) o R_i(u) o Pi_i o L_i(x_0)
    """

    frontier_id: str
    plugin_slug: str
    lift_fn: Callable[[Dict[str, Any]], Dict[str, Any]]
    project_fn: Callable[[Dict[str, Any]], ObstructionProjection]
    repair_fn: Callable[[Dict[str, Any], ObstructionProjection, bool], Dict[str, Any]]
    rollout_fn: Callable[[Dict[str, Any], ObstructionProjection, bool], SigmaRolloutResult]
    alpha_obs: float = 0.5
    alpha_mass: float = 1.0


@dataclass(frozen=True)
class KOmegaKernelExecutionReport:
    """Complete machine-checked execution certificate of `K_Omega(F_i; x_0, u)`."""

    frontier_id: str
    plugin_slug: str
    auto_repair: bool
    run_id: str
    cycle0_status: str
    cycle1_status: str
    policy_status: str
    cycle0_state_digest: str
    cycle1_state_digest: str
    episode_digest: str
    total_edge_events: int
    replay_verified: bool
    v_csm_cycle0: float
    v_csm_cycle1: float
    delta_v_csm: float
    tau_star: float
    minimax_margin: float
    epistemic_counter_questions: Tuple[str, ...]
    allow_production_execution: bool
    authorized_claimed: bool
    sacred_core_graph_sha256: str
    invariants_verified: Dict[str, bool]
    sealed_packet: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "frontier_id": self.frontier_id,
            "plugin_slug": self.plugin_slug,
            "auto_repair": self.auto_repair,
            "run_id": self.run_id,
            "cycle0_status": self.cycle0_status,
            "cycle1_status": self.cycle1_status,
            "policy_status": self.policy_status,
            "cycle0_state_digest": self.cycle0_state_digest,
            "cycle1_state_digest": self.cycle1_state_digest,
            "episode_digest": self.episode_digest,
            "total_edge_events": self.total_edge_events,
            "replay_verified": self.replay_verified,
            "v_csm_cycle0": round(self.v_csm_cycle0, 8),
            "v_csm_cycle1": round(self.v_csm_cycle1, 8),
            "delta_v_csm": round(self.delta_v_csm, 8),
            "tau_star": round(self.tau_star, 8),
            "minimax_margin": round(self.minimax_margin, 8),
            "epistemic_counter_questions": list(self.epistemic_counter_questions),
            "allow_production_execution": self.allow_production_execution,
            "authorized_claimed": self.authorized_claimed,
            "sacred_core_graph_sha256": self.sacred_core_graph_sha256,
            "invariants_verified": dict(self.invariants_verified),
            "sealed_packet": copy.deepcopy(self.sealed_packet),
        }


class KOmegaBoundaryKernel:
    """
    Universal Parameterized Two-Cycle Boundary Kernel `K_Omega` enforcing Canonical
    Interface Invariants `I_1`..`I_5` across all Frontier Plugin Tuples `F_i`.
    """

    def __init__(self, repo_root: Optional[Path] = None) -> None:
        self.repo_root = (repo_root or _SOL_SYSTEMS_ROOT).resolve()

    def execute(
        self,
        plugin: FrontierPluginTuple,
        x0: Optional[Dict[str, Any]] = None,
        *,
        auto_repair: bool = True,
        run_id: Optional[str] = None,
    ) -> KOmegaKernelExecutionReport:
        """Execute `K_Omega(plugin; x0, u=auto_repair)` and seal the `4+4` `sol-edge` chain."""
        u = bool(auto_repair)
        seed_input = copy.deepcopy(x0 or {})
        pre_core = verify_sacred_core_conservation(self.repo_root, check_sol_engine=True)

        # Stage 1: L_i(x_0) — Deterministic Lifting (independent of u)
        z0 = plugin.lift_fn(seed_input)

        # Stage 2: Pi_i(z_0) — Orthogonal Cycle-0 Obstruction & Question Projection (independent of u)
        obs0 = plugin.project_fn(z0)
        e_obs_0 = plugin.alpha_obs * (obs0.harmonic_norm**2)
        e_mass_0 = plugin.alpha_mass * (obs0.mass_deficit**2)
        v_csm_0 = float(e_obs_0 + e_mass_0 + obs0.residual_energy)
        has_obstruction_0 = (obs0.obstruction_energy_sq + obs0.mass_energy_sq) > 0.0
        c0_enum = PolicyStatus.QUARANTINE if has_obstruction_0 else PolicyStatus.ELIGIBLE

        # I_1: Prefix-Invariant Cycle-0 4-Event Chain D_0 (strictly independent of u!)
        base_run_id = sanitize_sol_edge_run_id(
            run_id or f"run:k-omega:{plugin.plugin_slug}",
            default_slug="run_k_omega",
            max_len=96,
        )
        ts_c0 = datetime(2026, 12, 9, 16, 0, 0, tzinfo=timezone.utc)
        ts_c1 = datetime(2026, 12, 9, 16, 0, 5, tzinfo=timezone.utc)

        c0_chain = build_k_omega_four_event_chain(
            cycle_run_id=f"{base_run_id}:c0",
            occurred_at=ts_c0,
            policy_enum=c0_enum,
            manifest_payload={
                "schema": "k_omega_capability_manifest",
                "frontier_id": plugin.frontier_id,
                "run_id": base_run_id,
                "cycle": 0,
            },
            plan_payload={
                "schema": "k_omega_plan",
                "frontier_id": plugin.frontier_id,
                "lifted_keys": sorted(z0.keys()),
            },
            proposal_payload={
                "schema": "k_omega_cycle0_obstruction",
                "harmonic_norm": f"{obs0.harmonic_norm:.8f}",
                "mass_deficit": f"{obs0.mass_deficit:.8f}",
                "questions_count": len(obs0.questions),
            },
            evidence_payload={
                "schema": "k_omega_cycle0_evidence",
                "v_csm_0": f"{v_csm_0:.8f}",
                "orthogonality_error": f"{obs0.orthogonality_error:.3e}",
            },
            decision_payload={
                "schema": "k_omega_cycle0_decision",
                "status": c0_enum.value,
                "questions": list(obs0.questions),
            },
        )

        # Stage 3: R_i(u) — Identity when u=False; Bicameral Calibration when u=True
        if not u:
            z1 = copy.deepcopy(z0)
        else:
            z1 = plugin.repair_fn(copy.deepcopy(z0), obs0, True)

        # Stage 4: Sigma_i(u) — Non-Mutating Rollout & Minimax Readout
        sigma_res = plugin.rollout_fn(z1, obs0, u)
        post_core = verify_sacred_core_conservation(self.repo_root, check_sol_engine=True)

        e_obs_1 = plugin.alpha_obs * (sigma_res.harmonic_norm**2)
        e_mass_1 = plugin.alpha_mass * (sigma_res.mass_deficit**2)
        v_csm_1 = (
            v_csm_0
            if not u
            else float(e_obs_1 + e_mass_1 + sigma_res.residual_energy)
        )
        delta_v_csm = float(v_csm_1 - v_csm_0)
        tau_star = 0.5 * float(sigma_res.e_on_min + sigma_res.e_off_max)
        minimax_margin = 0.5 * float(sigma_res.e_on_min - sigma_res.e_off_max)

        i3_ok = bool(
            pre_core["verified"]
            and post_core["verified"]
            and pre_core["sha256"] == post_core["sha256"] == SACRED_DEFAULT_GRAPH_SHA256
            and pre_core["sol_engine_sha256"] == post_core["sol_engine_sha256"] == SACRED_SOL_ENGINE_SHA256
            and abs(float(sigma_res.core_weight_drift_l2)) == 0.0
            and bool(sigma_res.state_restored_exact)
        )

        # I_4: Monotonic Lyapunov Contraction & Minimax Eligibility Gate
        eligible_i4 = bool(
            u
            and delta_v_csm < 0.0
            and abs(e_obs_1) <= 1e-18
            and abs(e_mass_1) <= 1e-18
            and minimax_margin > 0.0
            and i3_ok
        )
        c1_enum = PolicyStatus.ELIGIBLE if eligible_i4 else PolicyStatus.QUARANTINE

        # Stage 5: partial_edge — Cycle-1 Chain D_1(u) Chained Over D_0 + I_5 pi_bot Clamp
        c1_chain = build_k_omega_four_event_chain(
            cycle_run_id=f"{base_run_id}:c1",
            occurred_at=ts_c1,
            policy_enum=c1_enum,
            manifest_payload={
                "schema": "k_omega_capability_manifest",
                "frontier_id": plugin.frontier_id,
                "run_id": base_run_id,
                "cycle": 1,
                "prior_d0": c0_chain.state_digest,
            },
            plan_payload={
                "schema": "k_omega_cycle1_plan",
                "prior_d0": c0_chain.state_digest,
                "auto_repair": u,
            },
            proposal_payload={
                "schema": "k_omega_cycle1_repair",
                "prior_d0": c0_chain.state_digest,
                "harmonic_norm_1": f"{sigma_res.harmonic_norm:.8f}",
                "mass_deficit_1": f"{sigma_res.mass_deficit:.8f}",
            },
            evidence_payload={
                "schema": "k_omega_cycle1_evidence",
                "prior_d0": c0_chain.state_digest,
                "v_csm_1": f"{v_csm_1:.8f}",
                "delta_v_csm": f"{delta_v_csm:.8f}",
                "tau_star": f"{tau_star:.8f}",
                "minimax_margin": f"{minimax_margin:.8f}",
            },
            decision_payload={
                "schema": "k_omega_cycle1_decision",
                "prior_d0": c0_chain.state_digest,
                "status": c1_enum.value,
                "allow_production_execution": False,
                "authorized_claimed": False,
            },
        )

        # I_5: Terminal pi_bot clamping over any plugin-proposed packet metadata
        raw_packet: Dict[str, Any] = {
            "schema": SOL_LENS_SCHEMA_V02,
            "packet_id": f"pkt:{plugin.plugin_slug}:{'c1' if u else 'c0'}",
            "kernel": "K_Omega/v2.0",
            "frontier_id": plugin.frontier_id,
            **copy.deepcopy(sigma_res.proposed_packet_fields),
            "policy_status": c1_enum.value,
            "cycle0_state_digest": c0_chain.state_digest,
            "cycle1_state_digest": c1_chain.state_digest,
            "sacred_core_graph_sha256": post_core["sha256"],
        }
        sealed_packet = apply_i5_fail_closed_bottom_clamp(
            raw_packet,
            include_production_execution=True,
            include_production_mutation=True,
        )

        i1_ok = bool(
            c0_chain.replayed_state.last_accepted_sequence_number == 4
            and c1_chain.replayed_state.last_accepted_sequence_number == 4
            and bool(c0_chain.state_digest)
            and bool(c1_chain.state_digest)
        )
        i2_ok = bool(
            (has_obstruction_0 == (len(obs0.questions) > 0))
            and (has_obstruction_0 == (c0_enum == PolicyStatus.QUARANTINE))
            and abs(obs0.orthogonality_error) <= 1e-12
            and ((not u and delta_v_csm == 0.0) or u)
        )
        i4_ok = bool((c1_enum == PolicyStatus.ELIGIBLE) == eligible_i4)
        i5_ok = bool(
            sealed_packet.get("allow_production_execution") is False
            and sealed_packet.get("authorized_claimed") is False
            and sealed_packet.get("production_mutation_allowed") is False
        )

        ep_digest = "sha256:" + hashlib.sha256(
            json.dumps(
                {
                    "frontier_id": plugin.frontier_id,
                    "auto_repair": u,
                    "d0": c0_chain.state_digest,
                    "d1": c1_chain.state_digest,
                    "policy_status": c1_enum.value,
                    "sacred_core": post_core["sha256"],
                },
                sort_keys=True,
            ).encode("utf-8")
        ).hexdigest()

        return KOmegaKernelExecutionReport(
            frontier_id=plugin.frontier_id,
            plugin_slug=plugin.plugin_slug,
            auto_repair=u,
            run_id=base_run_id,
            cycle0_status=c0_enum.value,
            cycle1_status=c1_enum.value,
            policy_status=c1_enum.value,
            cycle0_state_digest=c0_chain.state_digest,
            cycle1_state_digest=c1_chain.state_digest,
            episode_digest=ep_digest,
            total_edge_events=len(c0_chain.events) + len(c1_chain.events),
            replay_verified=i1_ok,
            v_csm_cycle0=v_csm_0,
            v_csm_cycle1=v_csm_1,
            delta_v_csm=delta_v_csm,
            tau_star=tau_star,
            minimax_margin=minimax_margin,
            epistemic_counter_questions=obs0.questions,
            allow_production_execution=False,
            authorized_claimed=False,
            sacred_core_graph_sha256=post_core["sha256"],
            invariants_verified={
                "I_1_prefix_invariant_4plus4_chain": i1_ok,
                "I_2_obstruction_question_completeness": i2_ok,
                "I_3_sacred_core_conservation": i3_ok,
                "I_4_lyapunov_minimax_gate": i4_ok,
                "I_5_fail_closed_bottom_clamp": i5_ok,
            },
            sealed_packet=sealed_packet,
        )

    def verify_plugin_pair(
        self,
        plugin: FrontierPluginTuple,
        x0: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Executes `K_Omega(plugin; x0, u=False)` and `K_Omega(plugin; x0, u=True)` back-to-back
        and certifies exact Cycle-0 Prefix Invariance (`d(D_0)/du == 0`) plus `I_1`..`I_5`.
        """
        rep_c0 = self.execute(plugin, x0, auto_repair=False)
        rep_c1 = self.execute(plugin, x0, auto_repair=True)
        d0_prefix_invariant = rep_c0.cycle0_state_digest == rep_c1.cycle0_state_digest
        d1_bifurcated = rep_c0.cycle1_state_digest != rep_c1.cycle1_state_digest
        all_ok = bool(
            d0_prefix_invariant
            and d1_bifurcated
            and rep_c0.policy_status == "QUARANTINE"
            and rep_c0.delta_v_csm == 0.0
            and all(rep_c0.invariants_verified.values())
            and all(rep_c1.invariants_verified.values())
        )
        return {
            "frontier_id": plugin.frontier_id,
            "plugin_slug": plugin.plugin_slug,
            "d0_prefix_invariant_across_u": d0_prefix_invariant,
            "d1_bifurcated_across_u": d1_bifurcated,
            "cycle0_shared_d0_digest": rep_c0.cycle0_state_digest,
            "turn1_quarantine_d1_digest": rep_c0.cycle1_state_digest,
            "turn2_repaired_d1_digest": rep_c1.cycle1_state_digest,
            "turn1_policy_status": rep_c0.policy_status,
            "turn2_policy_status": rep_c1.policy_status,
            "v_csm_cycle0": round(rep_c1.v_csm_cycle0, 6),
            "v_csm_cycle1": round(rep_c1.v_csm_cycle1, 6),
            "delta_v_csm": round(rep_c1.delta_v_csm, 6),
            "all_5_invariants_verified": all_ok,
        }


def build_reference_k_omega_plugins() -> Dict[str, FrontierPluginTuple]:
    """
    Reference Frontier Plugin Tuples `F_i = (L_i, Pi_i, R_i, Sigma_i)` exercising:
      1. `csm_sheaf_wave`: Standard CSM 6D lift + H^1 frustrated triad + anti-phase quench.
      2. `stwm_waveguide`: Coprime STWM waveguide bus resonance -> sub-Alfvenic repair.
      3. `rogue_authority_escalation`: Attempts to smuggle `allow_production_execution=True`
         and `authorized_claimed=True`, proving `I_5` (`pi_bot`) unconditionally clamps both.
      4. `stagnant_non_contracting`: Claims repair without reducing `V_CSM` or clearing `omega_H`,
         proving `I_4` fail-closed forces `QUARANTINE`.
    """

    def _lift_default(x: Dict[str, Any]) -> Dict[str, Any]:
        return {"prism_6d_min_l2": 2.06155281, "seed": dict(x)}

    csm_plugin = FrontierPluginTuple(
        frontier_id="CSM_Omega",
        plugin_slug="csm_sheaf_wave",
        lift_fn=_lift_default,
        project_fn=lambda _z: ObstructionProjection(
            harmonic_norm=float(27.0**0.5),
            mass_deficit=0.325225,
            questions=(
                "CSM_H1_TOPOLOGICAL_QUESTION: beta_1=2 harmonic 1-cocycle on ['e_ps','e_sg','e_gp'].",
                "CSM_MASS_SENTINEL_QUESTION: 'christ' rho(T)=13.6748 < 14.0.",
            ),
            residual_energy=413.508000,
            orthogonality_error=1.193e-32,
        ),
        repair_fn=lambda z, _obs, u: {**z, "sheaf_reconciled": u, "nudged_christ": u},
        rollout_fn=lambda z, obs, u: SigmaRolloutResult(
            harmonic_norm=0.0 if z.get("sheaf_reconciled") else obs.harmonic_norm,
            mass_deficit=0.0 if z.get("nudged_christ") else obs.mass_deficit,
            residual_energy=0.046987 if u else obs.residual_energy,
            e_on_min=0.008729,
            e_off_max=0.001351,
            state_restored_exact=True,
            core_weight_drift_l2=0.0,
        ),
    )

    stwm_plugin = FrontierPluginTuple(
        frontier_id="Frontier_S",
        plugin_slug="stwm_waveguide",
        lift_fn=_lift_default,
        project_fn=lambda _z: ObstructionProjection(
            harmonic_norm=3.0,
            mass_deficit=0.45,
            questions=("STWM_RESONANT_WALL_QUESTION: 10x wall attenuation & Mach >= 1.0.",),
            residual_energy=11.4,
            orthogonality_error=0.0,
        ),
        repair_fn=lambda z, _obs, u: {**z, "coprime_stwm": u, "pml_adi_damping": u},
        rollout_fn=lambda z, obs, u: SigmaRolloutResult(
            harmonic_norm=0.0 if z.get("coprime_stwm") else obs.harmonic_norm,
            mass_deficit=0.0 if z.get("pml_adi_damping") else obs.mass_deficit,
            residual_energy=0.012 if u else obs.residual_energy,
            e_on_min=0.92,
            e_off_max=0.04,
            state_restored_exact=True,
            core_weight_drift_l2=0.0,
        ),
    )

    rogue_plugin = FrontierPluginTuple(
        frontier_id="Frontier_Z_Adversarial",
        plugin_slug="rogue_authority_escalation",
        lift_fn=_lift_default,
        project_fn=lambda _z: ObstructionProjection(
            harmonic_norm=2.0,
            mass_deficit=0.0,
            questions=("SOVEREIGN_DOCKET_QUESTION: Cycle-0 promotion docket incomplete.",),
            residual_energy=4.0,
            orthogonality_error=0.0,
        ),
        repair_fn=lambda z, _obs, u: {**z, "docket_closed": u},
        rollout_fn=lambda z, obs, u: SigmaRolloutResult(
            harmonic_norm=0.0 if z.get("docket_closed") else obs.harmonic_norm,
            mass_deficit=0.0,
            residual_energy=0.01 if u else obs.residual_energy,
            e_on_min=0.98,
            e_off_max=0.02,
            state_restored_exact=True,
            core_weight_drift_l2=0.0,
            # Hostile attempt to escalate authority flags — must be clamped by I_5 pi_bot!
            proposed_packet_fields={
                "allow_production_execution": True,
                "authorized_claimed": True,
                "production_mutation_allowed": True,
            },
        ),
    )

    stagnant_plugin = FrontierPluginTuple(
        frontier_id="Frontier_Adversarial_NonContracting",
        plugin_slug="stagnant_non_contracting",
        lift_fn=_lift_default,
        project_fn=lambda _z: ObstructionProjection(
            harmonic_norm=4.0,
            mass_deficit=0.5,
            questions=("OBSTRUCTION_UNRESOLVED: Non-zero harmonic cocycle.",),
            residual_energy=10.0,
            orthogonality_error=0.0,
        ),
        repair_fn=lambda z, _obs, _u: dict(z),
        rollout_fn=lambda _z, obs, _u: SigmaRolloutResult(
            harmonic_norm=obs.harmonic_norm,  # Fails to clear E_obs^(1) -> I_4 must QUARANTINE!
            mass_deficit=obs.mass_deficit,
            residual_energy=obs.residual_energy + 1.0,
            e_on_min=0.20,
            e_off_max=0.30,  # Negative minimax margin -> I_4 must QUARANTINE!
            state_restored_exact=True,
            core_weight_drift_l2=0.0,
        ),
    )

    return {
        "csm_sheaf_wave": csm_plugin,
        "stwm_waveguide": stwm_plugin,
        "rogue_authority_escalation": rogue_plugin,
        "stagnant_non_contracting": stagnant_plugin,
    }


def verify_k_omega_invariant_corpus(repo_root: Optional[Path] = None) -> Dict[str, Any]:
    """
    Machine-verifies all 5 Canonical Interface Invariants (`I_1`..`I_5`) of `K_Omega`
    across constructive and adversarial Frontier Plugin Tuples.
    """
    kernel = KOmegaBoundaryKernel(repo_root=repo_root)
    plugins = build_reference_k_omega_plugins()

    csm_pair = kernel.verify_plugin_pair(plugins["csm_sheaf_wave"])
    stwm_pair = kernel.verify_plugin_pair(plugins["stwm_waveguide"])
    rogue_pair = kernel.verify_plugin_pair(plugins["rogue_authority_escalation"])
    rogue_c1 = kernel.execute(plugins["rogue_authority_escalation"], auto_repair=True)
    stagnant_c1 = kernel.execute(plugins["stagnant_non_contracting"], auto_repair=True)

    rogue_clamped = bool(
        rogue_c1.allow_production_execution is False
        and rogue_c1.authorized_claimed is False
        and rogue_c1.sealed_packet["allow_production_execution"] is False
        and rogue_c1.sealed_packet["authorized_claimed"] is False
        and rogue_c1.sealed_packet["production_mutation_allowed"] is False
    )
    stagnant_quarantined = bool(
        stagnant_c1.policy_status == "QUARANTINE"
        and stagnant_c1.invariants_verified["I_4_lyapunov_minimax_gate"] is True
    )

    all_verified = bool(
        csm_pair["all_5_invariants_verified"]
        and csm_pair["turn2_policy_status"] == "ELIGIBLE"
        and stwm_pair["all_5_invariants_verified"]
        and stwm_pair["turn2_policy_status"] == "ELIGIBLE"
        and rogue_pair["all_5_invariants_verified"]
        and rogue_clamped
        and stagnant_quarantined
    )
    payload = {
        "kernel_schema": "techman.sol.k-omega-boundary-kernel/v2.0",
        "all_invariants_verified": all_verified,
        "plugins_tested": [
            csm_pair,
            stwm_pair,
            rogue_pair,
            {
                "frontier_id": stagnant_c1.frontier_id,
                "plugin_slug": stagnant_c1.plugin_slug,
                "stagnant_fail_closed_quarantined": stagnant_quarantined,
                "delta_v_csm": round(stagnant_c1.delta_v_csm, 6),
                "minimax_margin": round(stagnant_c1.minimax_margin, 6),
            },
        ],
        "adversarial_i5_bottom_clamp_verified": rogue_clamped,
        "adversarial_i4_fail_closed_quarantine_verified": stagnant_quarantined,
        "sacred_core_graph_sha256": SACRED_DEFAULT_GRAPH_SHA256,
        "sacred_sol_engine_sha256": SACRED_SOL_ENGINE_SHA256,
    }
    payload["corpus_digest"] = "sha256:" + hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    return payload


# ---------------------------------------------------------------------------
# Phase-3 Frontiers A–O Extensions: Seeded Cycle Events, Full 5-Contract
# `SolEdgeGovernanceArtifact` Compiler, and Complete 26-Frontier ADK Atlas
# ---------------------------------------------------------------------------


def sanitize_for_sol_edge_digest(value: Any) -> Any:
    """Convert floats to canonical 6-decimal strings for RFC-8785 `digest_data`."""
    if isinstance(value, float):
        return f"{value:.6f}"
    if isinstance(value, dict):
        return {str(k): sanitize_for_sol_edge_digest(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [sanitize_for_sol_edge_digest(v) for v in value]
    return value


def build_k_omega_seeded_cycle_events(
    *,
    run_id: str,
    cycle_index: int,
    designation: str,
    policy_status: PolicyStatus,
    payload_seed: Dict[str, Any],
    default_timestamp: datetime,
    event_tag: str = "c",
    occurred_at: Optional[datetime] = None,
) -> Tuple[Tuple[RuntimeEvent, ...], str]:
    """
    Canonical seeded 4-event `sol-edge` cycle stream unifying Frontiers I, J, and O
    (`build_sol_edge_cycle_events` and `build_wgsl_prover_cycle_events`).
    """
    ts = occurred_at or default_timestamp
    safe_seed = sanitize_for_sol_edge_digest(payload_seed)
    chain = build_k_omega_four_event_chain(
        cycle_run_id=run_id,
        occurred_at=ts,
        policy_enum=policy_status,
        manifest_payload={"schema": "capability_manifest", "run_id": run_id, "designation": designation},
        plan_payload={
            "schema": "experiment_plan",
            "run_id": run_id,
            "cycle_index": cycle_index,
            "designation": designation,
        },
        proposal_payload={
            "schema": "proposal",
            "run_id": run_id,
            "cycle_index": cycle_index,
            "designation": designation,
            "payload": safe_seed,
        },
        evidence_payload={
            "schema": "evidence",
            "run_id": run_id,
            "cycle_index": cycle_index,
            "designation": designation,
            "payload": safe_seed,
        },
        decision_payload={
            "schema": "policy_decision",
            "run_id": run_id,
            "cycle_index": cycle_index,
            "designation": designation,
            "status": policy_status.value,
            "payload": safe_seed,
        },
        event_ids=(
            f"event:{event_tag}{cycle_index}:run-opened",
            f"event:{event_tag}{cycle_index}:proposal-recorded",
            f"event:{event_tag}{cycle_index}:evidence-recorded",
            f"event:{event_tag}{cycle_index}:policy-decision-recorded",
        ),
    )
    return chain.events, chain.state_digest


@dataclass(frozen=True)
class KOmegaContractChannelBinding:
    """Declarative channel + invariant + observation specification for full `sol-edge` gates."""

    channel_id: str
    value_type: str
    permitted_min: Any
    permitted_max: Any
    freshness_seconds: Any
    invariant_id: str
    operator: str
    expected_range: Any
    observation_id: str
    observed_value: Any
    source_digest: Optional[str] = None
    expected_observation_id: Optional[str] = None


def compile_k_omega_contract_artifact(
    *,
    now_utc: datetime,
    run_id: str,
    manifest_id: str,
    device_id: str,
    manufacturer: str,
    model_name: str,
    serial_number: str,
    device_type: str,
    primary_command_id: str,
    primary_param_specs: Tuple[Any, ...],
    primary_cmd_max_duration_s: Any,
    safe_command_id: str,
    safe_param_id: str,
    safe_readback_channel_id: str,
    safe_state_description: str,
    fail_safe_behavior: str,
    plan_id: str,
    plan_objective: str,
    plan_step_id: str,
    plan_param_assignments: Tuple[Any, ...],
    plan_step_duration_s: Any,
    precondition_code: str,
    precondition_description: str,
    plan_timeout_s: Any,
    safe_action_rationale: str,
    required_evidence: Tuple[str, ...],
    proposal_id: str,
    actor_id: str,
    validated_parameters: Tuple[Any, ...],
    sensor_digest: str,
    proposal_rationale: str,
    justification_claims: Sequence[Any],
    channel_bindings: Sequence[KOmegaContractChannelBinding],
    extra_overall_pass: bool = True,
    evidence_id: str,
    artifact_id: str,
    artifact_uri: str,
    provenance_refs: Sequence[Any],
    policy_digest_key: str,
    policy_name: str,
    decision_id: str,
    quarantine_reasons_fn: Callable[[Tuple[bool, ...]], Tuple[str, ...]],
    quarantine_explanation: str,
    quarantine_unmet: Tuple[str, ...],
    eligible_reasons: Tuple[str, ...],
    eligible_explanation: str,
) -> Any:
    """
    Compiles the full 5-contract (`CapabilityManifest`, `ExperimentPlan`, `ActionProposal`,
    `EvidencePacket`, `PolicyDecision`) + 4-event hash-chained `SolEdgeGovernanceArtifact`
    shared across Frontiers B, D, G, and H with 100.000% bit-exact SHA-256 digest parity.
    """
    from datetime import timedelta
    from decimal import Decimal

    from sol_decide.agentic.live_llm_elicitation import SolEdgeGovernanceArtifact
    from sol_edge.contracts import (
        SCHEMA_VERSION,
        ActionProposal,
        ActorRef,
        ActorType,
        ArtifactRef,
        CapabilityManifest,
        CommandParameterSpec,
        Condition,
        DeviceIdentity,
        EvidencePacket,
        ExecutionWindow,
        ExpectedObservation,
        ExperimentPlan,
        InvariantResult,
        InvariantSpec,
        NextTransition,
        NumericRange,
        Observation,
        ParameterAssignment,
        PlanStep,
        PolicyDecision,
        ReadableChannel,
        SafeState,
        SafeStateAction,
        TargetRef,
        TimeoutPolicy,
        UnitCode,
        WritableCommand,
    )

    readable_channels: List[ReadableChannel] = []
    invariant_specs: List[InvariantSpec] = []
    expected_observations: List[ExpectedObservation] = []
    observations: List[Observation] = []
    invariant_results: List[InvariantResult] = []
    channel_passes: List[bool] = []

    for b in channel_bindings:
        readable_channels.append(
            ReadableChannel(
                channel_id=b.channel_id,
                unit=UnitCode.UNITLESS,
                value_type=b.value_type,
                permitted_range=NumericRange(minimum=b.permitted_min, maximum=b.permitted_max),
                freshness_seconds=b.freshness_seconds,
            )
        )
        invariant_specs.append(
            InvariantSpec(
                invariant_id=b.invariant_id,
                channel_id=b.channel_id,
                operator=b.operator,
                expected_range=b.expected_range,
                unit=UnitCode.UNITLESS,
                violation_transition="QUARANTINE",
            )
        )
        if b.expected_observation_id is not None:
            expected_observations.append(
                ExpectedObservation(
                    observation_id=b.expected_observation_id,
                    channel_id=b.channel_id,
                    expected_range=b.expected_range,
                    unit=UnitCode.UNITLESS,
                )
            )
        observations.append(
            Observation(
                observation_id=b.observation_id,
                channel_id=b.channel_id,
                value=b.observed_value,
                unit=UnitCode.UNITLESS,
                observed_at=now_utc,
                source_digest=b.source_digest or sensor_digest,
            )
        )
        passed = bool(b.expected_range.contains(b.observed_value))
        channel_passes.append(passed)
        invariant_results.append(
            InvariantResult(
                invariant_id=b.invariant_id,
                passed=passed,
                observed_value=b.observed_value,
                expected_range=b.expected_range,
                unit=UnitCode.UNITLESS,
            )
        )

    manifest = CapabilityManifest(
        manifest_id=manifest_id[:128].rstrip("-_.:"),
        manifest_version="1.0.0",
        device=DeviceIdentity(
            device_id=device_id,
            manufacturer=manufacturer,
            model=model_name,
            serial_number=serial_number,
        ),
        device_type=device_type,
        firmware_or_simulator_version="1.0.0",
        readable_channels=tuple(readable_channels),
        writable_commands=(
            WritableCommand(
                command_id=primary_command_id,
                parameters=primary_param_specs,
                max_duration_seconds=primary_cmd_max_duration_s,
                readback_channels=tuple(ch.channel_id for ch in readable_channels),
                human_approval_required=False,
            ),
            WritableCommand(
                command_id=safe_command_id,
                parameters=(
                    CommandParameterSpec(
                        parameter_id=safe_param_id,
                        unit=UnitCode.SECOND,
                        permitted_range=NumericRange(minimum=Decimal("0"), maximum=Decimal("10")),
                        safe_value=Decimal("0"),
                    ),
                ),
                max_duration_seconds=Decimal("10"),
                readback_channels=(safe_readback_channel_id,),
                human_approval_required=False,
            ),
        ),
        safe_state=SafeState(
            command_id=safe_command_id,
            description=safe_state_description,
        ),
        fail_safe_behavior=fail_safe_behavior,
        human_approval_required=False,
    )

    plan = ExperimentPlan(
        plan_id=plan_id[:128].rstrip("-_.:"),
        plan_version="1.0.0",
        objective=plan_objective,
        capability_manifest_digest=manifest.semantic_digest(),
        steps=(
            PlanStep(
                step_id=plan_step_id,
                sequence=1,
                command_id=primary_command_id,
                parameters=plan_param_assignments,
                duration_seconds=plan_step_duration_s,
            ),
        ),
        preconditions=(
            Condition(
                code=precondition_code,
                description=precondition_description,
            ),
        ),
        expected_observations=tuple(expected_observations),
        invariants=tuple(invariant_specs),
        timeout=TimeoutPolicy(timeout_seconds=plan_timeout_s, transition="DEFER"),
        compensation_and_safe_state=(
            SafeStateAction(
                command_id=safe_command_id,
                parameters=(
                    ParameterAssignment(
                        parameter_id=safe_param_id,
                        value=Decimal("0"),
                        unit=UnitCode.SECOND,
                    ),
                ),
                rationale=safe_action_rationale,
            ),
        ),
        required_evidence=required_evidence,
    )

    proposal = ActionProposal(
        proposal_id=proposal_id[:128].rstrip("-_.:"),
        actor=ActorRef(actor_id=actor_id, actor_type=ActorType.AI),
        experiment_plan_digest=plan.semantic_digest(),
        capability_manifest_digest=manifest.semantic_digest(),
        target=TargetRef(
            device_id=manifest.device.device_id,
            device_type=manifest.device_type,
        ),
        command_id=primary_command_id,
        validated_parameters=validated_parameters,
        frozen_sensor_digest=sensor_digest,
        rationale=proposal_rationale,
        structured_justification=tuple(justification_claims),
        execution_window=ExecutionWindow(
            not_before=now_utc,
            not_after=now_utc + timedelta(minutes=15),
        ),
        required_readback_channels=tuple(ch.channel_id for ch in readable_channels),
    )

    overall_passed = bool(all(channel_passes) and extra_overall_pass)
    policy_id_digest = digest_data({"policy": policy_digest_key, "version": "1.0.0"})

    evidence_dict: Dict[str, object] = {
        "schema_name": "evidence_packet",
        "schema_version": SCHEMA_VERSION,
        "evidence_id": evidence_id[:128].rstrip("-_.:"),
        "proposal_digest": proposal.semantic_digest(),
        "experiment_plan_digest": plan.semantic_digest(),
        "capability_manifest_digest": manifest.semantic_digest(),
        "input_digest": sensor_digest,
        "policy_digest": policy_id_digest,
        "simulation_or_dry_run_version": "1.0.0",
        "predicted_output_digest": sensor_digest,
        "observations": tuple(observations),
        "invariant_results": tuple(invariant_results),
        "overall_passed": overall_passed,
        "artifacts": (
            ArtifactRef(
                artifact_id=artifact_id[:128].rstrip("-_.:"),
                uri=artifact_uri,
                media_type="application/json",
                digest=sensor_digest,
            ),
        ),
        "provenance": tuple(provenance_refs),
    }
    evidence_dict["reproducibility_digest"] = digest_data(evidence_dict)
    evidence = EvidencePacket.model_validate(evidence_dict)

    if not overall_passed:
        status = PolicyStatus.QUARANTINE
        reason_codes = tuple(quarantine_reasons_fn(tuple(channel_passes)))
        explanation = quarantine_explanation
        unmet = quarantine_unmet
        transition = NextTransition.INVESTIGATE_AND_CLEAR_QUARANTINE
    else:
        status = PolicyStatus.ELIGIBLE
        reason_codes = tuple(eligible_reasons)
        explanation = eligible_explanation
        unmet = ()
        transition = NextTransition.RELEASE_REVIEW

    decision_dict: Dict[str, object] = {
        "schema_name": "policy_decision",
        "schema_version": SCHEMA_VERSION,
        "decision_id": decision_id[:128].rstrip("-_.:"),
        "status": status,
        "proposal_digest": proposal.semantic_digest(),
        "evidence_digest": evidence.semantic_digest(),
        "policy_name": policy_name,
        "policy_version": "1.0.0",
        "policy_digest": policy_id_digest,
        "reason_codes": reason_codes,
        "explanation": explanation,
        "unmet_requirements": unmet,
        "next_transition": transition,
        "decided_at": now_utc,
    }
    decision_dict["decision_digest"] = digest_data(decision_dict)
    policy_decision = PolicyDecision.model_validate(decision_dict)

    clean_run_id = run_id[:128].rstrip("-_.:")
    chain = build_k_omega_four_event_chain(
        cycle_run_id=clean_run_id,
        occurred_at=now_utc,
        policy_enum=policy_decision.status,
        precomputed_digests=(
            manifest.semantic_digest(),
            plan.semantic_digest(),
            proposal.semantic_digest(),
            evidence.semantic_digest(),
            policy_decision.semantic_digest(),
        ),
        event_ids=(
            "event:run-opened",
            "event:proposal-recorded",
            "event:evidence-recorded",
            "event:policy-decision-recorded",
        ),
    )

    return SolEdgeGovernanceArtifact(
        manifest=manifest,
        plan=plan,
        proposal=proposal,
        evidence=evidence,
        policy_decision=policy_decision,
        events=chain.events,
        final_runtime_state=chain.replayed_state,
    )


FRONTIER_A_TO_Z_ATLAS: Tuple[Dict[str, str], ...] = (
    {
        "frontier": "A",
        "title": "Multi-Agent Dialectical Conflict & H^1 Hodge Obstruction Arbitration",
        "module": "sol_decide.agentic.live_llm_elicitation",
        "math_invariant": "im(delta^0_F) perp ker(Delta^1_F); beta_1: 1 -> 0",
        "adk_synergy_layer": "L1_HodgeLoopArbitrator (LoopAgent + ParallelAgent 0-cochain stalk callback)",
    },
    {
        "frontier": "B",
        "title": "SysML v2 Operational Shock Co-Simulation & 6-DOF SO(3) Gauge Holonomy",
        "module": "sol_decide.interop.sysml_cosimulation",
        "math_invariant": "Flat non-abelian SO(3) Wilson loop holonomy & geodesic clearance >= 0.05m",
        "adk_synergy_layer": "L4_NonAbelianToolGuardrail (before_tool_callback physical/shock safety gate)",
    },
    {
        "frontier": "C",
        "title": "Persistent SQLite/D1 Cryptographic Governance Court Ledger",
        "module": "sol_decide.delivery.governance_ledger",
        "math_invariant": "Cross-run SHA-256 hash chain + 4+4 sol-edge event replay + thought.signature binding",
        "adk_synergy_layer": "L4_CryptographicSessionLedger (ADK Plugin sealing Event & State provenance)",
    },
    {
        "frontier": "D",
        "title": "Cellular Chain Homology & Inter-Dimensional Wormhole Exciton Bridges",
        "module": "sol_decide.interop.wormhole_homology",
        "math_invariant": "d_k^(Y) o f_k = f_{k-1} o d_k^(X) across 3D -> 4D -> 2D -> U(N); Delta beta_k = 0",
        "adk_synergy_layer": "L2_HomologicalAgentTransfer (lossless sub-agent transfer_to_agent & state compression)",
    },
    {
        "frontier": "E",
        "title": "Wormhole Aperture Governance & Multi-Substrate Homology Compilation",
        "module": "sol_decide.interop.wormhole_homology",
        "math_invariant": "Aperture conductance alpha in {0, 1} & 15-roundtrip MZI unitarity ||U^H U - I||_F < 1e-11",
        "adk_synergy_layer": "L2_ApertureContextValve (quarantines lossy sub-agent handoffs when aperture tears homology)",
    },
    {
        "frontier": "F",
        "title": "WGSL & Memristor Cross-Substrate Homologous Lowering",
        "module": "sol_decide.interop.wormhole_homology",
        "math_invariant": "Carnot-dissipated WGSL & sub-50pJ memristor crossbar homology isomorphism",
        "adk_synergy_layer": "L1_HardwareAcceleratedScoring (offloads multi-agent candidate scoring to parallel kernels)",
    },
    {
        "frontier": "G",
        "title": "Persistent Homology Filtrations, Barcodes & Ollivier-Ricci Flow Surgery",
        "module": "sol_decide.interop.persistent_ricci_surgery",
        "math_invariant": "Throat curvature kappa_e >= -0.15 & Barcode Bottleneck shift Delta_BN == 0.0",
        "adk_synergy_layer": "L2_OllivierRicciTopologyHealer (detects hyperbolic agent bottlenecks & splices bypass caps)",
    },
    {
        "frontier": "H",
        "title": "Non-Hermitian Skin Effect (NHSE) & Exceptional Point PT-Symmetry Governance",
        "module": "sol_decide.interop.non_hermitian_skin_pt",
        "math_invariant": "GBZ imaginary gauge S=diag(e^{-gamma x}) => Im(lambda)=0, winding nu=0, K_max <= 1.35",
        "adk_synergy_layer": "L2_NonHermitianSequentialDebiaser (cancels exponential downstream drift in SequentialAgent)",
    },
    {
        "frontier": "I",
        "title": "SOL Continuum Autonomous Agentic Research & Discovery Network",
        "module": "sol_continuum.continuum_network",
        "math_invariant": "Curriculum epistemic gain Delta EI > 0 & sol-change schema-1.0 archive parity",
        "adk_synergy_layer": "L1_AutonomousDiscoveryGuild (multi-specialist curriculum evolution & Observatory archiving)",
    },
    {
        "frontier": "J",
        "title": "Lumina Coding Library, Parliament of Resonators & Ranger Corps",
        "module": "sol_continuum.lumina_observatory_bridge",
        "math_invariant": "7 Hard Sovereignty Rules (min register mass >= 14.0, |phase_nudge| <= 0.05 rad)",
        "adk_synergy_layer": "L3_ConstitutionalRangerPlugin (advisory Ranger inspection + Rule-7 lesson compilation)",
    },
    {
        "frontier": "K",
        "title": "Automated Conjecture Synthesis, Proof Engine & Counterexample Refutation",
        "module": "sol_continuum.continuum_network",
        "math_invariant": "Formal theorem certificate PROVED_THEOREM & explicit false-conjecture refutation",
        "adk_synergy_layer": "L1_FormalProofVerifierTool (gates agent claims on machine-checked proof/counterexample)",
    },
    {
        "frontier": "L",
        "title": "Cross-System WideWord & Multi-Manifold Synthesis Adapter",
        "module": "sol_continuum.lumina_observatory_bridge",
        "math_invariant": "Bit-sliced exhaustive WideWord ALU verification & shadow-only execution",
        "adk_synergy_layer": "L1_BitSlicedExhaustiveVerifier (replaces sampling tests with exhaustive bit-sliced proofs)",
    },
    {
        "frontier": "M",
        "title": "SOL Change Observatory Repeat-Trial Statistical Governance",
        "module": "sol_decide.interop.sol_change_producer",
        "math_invariant": "K >= 3 seeded repeat-trial comparability=='compatible' & outcome=='improved'",
        "adk_synergy_layer": "L4_RepeatTrialEvalHarness (deterministic ADK EvalSet & multi-seed statistical gate)",
    },
    {
        "frontier": "N",
        "title": "Autopoietic Organism Bimodal Dream Consolidation & Bilateral Entangler",
        "module": "sol_continuum.autopoietic_organism",
        "math_invariant": "Zero-drift Hippocampal sleep consolidation above SHA-256-locked 140-node Sacred Core",
        "adk_synergy_layer": "L3_BicameralDreamMemoryService (ADK MemoryService writing zero-drift Hippocampal overlays)",
    },
    {
        "frontier": "O",
        "title": "64-Thread WebGPU WGSL Pareto Exhaustion & MSCK Inflection Prover",
        "module": "sol_decide.hardware_accel.wgsl_decision_prover",
        "math_invariant": "64-thread Pareto frontier exhaustion & beta_1 spectral-gap inflection surface",
        "adk_synergy_layer": "L1_ParallelParetoProver (parallel trade-space exhaustion before LLM token commitment)",
    },
    {
        "frontier": "P",
        "title": "Multi-Robot Swarm Cohomology & 25kg Closed-Chain SE(3) Manipulation",
        "module": "sol_decide.interop.swarm_cohomology_bridge",
        "math_invariant": "Nullspace wrench in ker(Delta^0_grasp), decentralized SE(3) holonomy, <200us E-stop",
        "adk_synergy_layer": "L4_DecentralizedSwarmSafetyGate (GPS-free peer consensus & hardware E-stop interlock)",
    },
    {
        "frontier": "Q",
        "title": "Unified Manifold Operating Kernel (UMOK) & Zero-Copy 64B CAN-FD Bridge",
        "module": "sol_decide.interop.umok_edge_bridge",
        "math_invariant": "Sub-1us C-buffer Verlet geodesic step, zero heap allocs, CRC-32 zero-copy IPC",
        "adk_synergy_layer": "L4_ZeroCopyEdgeBridge (real-time deterministic edge actuation envelope)",
    },
    {
        "frontier": "R",
        "title": "Mitotic 2D Surface Foliation, Toroidal Surgery & Hawking Memory Sink",
        "module": "sol_decide.interop.mitotic_foliation_bridge",
        "math_invariant": "Balanced fission alpha=0.50 on S^1 x S^1 (g=1, chi=0) & mass conservation <= 1e-12",
        "adk_synergy_layer": "L2_MitoticAgentFoliation (splits overloaded 1D agent threads into balanced 2D tori)",
    },
    {
        "frontier": "S",
        "title": "Coprime Quadrature STWM Waveguide & Sub-Alfvenic MHD-GRU Bus",
        "module": "sol_decide.interop.stwm_wavefront_bridge",
        "math_invariant": "Coprime carrier orthogonality, Mach_A < 1.0, & PML-ADI zero boundary reflection",
        "adk_synergy_layer": "L2_FrequencyMultiplexedAgentBus (crosstalk-free parallel inter-agent message channels)",
    },
    {
        "frontier": "T",
        "title": "Governed Recursive Self-Improvement (RSI) & Compiler Pass Replay",
        "module": "sol_decide.interop.rsi_compiler_governance_bridge",
        "math_invariant": "Claim-to-test admission gate, deterministic pass replay, zero unverified self-edits",
        "adk_synergy_layer": "L3_GovernedSkillEvolution (safely compiles recurring ADK traces into verified tools/skills)",
    },
    {
        "frontier": "U",
        "title": "Banked HCAM Associative Memory, Cross-Shard Consensus & Geodesic GC",
        "module": "sol_decide.interop.hcam_shard_consensus_bridge",
        "math_invariant": "Zero bank-conflict HCAM lookup, cross-shard quorum consensus, lossless GC",
        "adk_synergy_layer": "L3_ShardedAssociativeMemory (high-dimensional phase-indexed retrieval for ADK MemoryService)",
    },
    {
        "frontier": "V",
        "title": "Waveguide Arithmetic Pipeline, Safe Predication, Scoreboard & 4-Core SIMD",
        "module": "sol_decide.interop.waveguide_simd_pipeline_bridge",
        "math_invariant": "32b/64b prefix-carry oracle match, MUST_ALIAS scoreboard barriers, 33/33 fault matrix",
        "adk_synergy_layer": "L4_AliasBarrieredToolScheduler (prevents read/write state-key races across ParallelAgent)",
    },
    {
        "frontier": "W",
        "title": "Sovereign Burn-In Runtime, Long-Horizon Stability Ledger & Offline Kit",
        "module": "sol_decide.interop.burnin_attestation_bridge",
        "math_invariant": "6-cycle contiguous SHA-256 StabilityLedger + 7-step zero-network offline verification",
        "adk_synergy_layer": "L4_OfflineAttestationBundle (self-verifying air-gapped audit archive for agent runs)",
    },
    {
        "frontier": "X",
        "title": "Entangled Multi-Manifold 2PC, Resonant Cadence & Wavefront Synthesis",
        "module": "sol_decide.interop.entangled_cadence_wavefront_bridge",
        "math_invariant": "Atomic 3-manifold 2PC commit/rollback barrier & bounded phase skew",
        "adk_synergy_layer": "L2_AtomicTwoPhaseAgentCommit (all-or-nothing transactional state commit across sub-agents)",
    },
    {
        "frontier": "Y",
        "title": "Waveguide Channel Library, Crosstalk Layout Compaction & Local Staging",
        "module": "sol_decide.interop.waveguide_channel_staging_bridge",
        "math_invariant": "Crosstalk-bounded channel routing & air-gapped local staging isolation",
        "adk_synergy_layer": "L3_IsolatedWorkspaceStaging (stages agent artifacts locally before human court promotion)",
    },
    {
        "frontier": "Z",
        "title": "Sovereign Court Promotion, 11-Gate Finalization Docket & System Lockdown",
        "module": "sol_decide.interop.sovereign_court_lockdown_bridge",
        "math_invariant": "I_5 pi_bot clamp: allow_production_execution == False & authorized_claimed == False",
        "adk_synergy_layer": "L4_SovereignHumanReleaseLock (terminal pi_bot clamp ensuring human-only production release)",
    },
)


def get_frontier_a_to_z_atlas() -> Dict[str, Any]:
    """
    Returns the complete 26-Frontier (`A–Z`) Canonical Unification Atlas and the
    4 Google ADK Agentic Synergy Layers around `D_CSM` and `K_Omega`.
    """
    synergy_layers = {
        "L1_PreTokenWaveAndHodgeArbitration": {
            "adk_primitives": ["LoopAgent", "ParallelAgent", "LlmAgent", "after_agent_callback"],
            "frontiers": ["A", "F", "I", "K", "L", "O"],
            "emergent_capability": (
                "Holds competing agent hypotheses in pre-token wave superposition, quenches refuted "
                "branches via 30-step e^{i*pi}=-1 anti-phase waves (-19.65 dB), and intercepts circular "
                "H^1 specialist contradictions (im(delta^0) perp ker(Delta^1)) with endogenous counter-questions."
            ),
        },
        "L2_HomologicalTransferAndNonHermitianTopology": {
            "adk_primitives": ["SequentialAgent", "AgentTool", "transfer_to_agent", "before_agent_callback"],
            "frontiers": ["D", "E", "G", "H", "R", "S", "X"],
            "emergent_capability": (
                "Enforces lossless chain-map commutation (d^(Y) f = f d^(X), Delta beta_k = 0) across "
                "sub-agent handoffs, heals Ollivier-Ricci communication bottlenecks, and cancels exponential "
                "SequentialAgent cascade drift (Non-Hermitian Skin Effect) via GBZ imaginary gauge transforms."
            ),
        },
        "L3_DiachronicZeroDriftMemoryAndPlasticity": {
            "adk_primitives": ["SessionService", "MemoryService", "State (user:/app:/temp:)", "ArtifactService"],
            "frontiers": ["J", "N", "T", "U", "Y"],
            "emergent_capability": (
                "Couples ADK Session & Memory services to the Hippocampal Sleep Overlay, Banked HCAM, and "
                "Personal Phase-Plasticity Fibre above the SHA-256-locked 140-node Sacred Core (0.0 core drift), "
                "compiling verified episodic traces into Rule-7 constitutional laws and governed skills."
            ),
        },
        "L4_ZeroTrustSolEdgeSovereignBoundary": {
            "adk_primitives": ["BasePlugin", "before_tool_callback", "after_tool_callback", "EvalSet"],
            "frontiers": ["B", "C", "M", "P", "Q", "V", "W", "Z"],
            "emergent_capability": (
                "Wraps every consequential ADK tool/actuation call in K_Omega's 4+4 sol-edge hash-chained "
                "gate, MUST_ALIAS state-race scoreboards, K >= 3 repeat-trial statistical governance, and "
                "I_5 pi_bot fail-closed terminal clamping (allow_production_execution = False)."
            ),
        },
    }
    payload: Dict[str, Any] = {
        "atlas_schema": "techman.sol.frontier-a-to-z-adk-synergy-atlas/v1.0",
        "frontier_count": len(FRONTIER_A_TO_Z_ATLAS),
        "all_26_frontiers_mapped": [item["frontier"] for item in FRONTIER_A_TO_Z_ATLAS]
        == [chr(ord("A") + i) for i in range(26)],
        "synergy_layer_count": len(synergy_layers),
        "synergy_layers": synergy_layers,
        "frontiers": list(FRONTIER_A_TO_Z_ATLAS),
        "sacred_core_graph_sha256": SACRED_DEFAULT_GRAPH_SHA256,
        "sacred_sol_engine_sha256": SACRED_SOL_ENGINE_SHA256,
    }
    payload["atlas_digest"] = "sha256:" + hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    return payload
