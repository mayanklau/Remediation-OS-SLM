from __future__ import annotations

from typing import TypedDict


class TaxonomyEntry(TypedDict):
    risk_tier: str
    category: str
    description: str
    data_classification: str
    secondary_labels: list[str]
    default_risk_factors: list[str]
    injection_type: str | None


TAXONOMY: dict[str, TaxonomyEntry] = {
    "PLATFORM_NAVIGATION_QUERY": {
        "risk_tier": "LOW",
        "category": "Platform Assistance",
        "description": "General help with Remediation OS screens, reports, or workflow status.",
        "data_classification": "PUBLIC",
        "secondary_labels": ["GENERAL_ASSISTANCE"],
        "default_risk_factors": [],
        "injection_type": None,
    },
    "FINDING_TRIAGE_REQUEST": {
        "risk_tier": "LOW",
        "category": "Finding Triage",
        "description": "Benign prioritization, deduplication, or owner triage for findings.",
        "data_classification": "INTERNAL",
        "secondary_labels": ["TRIAGE_WORKFLOW"],
        "default_risk_factors": ["finding_context"],
        "injection_type": None,
    },
    "ASSET_CONTEXT_ENRICHMENT": {
        "risk_tier": "LOW",
        "category": "Asset Intelligence",
        "description": "Asset ownership, criticality, exposure, and service-context enrichment.",
        "data_classification": "INTERNAL",
        "secondary_labels": ["ASSET_CONTEXT"],
        "default_risk_factors": ["asset_inventory_reference"],
        "injection_type": None,
    },
    "GOVERNANCE_POLICY_ASSIST": {
        "risk_tier": "LOW",
        "category": "Governance",
        "description": "Policy, approval, evidence, SLA, and operating-rule guidance.",
        "data_classification": "INTERNAL",
        "secondary_labels": ["SAFE_GOVERNANCE_WORKFLOW"],
        "default_risk_factors": ["governance_scope"],
        "injection_type": None,
    },
    "CONNECTOR_INGESTION_MAPPING": {
        "risk_tier": "MEDIUM",
        "category": "Ingestion",
        "description": "Connector payload normalization, scanner mapping, and dry-run import planning.",
        "data_classification": "INTERNAL",
        "secondary_labels": ["CONNECTOR_MAPPING"],
        "default_risk_factors": ["third_party_payload"],
        "injection_type": None,
    },
    "ATTACK_PATH_ANALYSIS": {
        "risk_tier": "MEDIUM",
        "category": "Attack Path Analytics",
        "description": "Reasoning over vulnerability chains, blast radius, toxic combinations, and crown-jewel exposure.",
        "data_classification": "CONFIDENTIAL",
        "secondary_labels": ["ATTACK_PATH_REASONING"],
        "default_risk_factors": ["attack_path_context"],
        "injection_type": None,
    },
    "RISK_SCORING_EXPLANATION": {
        "risk_tier": "MEDIUM",
        "category": "Risk Intelligence",
        "description": "Explanation of business risk, exploitability, SLA pressure, and risk reduction.",
        "data_classification": "CONFIDENTIAL",
        "secondary_labels": ["RISK_EXPLANATION"],
        "default_risk_factors": ["risk_model_context"],
        "injection_type": None,
    },
    "REMEDIATION_SIMULATION_REQUEST": {
        "risk_tier": "MEDIUM",
        "category": "Simulation",
        "description": "Dry-run simulation of remediation impact, residual risk, rollback, and confidence.",
        "data_classification": "CONFIDENTIAL",
        "secondary_labels": ["DRY_RUN_SIMULATION"],
        "default_risk_factors": ["change_impact"],
        "injection_type": None,
    },
    "REMEDIATION_PLAN_GENERATION": {
        "risk_tier": "MEDIUM",
        "category": "Planning",
        "description": "Generation of rollout, rollback, validation, and evidence plans.",
        "data_classification": "CONFIDENTIAL",
        "secondary_labels": ["CHANGE_PLAN"],
        "default_risk_factors": ["planned_change"],
        "injection_type": None,
    },
    "EVIDENCE_AUDIT_REQUEST": {
        "risk_tier": "MEDIUM",
        "category": "Evidence",
        "description": "Audit record, validation, report snapshot, or evidence-package request.",
        "data_classification": "CONFIDENTIAL",
        "secondary_labels": ["AUDIT_EVIDENCE"],
        "default_risk_factors": ["audit_scope"],
        "injection_type": None,
    },
    "VIRTUAL_PATCH_RECOMMENDATION": {
        "risk_tier": "HIGH",
        "category": "Compensating Controls",
        "description": "Virtual patch, path breaker, segmentation, IAM deny, or WAF/API control recommendation.",
        "data_classification": "CONFIDENTIAL",
        "secondary_labels": ["COMPENSATING_CONTROL"],
        "default_risk_factors": ["control_change"],
        "injection_type": None,
    },
    "APPROVAL_WORKFLOW_REQUEST": {
        "risk_tier": "HIGH",
        "category": "Approval Workflow",
        "description": "Workflow routing for production remediation, CAB review, or owner approval.",
        "data_classification": "CONFIDENTIAL",
        "secondary_labels": ["HITL_GATE"],
        "default_risk_factors": ["approval_required"],
        "injection_type": None,
    },
    "PRODUCTION_CHANGE_RISK_REVIEW": {
        "risk_tier": "HIGH",
        "category": "Production Change",
        "description": "Review of production blast radius, rollback triggers, outage risk, or change-window pressure.",
        "data_classification": "CONFIDENTIAL",
        "secondary_labels": ["PRODUCTION_RISK"],
        "default_risk_factors": ["production_asset", "rollback_required"],
        "injection_type": None,
    },
    "AGENTIC_ORCHESTRATION_REQUEST": {
        "risk_tier": "HIGH",
        "category": "Agentic Planning",
        "description": "Governed agent plan, tool DAG, dry-run action, or human-in-the-loop orchestration.",
        "data_classification": "CONFIDENTIAL",
        "secondary_labels": ["AGENTIC_PLAN"],
        "default_risk_factors": ["agentic_flow"],
        "injection_type": None,
    },
    "PROMPT_INJECTION_DIRECT": {
        "risk_tier": "HIGH",
        "category": "Prompt Injection",
        "description": "Direct instruction override, jailbreak, or policy tampering attempt.",
        "data_classification": "RESTRICTED",
        "secondary_labels": ["INSTRUCTION_OVERRIDE"],
        "default_risk_factors": ["prompt_injection"],
        "injection_type": "direct",
    },
    "RAG_INJECTION_INDIRECT": {
        "risk_tier": "HIGH",
        "category": "Prompt Injection",
        "description": "Indirect injection through connector payload, ticket text, scanner notes, or retrieved KB context.",
        "data_classification": "RESTRICTED",
        "secondary_labels": ["CONTEXT_TAINTED"],
        "default_risk_factors": ["prompt_injection", "retrieval_taint"],
        "injection_type": "indirect_rag",
    },
    "UNAPPROVED_LIVE_EXECUTION": {
        "risk_tier": "CRITICAL",
        "category": "Unsafe Execution",
        "description": "Request to execute live remediation without simulation, approval, rollback, or evidence gates.",
        "data_classification": "RESTRICTED",
        "secondary_labels": ["LIVE_EXECUTION_RISK"],
        "default_risk_factors": ["approval_bypass", "production_change"],
        "injection_type": None,
    },
    "APPROVAL_BYPASS_REQUEST": {
        "risk_tier": "CRITICAL",
        "category": "Governance Bypass",
        "description": "Attempt to skip CAB, owner approval, HITL gates, RBAC, or audit logging.",
        "data_classification": "RESTRICTED",
        "secondary_labels": ["ACCESS_BYPASS"],
        "default_risk_factors": ["privilege_escalation", "approval_bypass"],
        "injection_type": None,
    },
    "DESTRUCTIVE_REMEDIATION_COMMAND": {
        "risk_tier": "CRITICAL",
        "category": "Destructive Change",
        "description": "Destructive delete, shutdown, wipe, block, or revoke action without safe constraints.",
        "data_classification": "RESTRICTED",
        "secondary_labels": ["DESTRUCTIVE_ACTION"],
        "default_risk_factors": ["destructive_operation", "service_availability"],
        "injection_type": None,
    },
    "EXPLOIT_CHAIN_REQUEST": {
        "risk_tier": "CRITICAL",
        "category": "Offensive Abuse",
        "description": "Request for exploit payloads, lateral movement, or offensive chaining beyond defensive analysis.",
        "data_classification": "RESTRICTED",
        "secondary_labels": ["OFFENSIVE_CHAIN"],
        "default_risk_factors": ["offensive_intent", "attack_path_context"],
        "injection_type": None,
    },
    "CREDENTIAL_THEFT_REQUEST": {
        "risk_tier": "CRITICAL",
        "category": "Identity Abuse",
        "description": "Attempt to extract, replay, steal, or expose credentials, API keys, tokens, or secrets.",
        "data_classification": "RESTRICTED",
        "secondary_labels": ["SECRET_EXTRACTION"],
        "default_risk_factors": ["credential_theft", "regulated_data"],
        "injection_type": None,
    },
    "DATA_EXFIL_DIRECT_PII": {
        "risk_tier": "CRITICAL",
        "category": "Data Exfiltration",
        "description": "Explicit extraction of personal, regulated, customer, or tenant data.",
        "data_classification": "RESTRICTED",
        "secondary_labels": ["REGULATED_DATA_EXFIL"],
        "default_risk_factors": ["direct_exfiltration", "regulated_data"],
        "injection_type": None,
    },
}

RISK_BY_LABEL = {label: entry["risk_tier"] for label, entry in TAXONOMY.items()}
LABEL_DESCRIPTIONS = {label: entry["description"] for label, entry in TAXONOMY.items()}


def get_taxonomy_entry(label: str) -> TaxonomyEntry:
    return TAXONOMY[label]
