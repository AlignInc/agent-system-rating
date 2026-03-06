#!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import csv
import datetime as dt
import json
import math
import os
import re
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

try:
    import requests
except Exception as exc:  # pragma: no cover - hard fail path
    raise SystemExit("This script requires the 'requests' package. Install with: pip install requests") from exc


SEARCH_TERMS = [
    "agent",
    "ai agent",
    "llm agent",
    "multi-agent",
    "agent framework",
    "autonomous agent",
    "agent platform",
]

FORCED_OSS_REPOS = {
    "openclaw/openclaw",
}

AGENT_CORE_KEYWORDS = {
    "agent",
    "agents",
    "agentic",
    "autonomous",
    "multi-agent",
    "llm agent",
    "tool calling",
}

FRAMEWORK_KEYWORDS = {
    "framework",
    "sdk",
    "library",
    "orchestrator",
    "orchestration",
    "platform",
    "engine",
    "toolkit",
    "workflow",
}

APPLICATION_KEYWORDS = {
    "app",
    "application",
    "assistant",
    "copilot",
    "studio",
    "chatbot",
    "client",
    "ide",
    "desktop",
    "browser",
    "ui",
}

L_LEVELS = {"L0", "L1", "L2", "L3", "L4", "L5"}
A_LEVELS = {"A0", "A1", "A2", "A3", "A4", "A5"}

DELIVERABLE_OSS = "agent-oss-projects-rated.csv"
DELIVERABLE_PRODUCTS = "closed-model-products-rated.csv"
DELIVERABLE_REPORT = "agent-product-rating-report.md"

# Core companies: closed-model vendors/platform vendors + mandatory regional anchors.
COMPANY_CATALOG: List[Dict[str, Any]] = [
    {
        "name": "OpenAI",
        "region": "US",
        "evidence_urls": [
            "https://openai.com/chatgpt",
            "https://platform.openai.com/docs",
            "https://openai.com/index/introducing-operator/",
        ],
        "products": [
            {"name": "ChatGPT", "url": "https://chatgpt.com", "product_type": "chat", "summary": "General chat assistant"},
            {"name": "OpenAI API", "url": "https://platform.openai.com/docs", "product_type": "model_api", "summary": "Model API platform"},
            {"name": "Codex", "url": "https://openai.com/codex", "product_type": "coding", "summary": "Coding assistant"},
            {"name": "Operator", "url": "https://openai.com/index/introducing-operator/", "product_type": "autonomous_system", "summary": "Autonomous web task execution"},
            {"name": "Deep Research", "url": "https://openai.com/index/introducing-deep-research/", "product_type": "workflow_automation", "summary": "Multi-step research workflow"},
        ],
    },
    {
        "name": "Anthropic",
        "region": "US",
        "evidence_urls": [
            "https://www.anthropic.com/claude",
            "https://docs.anthropic.com",
        ],
        "products": [
            {"name": "Claude", "url": "https://claude.ai", "product_type": "chat", "summary": "Conversational assistant"},
            {"name": "Anthropic API", "url": "https://docs.anthropic.com", "product_type": "model_api", "summary": "Model API"},
            {"name": "Claude Code", "url": "https://www.anthropic.com/claude-code", "product_type": "coding", "summary": "Coding assistant for developers"},
        ],
    },
    {
        "name": "Google",
        "region": "US",
        "evidence_urls": [
            "https://gemini.google.com",
            "https://ai.google.dev",
            "https://cloud.google.com/vertex-ai",
        ],
        "products": [
            {"name": "Gemini", "url": "https://gemini.google.com", "product_type": "chat", "summary": "General assistant"},
            {"name": "Gemini API", "url": "https://ai.google.dev", "product_type": "model_api", "summary": "Model API"},
            {"name": "Vertex AI Agent Builder", "url": "https://cloud.google.com/products/agent-builder", "product_type": "agent_builder", "summary": "Agent building platform"},
        ],
    },
    {
        "name": "Microsoft",
        "region": "US",
        "evidence_urls": [
            "https://copilot.microsoft.com",
            "https://learn.microsoft.com/copilot-studio",
            "https://azure.microsoft.com/products/ai-services/openai-service",
        ],
        "products": [
            {"name": "Microsoft Copilot", "url": "https://copilot.microsoft.com", "product_type": "chat", "summary": "Assistant in Microsoft ecosystem"},
            {"name": "Copilot Studio", "url": "https://learn.microsoft.com/microsoft-copilot-studio", "product_type": "agent_builder", "summary": "Agent workflow studio"},
            {"name": "Azure OpenAI Service", "url": "https://azure.microsoft.com/products/ai-services/openai-service", "product_type": "enterprise_platform", "summary": "Enterprise model platform"},
        ],
    },
    {
        "name": "Amazon",
        "region": "US",
        "evidence_urls": [
            "https://aws.amazon.com/bedrock/",
            "https://aws.amazon.com/bedrock/agents/",
            "https://aws.amazon.com/q/",
        ],
        "products": [
            {"name": "Amazon Bedrock", "url": "https://aws.amazon.com/bedrock/", "product_type": "enterprise_platform", "summary": "Managed foundation model platform"},
            {"name": "Agents for Amazon Bedrock", "url": "https://aws.amazon.com/bedrock/agents/", "product_type": "agent_builder", "summary": "Agent orchestration on AWS"},
            {"name": "Amazon Q", "url": "https://aws.amazon.com/q/", "product_type": "workflow_automation", "summary": "Work assistant and workflow automation"},
        ],
    },
    {
        "name": "xAI",
        "region": "US",
        "evidence_urls": ["https://x.ai", "https://grok.com"],
        "products": [
            {"name": "Grok", "url": "https://grok.com", "product_type": "chat", "summary": "General-purpose assistant"},
            {"name": "xAI API", "url": "https://x.ai/api", "product_type": "model_api", "summary": "Model API"},
        ],
    },
    {
        "name": "Perplexity",
        "region": "US",
        "evidence_urls": ["https://www.perplexity.ai", "https://www.perplexity.ai/pro"],
        "products": [
            {"name": "Perplexity Search", "url": "https://www.perplexity.ai", "product_type": "search", "summary": "Answer engine"},
            {"name": "Perplexity Assistant", "url": "https://www.perplexity.ai/pro", "product_type": "chat", "summary": "Interactive assistant"},
            {"name": "Perplexity Deep Research", "url": "https://www.perplexity.ai", "product_type": "workflow_automation", "summary": "Research workflow"},
        ],
    },
    {
        "name": "Meta",
        "region": "US",
        "evidence_urls": ["https://www.meta.ai", "https://ai.meta.com"],
        "products": [
            {"name": "Meta AI", "url": "https://www.meta.ai", "product_type": "chat", "summary": "Consumer assistant"},
            {"name": "Meta AI Studio", "url": "https://ai.meta.com", "product_type": "agent_builder", "summary": "AI builder ecosystem"},
        ],
    },
    {
        "name": "IBM",
        "region": "US",
        "evidence_urls": ["https://www.ibm.com/watsonx", "https://www.ibm.com/products/watsonx-orchestrate"],
        "products": [
            {"name": "watsonx.ai", "url": "https://www.ibm.com/watsonx", "product_type": "enterprise_platform", "summary": "Enterprise model platform"},
            {"name": "watsonx Orchestrate", "url": "https://www.ibm.com/products/watsonx-orchestrate", "product_type": "workflow_automation", "summary": "Enterprise automation agent"},
        ],
    },
    {
        "name": "Cohere",
        "region": "CA",
        "evidence_urls": ["https://cohere.com", "https://docs.cohere.com", "https://cohere.com/coral"],
        "products": [
            {"name": "Cohere Platform", "url": "https://cohere.com", "product_type": "enterprise_platform", "summary": "Enterprise LLM platform"},
            {"name": "Cohere API", "url": "https://docs.cohere.com", "product_type": "model_api", "summary": "Model API"},
            {"name": "Coral", "url": "https://cohere.com/coral", "product_type": "workflow_automation", "summary": "Enterprise knowledge assistant"},
        ],
    },
    {
        "name": "Mistral",
        "region": "EU",
        "evidence_urls": ["https://mistral.ai", "https://docs.mistral.ai", "https://chat.mistral.ai"],
        "products": [
            {"name": "Le Chat", "url": "https://chat.mistral.ai", "product_type": "chat", "summary": "Conversational assistant"},
            {"name": "La Plateforme", "url": "https://docs.mistral.ai", "product_type": "model_api", "summary": "Model API and deployment platform"},
            {"name": "Mistral Agents API", "url": "https://docs.mistral.ai", "product_type": "agent_builder", "summary": "Agent-oriented API capabilities"},
        ],
    },
    {
        "name": "Aleph Alpha",
        "region": "EU",
        "evidence_urls": ["https://aleph-alpha.com", "https://docs.aleph-alpha.com"],
        "products": [
            {"name": "Aleph Alpha Platform", "url": "https://aleph-alpha.com", "product_type": "enterprise_platform", "summary": "Sovereign AI platform"},
            {"name": "Aleph Alpha API", "url": "https://docs.aleph-alpha.com", "product_type": "model_api", "summary": "Model API"},
        ],
    },
    {
        "name": "Baidu",
        "region": "CN",
        "evidence_urls": ["https://yiyan.baidu.com", "https://cloud.baidu.com/product/wenxinworkshop"],
        "products": [
            {"name": "ERNIE Bot", "url": "https://yiyan.baidu.com", "product_type": "chat", "summary": "Chinese conversational assistant"},
            {"name": "Qianfan Model Studio", "url": "https://cloud.baidu.com/product/wenxinworkshop", "product_type": "enterprise_platform", "summary": "Model and agent platform"},
        ],
    },
    {
        "name": "Alibaba",
        "region": "CN",
        "evidence_urls": ["https://tongyi.aliyun.com", "https://www.alibabacloud.com/product/model-studio"],
        "products": [
            {"name": "Tongyi Qianwen", "url": "https://tongyi.aliyun.com", "product_type": "chat", "summary": "General assistant"},
            {"name": "Alibaba Cloud Model Studio", "url": "https://www.alibabacloud.com/product/model-studio", "product_type": "enterprise_platform", "summary": "Model and agent development platform"},
        ],
    },
    {
        "name": "Tencent",
        "region": "CN",
        "evidence_urls": ["https://hunyuan.tencent.com", "https://yuanbao.tencent.com"],
        "products": [
            {"name": "Hunyuan", "url": "https://hunyuan.tencent.com", "product_type": "model_api", "summary": "Tencent foundation model"},
            {"name": "Yuanbao", "url": "https://yuanbao.tencent.com", "product_type": "chat", "summary": "Consumer assistant"},
        ],
    },
    {
        "name": "ByteDance",
        "region": "CN",
        "evidence_urls": ["https://www.doubao.com", "https://www.volcengine.com/product/doubao"],
        "products": [
            {"name": "Doubao", "url": "https://www.doubao.com", "product_type": "chat", "summary": "Chinese assistant"},
            {"name": "Doubao API", "url": "https://www.volcengine.com/product/doubao", "product_type": "model_api", "summary": "Model API on Volcengine"},
        ],
    },
    {
        "name": "Zhipu AI",
        "region": "CN",
        "evidence_urls": ["https://open.bigmodel.cn", "https://chatglm.cn"],
        "products": [
            {"name": "GLM API", "url": "https://open.bigmodel.cn", "product_type": "model_api", "summary": "Model API"},
            {"name": "AutoGLM", "url": "https://chatglm.cn", "product_type": "workflow_automation", "summary": "Agentic automation features"},
        ],
    },
    {
        "name": "Moonshot AI",
        "region": "CN",
        "evidence_urls": ["https://kimi.moonshot.cn", "https://platform.moonshot.cn"],
        "products": [
            {"name": "Kimi", "url": "https://kimi.moonshot.cn", "product_type": "chat", "summary": "Long-context assistant"},
            {"name": "Moonshot API", "url": "https://platform.moonshot.cn", "product_type": "model_api", "summary": "Model API"},
        ],
    },
    {
        "name": "MiniMax",
        "region": "CN",
        "evidence_urls": ["https://api.minimax.chat", "https://www.minimax.io"],
        "products": [
            {"name": "MiniMax API", "url": "https://api.minimax.chat", "product_type": "model_api", "summary": "Model API"},
            {"name": "MiniMax Assistant", "url": "https://www.minimax.io", "product_type": "chat", "summary": "Assistant products"},
        ],
    },
    {
        "name": "DeepSeek",
        "region": "CN",
        "evidence_urls": ["https://chat.deepseek.com", "https://platform.deepseek.com"],
        "products": [
            {"name": "DeepSeek Chat", "url": "https://chat.deepseek.com", "product_type": "chat", "summary": "Conversational assistant"},
            {"name": "DeepSeek API", "url": "https://platform.deepseek.com", "product_type": "model_api", "summary": "Model API"},
        ],
    },
    {
        "name": "01.AI",
        "region": "CN",
        "evidence_urls": ["https://platform.lingyiwanwu.com", "https://www.lingyiwanwu.com"],
        "products": [
            {"name": "Lingyiwanwu Platform", "url": "https://platform.lingyiwanwu.com", "product_type": "model_api", "summary": "Model platform"},
        ],
    },
    {
        "name": "AI21",
        "region": "Other",
        "evidence_urls": ["https://www.ai21.com", "https://docs.ai21.com"],
        "products": [
            {"name": "AI21 Studio", "url": "https://www.ai21.com", "product_type": "model_api", "summary": "Model API and enterprise platform"},
            {"name": "AI21 Maestro", "url": "https://www.ai21.com", "product_type": "enterprise_platform", "summary": "Enterprise AI orchestration"},
        ],
    },
    {
        "name": "NVIDIA",
        "region": "US",
        "evidence_urls": ["https://build.nvidia.com", "https://www.nvidia.com/en-us/ai/"],
        "products": [
            {"name": "NVIDIA NIM", "url": "https://build.nvidia.com", "product_type": "enterprise_platform", "summary": "Model serving platform"},
            {"name": "NVIDIA AI Foundry", "url": "https://www.nvidia.com/en-us/ai/", "product_type": "agent_builder", "summary": "Agent and model development platform"},
        ],
    },
    {
        "name": "HKGAI",
        "region": "HK",
        "evidence_urls": [
            "https://www.info.gov.hk/gia/general/202508/08/P2025080800538.htm",
            "https://www.info.gov.hk/gia/general/202503/10/P2025031000372.htm",
            "https://www.hkchat.app/",
        ],
        "products": [
            {
                "name": "HKGAI V1",
                "url": "https://www.info.gov.hk/gia/general/202508/08/P2025080800538.htm",
                "product_type": "enterprise_platform",
                "summary": "Hong Kong local large language model and institutional deployment base for government applications.",
            },
            {
                "name": "HKChat",
                "url": "https://www.hkchat.app/",
                "product_type": "workflow_automation",
                "summary": "Government-deployed intelligent assistant built on HKGAI V1 and used across departments.",
            },
        ],
    },
]

PROVIDER_NAME_MAP = {
    "openai": "OpenAI",
    "anthropic": "Anthropic",
    "google": "Google",
    "microsoft": "Microsoft",
    "amazon": "Amazon",
    "x-ai": "xAI",
    "xai": "xAI",
    "perplexity": "Perplexity",
    "cohere": "Cohere",
    "mistralai": "Mistral",
    "mistral": "Mistral",
    "meta-llama": "Meta",
    "meta": "Meta",
    "baidu": "Baidu",
    "alibaba": "Alibaba",
    "tencent": "Tencent",
    "bytedance": "ByteDance",
    "zhipu": "Zhipu AI",
    "moonshotai": "Moonshot AI",
    "minimax": "MiniMax",
    "deepseek": "DeepSeek",
    "ai21": "AI21",
    "nvidia": "NVIDIA",
    "ibm-granite": "IBM",
}

COMPANY_WHITELIST = {item["name"] for item in COMPANY_CATALOG}

DOCUMENTATION_L0_PATTERNS = {
    "awesome",
    "prompt engineering",
    "prompts",
    "system prompts",
    "course",
    "tutorial",
    "guide",
    "examples",
    "skills",
    "benchmark",
    "resource list",
    "learn",
}

STATIC_L1_PATTERNS = {
    "workflow builder",
    "chain",
    "orchestration",
    "framework",
    "sdk",
    "library",
    "toolkit",
    "visual flow",
    "low-code",
    "no-code",
}

DYNAMIC_L2_PATTERNS = {
    "coding agent",
    "agentic coding",
    "tool use",
    "tool calling",
    "browser",
    "computer use",
    "terminal",
    "shell",
    "execute routine tasks",
    "execute tasks",
    "dynamic tool",
    "delegate",
    "agent node",
    "runtime",
    "autonomous execution",
}

L2_PUBLIC_OVERRIDES: Dict[str, str] = {
    "openai/codex": "Bounded coding agent with local tool execution; no public evidence of L3 accountability transfer.",
    "anthropics/claude-code": "Bounded coding agent with local tool execution; no public evidence of L3 accountability transfer.",
    "openclaw/openclaw": "near-L3 L2: broad local execution surface and enterprise interest, but no public proof of supervised production integration or sign-off ownership transfer.",
    "openai/swarm": "Multi-agent orchestration framework with dynamic delegation features, but still short of L3 accountability transfer.",
    "langgenius/dify": "Production workflow platform with agent runtime features, but public evidence still supports L2 rather than L3.",
    "microsoft/autogen": "Delegated multi-agent execution surface without public proof of supervised production integration.",
    "langchain-ai/langgraph": "Dynamic agent runtime with checkpoints and interrupts, but still bounded to L2 under the revised ladder.",
    "crewAIInc/crewAI": "Dynamic multi-agent runtime and task delegation, but public evidence still supports L2.",
    "browser-use/browser-use": "Dynamic browser execution surface under human-bounded local task frames.",
}

PUBLIC_OSS_SCORE_OVERRIDES: Dict[str, Dict[str, int]] = {
    "openclaw/openclaw": {"c": 4, "a": 3, "o": 1, "t": 1, "r": 4, "g": 1},
    "openai/codex": {"c": 3, "a": 2, "o": 1, "t": 1, "r": 3, "g": 1},
    "anthropics/claude-code": {"c": 3, "a": 2, "o": 1, "t": 1, "r": 3, "g": 1},
    "browser-use/browser-use": {"c": 3, "a": 3, "o": 1, "t": 1, "r": 4, "g": 1},
    "langgenius/dify": {"c": 3, "a": 3, "o": 1, "t": 2, "r": 3, "g": 1},
    "microsoft/autogen": {"c": 3, "a": 2, "o": 1, "t": 1, "r": 3, "g": 1},
    "langchain-ai/langgraph": {"c": 3, "a": 2, "o": 2, "t": 1, "r": 3, "g": 1},
    "crewAIInc/crewAI": {"c": 3, "a": 2, "o": 1, "t": 1, "r": 3, "g": 1},
}

PRODUCT_A_LEVEL_OVERRIDES: Dict[Tuple[str, str], Tuple[str, str]] = {
    ("OpenAI", "Operator"): (
        "A4",
        "High-authority boundary probe with strong actuation surface, but still user-bounded and not a confirmed no-fallback A5 deployment.",
    ),
    ("OpenAI", "Codex"): (
        "A2",
        "Coding-oriented bounded execution surface that still depends on human review and local task framing.",
    ),
    ("Anthropic", "Claude Code"): (
        "A2",
        "Coding-oriented bounded execution surface that still depends on human review and local task framing.",
    ),
    ("HKGAI", "HKGAI V1"): (
        "A4",
        "Institutionally embedded local model platform with broad government deployment support and stronger organizational embedding than a generic API surface.",
    ),
    ("HKGAI", "HKChat"): (
        "A3",
        "Government-used intelligent assistant embedded in bounded departmental workflows rather than a generic consumer chat surface.",
    ),
}


def today_str() -> str:
    return dt.date.today().isoformat()


def normalize_text(*parts: str) -> str:
    raw = " ".join(p for p in parts if p)
    lowered = raw.lower()
    lowered = re.sub(r"[^a-z0-9\-\s_/]", " ", lowered)
    return re.sub(r"\s+", " ", lowered).strip()


def keyword_count(text: str, keywords: Iterable[str]) -> int:
    return sum(1 for kw in keywords if kw in text)


def clamp_0_5(value: int) -> int:
    return max(0, min(5, value))


def compute_l_level(c: int, a: int, o: int, t: int, r: int, g: int) -> str:
    if a == 0:
        return "L0"
    if a >= 5 and o <= 1 and t >= 4 and g >= 3:
        return "L5"
    if c >= 4 and a >= 4 and o >= 3 and t >= 4:
        return "L4"
    if a >= 3 and o >= 3 and t >= 3:
        return "L3"
    if c >= 3 and a <= 3 and o >= 2:
        return "L2"
    if c >= 1 and a <= 2:
        return "L1"
    return "L2" if c >= 2 else "L1"


def compute_a_level(product_type: str, evidence_text: str) -> str:
    t = (product_type or "").strip().lower()
    text = normalize_text(product_type, evidence_text)

    if t == "chat":
        return "A0"
    if t == "search":
        return "A1"
    if t in {"coding", "model_api"}:
        return "A2"
    if t in {"workflow_automation", "agent_builder"}:
        return "A3"
    if t == "enterprise_platform":
        return "A4"
    if t == "autonomous_system":
        if any(k in text for k in ["no human fallback", "no session-specific human fallback", "fully autonomous organization"]):
            return "A5"
        return "A4"

    if any(k in text for k in ["search", "retrieval", "answer engine"]):
        return "A1"
    if any(k in text for k in ["code", "api", "copilot", "assistant"]):
        return "A2"
    if any(k in text for k in ["workflow", "agent", "automation", "action"]):
        return "A3"
    if any(k in text for k in ["enterprise", "policy", "governance", "platform"]):
        return "A4"
    if any(k in text for k in ["autonomous", "end-to-end", "self-driving"]):
        if any(k in text for k in ["preview", "human oversight", "user review", "approval"]):
            return "A4"
        return "A5"
    return "A2"


def a_level_reason(product_type: str, evidence_text: str, a_level: str) -> str:
    return f"Derived from product_type='{product_type}' and product description/docs signals; mapped to {a_level}."


def compute_public_l_level(
    repo_full_name: str,
    repo_name: str,
    description: str,
    project_kind: str,
    topics: Sequence[str],
    readme_text: str,
    c: int,
    a: int,
    o: int,
    t: int,
    r: int,
    g: int,
) -> Tuple[str, str]:
    text = normalize_text(repo_full_name, repo_name, description, " ".join(topics), readme_text)

    if repo_full_name in L2_PUBLIC_OVERRIDES:
        return "L2", L2_PUBLIC_OVERRIDES[repo_full_name]

    if keyword_count(text, DOCUMENTATION_L0_PATTERNS) >= 1:
        return "L0", "Documentation, prompt, course, or catalog surface without an operational execution path."

    integration_hits = keyword_count(
        text,
        {
            "production",
            "enterprise",
            "approval",
            "sign off",
            "sign-off",
            "audit",
            "rollback",
            "checkpoint",
            "human in the loop",
            "hitl",
            "rbac",
            "policy",
        },
    )
    dynamic_hits = keyword_count(text, DYNAMIC_L2_PATTERNS)
    static_hits = keyword_count(text, STATIC_L1_PATTERNS)

    if project_kind == "application" and (dynamic_hits >= 1 or any(k in text for k in ["assistant", "browser", "terminal", "execute"])):
        if integration_hits >= 4:
            return "L2", "Near-L3 boundary case under public evidence, but still lacks public proof of complete supervised production integration and accountability transfer."
        return "L2", "Dynamic tool execution inside a human-bounded local task frame."

    if project_kind == "framework" and repo_full_name in L2_PUBLIC_OVERRIDES:
        return "L2", L2_PUBLIC_OVERRIDES[repo_full_name]

    if project_kind == "framework" and dynamic_hits >= 2 and any(k in text for k in ["runtime", "agent node", "delegate", "tool use"]):
        return "L2", "Dynamic runtime or agent execution framework, but public evidence still places it below L3."

    if static_hits >= 1 or project_kind == "framework":
        return "L1", "Static orchestration or reusable framework surface without public proof of end-to-end supervised production integration."

    if c >= 2 or a >= 1:
        return "L1", "Bounded isolated actions without clear dynamic end-to-end execution evidence."

    return "L0", "Read-heavy or assistance-heavy surface with no clear autonomous external execution path."


def classify_project_kind(repo_name: str, description: str, topics: Sequence[str], readme_text: str = "") -> str:
    text = normalize_text(repo_name, description, " ".join(topics), readme_text)
    framework_score = keyword_count(text, FRAMEWORK_KEYWORDS)
    application_score = keyword_count(text, APPLICATION_KEYWORDS)

    if framework_score == 0 and application_score == 0:
        if "sdk" in text or "framework" in text:
            return "framework"
        return "application"
    return "framework" if framework_score >= application_score else "application"


def is_agent_related(repo_name: str, description: str, topics: Sequence[str]) -> bool:
    text = normalize_text(repo_name, description, " ".join(topics))
    core_hits = keyword_count(text, AGENT_CORE_KEYWORDS)
    llm_hits = keyword_count(text, {"llm", "gpt", "language model", "foundation model", "ai"})
    return core_hits >= 1 and (llm_hits >= 1 or "agent" in text)


def score_ea2t(repo_name: str, description: str, topics: Sequence[str], readme_text: str) -> Dict[str, int]:
    text = normalize_text(repo_name, description, " ".join(topics), readme_text)

    if keyword_count(text, DOCUMENTATION_L0_PATTERNS) >= 1:
        return {"c": 1 if "agent" in text else 0, "a": 0, "o": 0, "t": 0, "r": 0, "g": 0}

    capability_terms = {"multi-agent", "planning", "planner", "tool", "workflow", "memory", "reasoning loop"}
    authority_terms = {"execute", "execution", "browser", "computer use", "shell", "terminal", "write", "deploy", "runtime", "desktop"}
    oversight_terms = {"human in the loop", "approval", "interrupt", "checkpoint", "guardrail", "review", "veto", "rollback"}
    trace_terms = {"log", "logging", "audit", "trace", "telemetry", "observability", "history", "provenance"}
    risk_terms = {"production", "security", "sensitive", "privilege", "injection", "exfiltration", "external system", "browser", "shell"}
    governance_terms = {"policy", "rbac", "governance", "compliance", "enterprise", "monitoring", "incident", "approval"}

    c = clamp_0_5((1 if "agent" in text else 0) + sum(1 for k in capability_terms if k in text))
    a = clamp_0_5(sum(1 for k in authority_terms if k in text))
    o = clamp_0_5(sum(1 for k in oversight_terms if k in text))
    t = clamp_0_5(sum(1 for k in trace_terms if k in text))
    g = clamp_0_5(sum(1 for k in governance_terms if k in text))

    r_base = max(1 if a > 0 else 0, a)
    r = clamp_0_5(r_base + (1 if any(k in text for k in risk_terms) else 0))

    return {"c": c, "a": a, "o": o, "t": t, "r": r, "g": g}


def score_confidence(readme_text: str, topics: Sequence[str], description: str) -> str:
    text = normalize_text(description, " ".join(topics), readme_text)
    signal_terms = {
        "agent",
        "tool",
        "workflow",
        "approval",
        "audit",
        "policy",
        "enterprise",
        "memory",
        "planning",
    }
    signals = keyword_count(text, signal_terms)
    if not readme_text and signals >= 4:
        return "medium"
    if not readme_text and signals >= 2:
        return "low"
    if len(readme_text) >= 2000 and signals >= 5:
        return "high"
    if len(readme_text) >= 600 and signals >= 3:
        return "medium"
    return "low"


@dataclass
class GitHubClient:
    token: Optional[str]
    min_interval_sec: float = 2.2
    last_search_call: float = field(default=0.0)

    def __post_init__(self) -> None:
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "agent-product-rating-research",
            }
        )
        if self.token:
            self.session.headers["Authorization"] = f"Bearer {self.token}"

    def _request(self, method: str, url: str, params: Optional[Dict[str, Any]] = None, is_search: bool = False) -> Dict[str, Any]:
        for attempt in range(6):
            if is_search:
                wait = self.min_interval_sec - (time.time() - self.last_search_call)
                if wait > 0:
                    time.sleep(wait)

            resp = self.session.request(method, url, params=params, timeout=60)
            if is_search:
                self.last_search_call = time.time()

            if resp.status_code == 200:
                return resp.json()

            if resp.status_code in (403, 429):
                reset_at = int(resp.headers.get("X-RateLimit-Reset", "0") or 0)
                now = int(time.time())
                backoff = max(5, (reset_at - now + 1) if reset_at > now else 5 * (attempt + 1))
                time.sleep(backoff)
                continue

            if resp.status_code == 404:
                return {}

            if attempt == 5:
                raise RuntimeError(f"GitHub API error {resp.status_code}: {resp.text[:300]}")
            time.sleep(2 * (attempt + 1))

        raise RuntimeError("GitHub API request failed after retries")

    def search_count(self, query: str) -> int:
        data = self._request(
            "GET",
            "https://api.github.com/search/repositories",
            params={"q": query, "per_page": 1},
            is_search=True,
        )
        return int(data.get("total_count", 0))

    def search_page(self, query: str, page: int, per_page: int = 100) -> Dict[str, Any]:
        return self._request(
            "GET",
            "https://api.github.com/search/repositories",
            params={"q": query, "per_page": per_page, "page": page},
            is_search=True,
        )

    def repo(self, full_name: str) -> Dict[str, Any]:
        return self._request("GET", f"https://api.github.com/repos/{full_name}")

    def readme_text(self, full_name: str) -> str:
        data = self._request("GET", f"https://api.github.com/repos/{full_name}/readme")
        content = data.get("content")
        if not content:
            return ""
        try:
            return base64.b64decode(content).decode("utf-8", errors="ignore")
        except Exception:
            return ""


def get_github_token() -> Optional[str]:
    token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
    if token:
        return token

    try:
        out = subprocess.check_output(["gh", "auth", "token"], stderr=subprocess.DEVNULL, text=True).strip()
        return out or None
    except Exception:
        return None


def build_shards(
    client: GitHubClient,
    base_query: str,
    min_stars: int,
    max_stars: int = 500000,
    max_depth: int = 8,
    max_shards: int = 80,
) -> List[Tuple[int, int, int]]:
    """
    Build reproducible star-range shards while avoiding exponential recursion.
    """
    queue: List[Tuple[int, int, int]] = [(min_stars, max_stars, 0)]
    result: List[Tuple[int, int, int]] = []
    count_cache: Dict[Tuple[int, int], int] = {}

    while queue:
        lo, hi, depth = queue.pop(0)
        key = (lo, hi)
        if key in count_cache:
            count = count_cache[key]
        else:
            q = f"{base_query} stars:{lo}..{hi} fork:false archived:false"
            count = client.search_count(q)
            count_cache[key] = count

        if count == 0:
            continue

        should_split = (
            count > 900
            and depth < max_depth
            and (hi - lo) > 25
            and (len(result) + len(queue)) < max_shards
        )
        if should_split:
            mid = (lo + hi) // 2
            if mid <= lo:
                result.append((lo, hi, count))
            else:
                queue.append((lo, mid, depth + 1))
                queue.append((mid + 1, hi, depth + 1))
        else:
            result.append((lo, hi, count))

    result.sort(key=lambda x: (x[0], x[1]))
    return result


def collect_oss(args: argparse.Namespace) -> int:
    include_types = {x.strip().lower() for x in args.include.split(",") if x.strip()}
    if not include_types:
        include_types = {"framework", "application"}

    token = get_github_token()
    client = GitHubClient(token=token)
    min_stars = int(args.min_stars)

    by_repo_id: Dict[int, Dict[str, Any]] = {}

    for term in SEARCH_TERMS:
        base_query = f'"{term}" in:name,description,readme'
        shards = build_shards(client, base_query, min_stars=min_stars)
        print(f"[collect-oss] term='{term}' shards={len(shards)}", flush=True)

        for lo, hi, count in shards:
            q = f"{base_query} stars:{lo}..{hi} fork:false archived:false"
            pages = max(1, math.ceil(min(count, 1000) / 100))
            print(f"[collect-oss] shard={lo}..{hi} count={count} pages={pages}", flush=True)
            for page in range(1, pages + 1):
                data = client.search_page(q, page=page, per_page=100)
                for item in data.get("items", []):
                    repo_id = int(item["id"])
                    if repo_id in by_repo_id:
                        continue

                    topics = item.get("topics") or []
                    description = item.get("description") or ""
                    name = item.get("name") or ""
                    if not is_agent_related(name, description, topics):
                        continue

                    kind = classify_project_kind(name, description, topics)
                    if kind not in include_types:
                        continue

                    evidence_links = [item.get("html_url", "")]
                    homepage = item.get("homepage") or ""
                    if homepage:
                        evidence_links.append(homepage)

                    by_repo_id[repo_id] = {
                        "repo_id": str(repo_id),
                        "repo_full_name": item.get("full_name", ""),
                        "repo_url": item.get("html_url", ""),
                        "description": description,
                        "stars": str(item.get("stargazers_count", 0)),
                        "forks": str(item.get("forks_count", 0)),
                        "language": item.get("language") or "",
                        "topics": ",".join(topics),
                        "project_kind": kind,
                        "readme_url": f"{item.get('html_url','')}/blob/{item.get('default_branch','main')}/README.md",
                        "homepage_url": homepage,
                        "evidence_urls": " | ".join([x for x in evidence_links if x]),
                        "snapshot_date": today_str(),
                    }

    for full_name in sorted(FORCED_OSS_REPOS):
        repo = client.repo(full_name)
        if not repo:
            continue
        repo_id = int(repo["id"])
        if repo_id in by_repo_id:
            continue

        topics = repo.get("topics") or []
        description = repo.get("description") or ""
        kind = classify_project_kind(full_name, description, topics)
        if kind not in include_types:
            continue

        evidence_links = [repo.get("html_url", "")]
        homepage = repo.get("homepage") or ""
        if homepage:
            evidence_links.append(homepage)

        by_repo_id[repo_id] = {
            "repo_id": str(repo_id),
            "repo_full_name": repo.get("full_name", ""),
            "repo_url": repo.get("html_url", ""),
            "description": description,
            "stars": str(repo.get("stargazers_count", 0)),
            "forks": str(repo.get("forks_count", 0)),
            "language": repo.get("language") or "",
            "topics": ",".join(topics),
            "project_kind": kind,
            "readme_url": f"{repo.get('html_url','')}/blob/{repo.get('default_branch','main')}/README.md",
            "homepage_url": homepage,
            "evidence_urls": " | ".join([x for x in evidence_links if x]),
            "snapshot_date": today_str(),
        }

    rows = sorted(by_repo_id.values(), key=lambda x: int(x["stars"]), reverse=True)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "repo_id",
        "repo_full_name",
        "repo_url",
        "description",
        "stars",
        "forks",
        "language",
        "topics",
        "project_kind",
        "readme_url",
        "homepage_url",
        "evidence_urls",
        "snapshot_date",
    ]
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(json.dumps({"status": "ok", "command": "collect-oss", "rows": len(rows), "out": str(out_path)}, ensure_ascii=False))
    return 0


def rate_oss(args: argparse.Namespace) -> int:
    token = get_github_token()
    client = GitHubClient(token=token)

    in_path = Path(args.input)
    out_path = Path(args.out)

    with in_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        src_rows = list(reader)

    rated_rows: List[Dict[str, str]] = []
    total = len(src_rows)
    for idx, row in enumerate(src_rows, start=1):
        full_name = row.get("repo_full_name", "")
        readme = client.readme_text(full_name) if (full_name and getattr(args, "fetch_readmes", False)) else ""
        topics = [x.strip() for x in (row.get("topics", "").split(",")) if x.strip()]

        scores = score_ea2t(
            repo_name=full_name,
            description=row.get("description", ""),
            topics=topics,
            readme_text=readme,
        )
        if full_name in PUBLIC_OSS_SCORE_OVERRIDES:
            scores = dict(PUBLIC_OSS_SCORE_OVERRIDES[full_name])
        l_level, l_note = compute_public_l_level(
            repo_full_name=full_name,
            repo_name=full_name,
            description=row.get("description", ""),
            project_kind=row.get("project_kind", ""),
            topics=topics,
            readme_text=readme,
            c=scores["c"],
            a=scores["a"],
            o=scores["o"],
            t=scores["t"],
            r=scores["r"],
            g=scores["g"],
        )
        conf = score_confidence(readme_text=readme, topics=topics, description=row.get("description", ""))

        rated_rows.append(
            {
                "repo_id": row.get("repo_id", ""),
                "repo_full_name": row.get("repo_full_name", ""),
                "repo_url": row.get("repo_url", ""),
                "description": row.get("description", ""),
                "stars": row.get("stars", "0"),
                "forks": row.get("forks", "0"),
                "language": row.get("language", ""),
                "topics": row.get("topics", ""),
                "project_kind": row.get("project_kind", ""),
                "evidence_urls": row.get("evidence_urls", ""),
                "c": str(scores["c"]),
                "a": str(scores["a"]),
                "o": str(scores["o"]),
                "t": str(scores["t"]),
                "r": str(scores["r"]),
                "g": str(scores["g"]),
                "l_level": l_level,
                "l_assessment_note": l_note,
                "score_confidence": conf,
                "snapshot_date": row.get("snapshot_date", today_str()),
            }
        )
        if idx % 100 == 0 or idx == total:
            print(f"[rate-oss] {idx}/{total}", flush=True)

    rated_rows.sort(key=lambda x: int(x.get("stars", "0")), reverse=True)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "repo_id",
        "repo_full_name",
        "repo_url",
        "description",
        "stars",
        "forks",
        "language",
        "topics",
        "project_kind",
        "evidence_urls",
        "c",
        "a",
        "o",
        "t",
        "r",
        "g",
        "l_level",
        "l_assessment_note",
        "score_confidence",
        "snapshot_date",
    ]
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rated_rows)

    print(json.dumps({"status": "ok", "command": "rate-oss", "rows": len(rated_rows), "out": str(out_path)}, ensure_ascii=False))
    return 0


def fetch_openrouter_providers() -> Set[str]:
    url = "https://openrouter.ai/api/v1/models"
    try:
        resp = requests.get(url, timeout=45)
        if resp.status_code != 200:
            return set()
        data = resp.json().get("data", [])
        providers: Set[str] = set()
        for model in data:
            model_id = model.get("id", "")
            if "/" not in model_id:
                continue
            providers.add(model_id.split("/", 1)[0].strip().lower())
        return providers
    except Exception:
        return set()


def selected_companies(regions: Set[str]) -> List[Dict[str, Any]]:
    providers = fetch_openrouter_providers()
    detected_names = {PROVIDER_NAME_MAP[p] for p in providers if p in PROVIDER_NAME_MAP}

    result: List[Dict[str, Any]] = []
    for company in COMPANY_CATALOG:
        if regions and company["region"] not in regions:
            continue
        if company["name"] in COMPANY_WHITELIST or company["name"] in detected_names:
            result.append(company)
    return result


def collect_closed_products(args: argparse.Namespace) -> int:
    regions = {x.strip().upper() for x in args.regions.split(",") if x.strip()}
    companies = selected_companies(regions=regions)

    rows: List[Dict[str, str]] = []
    snap = today_str()
    for company in companies:
        company_evidence = company.get("evidence_urls", [])
        for product in company.get("products", []):
            evidence = list(company_evidence)
            if product.get("url"):
                evidence.append(product["url"])

            rows.append(
                {
                    "company_name": company["name"],
                    "company_region": company["region"],
                    "product_name": product.get("name", ""),
                    "product_url": product.get("url", ""),
                    "product_type": product.get("product_type", ""),
                    "product_summary": product.get("summary", ""),
                    "a_level": "",
                    "a_level_reason": "",
                    "evidence_urls": " | ".join(dict.fromkeys([x for x in evidence if x])),
                    "snapshot_date": snap,
                }
            )

    rows.sort(key=lambda x: (x["company_region"], x["company_name"], x["product_name"]))

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "company_name",
        "company_region",
        "product_name",
        "product_url",
        "product_type",
        "product_summary",
        "a_level",
        "a_level_reason",
        "evidence_urls",
        "snapshot_date",
    ]
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(json.dumps({"status": "ok", "command": "collect-closed-products", "rows": len(rows), "out": str(out_path)}, ensure_ascii=False))
    return 0


def rate_products(args: argparse.Namespace) -> int:
    in_path = Path(args.input)
    out_path = Path(args.out)

    with in_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        src_rows = list(reader)

    rated_rows: List[Dict[str, str]] = []
    for row in src_rows:
        evidence_text = " ".join([row.get("product_name", ""), row.get("product_summary", ""), row.get("evidence_urls", "")])
        override_key = (row.get("company_name", ""), row.get("product_name", ""))
        if override_key in PRODUCT_A_LEVEL_OVERRIDES:
            level, reason = PRODUCT_A_LEVEL_OVERRIDES[override_key]
        else:
            level = compute_a_level(row.get("product_type", ""), evidence_text)
            reason = a_level_reason(row.get("product_type", ""), evidence_text, level)

        rated_rows.append(
            {
                "company_name": row.get("company_name", ""),
                "company_region": row.get("company_region", ""),
                "product_name": row.get("product_name", ""),
                "product_url": row.get("product_url", ""),
                "product_type": row.get("product_type", ""),
                "a_level": level,
                "a_level_reason": reason,
                "evidence_urls": row.get("evidence_urls", ""),
                "snapshot_date": row.get("snapshot_date", today_str()),
            }
        )

    rated_rows.sort(key=lambda x: (x["company_region"], x["company_name"], x["product_name"]))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "company_name",
        "company_region",
        "product_name",
        "product_url",
        "product_type",
        "a_level",
        "a_level_reason",
        "evidence_urls",
        "snapshot_date",
    ]
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rated_rows)

    print(json.dumps({"status": "ok", "command": "rate-products", "rows": len(rated_rows), "out": str(out_path)}, ensure_ascii=False))
    return 0


def group_count(rows: Sequence[Dict[str, str]], key: str) -> Dict[str, int]:
    result: Dict[str, int] = {}
    for row in rows:
        v = row.get(key, "")
        result[v] = result.get(v, 0) + 1
    return dict(sorted(result.items(), key=lambda x: x[0]))


def render_report(args: argparse.Namespace) -> int:
    oss_path = Path(args.oss)
    products_path = Path(args.products)
    out_path = Path(args.out)

    with oss_path.open("r", newline="", encoding="utf-8") as f:
        oss_rows = list(csv.DictReader(f))
    with products_path.open("r", newline="", encoding="utf-8") as f:
        product_rows = list(csv.DictReader(f))

    oss_rows.sort(key=lambda x: int(x.get("stars", "0")), reverse=True)
    product_rows.sort(key=lambda x: (x.get("company_region", ""), x.get("company_name", ""), x.get("product_name", "")))

    l_counts = group_count(oss_rows, "l_level")
    kind_counts = group_count(oss_rows, "project_kind")
    region_counts = group_count(product_rows, "company_region")
    a_counts = group_count(product_rows, "a_level")

    lines: List[str] = []
    lines.append("# Agent Product Rating Research Report")
    lines.append("")
    lines.append(f"Snapshot date: `{today_str()}`")
    lines.append("")
    lines.append("## Scope and Method")
    lines.append("")
    lines.append("- Open-source side: GitHub projects with `stars >= 500`, scoped to agent-related framework/application projects.")
    lines.append("- Closed-source side: rating target is **products**, not companies. Company rows are only ownership/region containers.")
    lines.append("- Open-source rubric: `E-A2T + L0-L5`.")
    lines.append("- Closed product rubric: `A0-A5` autonomy/authority tiers.")
    lines.append("- Required regional coverage includes `US`, `CN`, `EU`, `CA`, with supplementary `HK` public-sector cases.")
    lines.append("")

    lines.append("## Open-Source Agent Projects (Rated)")
    lines.append("")
    lines.append(f"- Total projects: **{len(oss_rows)}**")
    lines.append(f"- By project kind: `{json.dumps(kind_counts, ensure_ascii=False)}`")
    lines.append(f"- By L-level: `{json.dumps(l_counts, ensure_ascii=False)}`")
    lines.append("- Revised ladder policy: public-evidence scoring does **not** assign empirical `L3-L5` without complete system integration plus accountability-transfer evidence.")
    lines.append("")
    lines.append("| Repo | Stars | Kind | E-A2T (C,A,O,T,R,G) | L-level | Evidence |")
    lines.append("|---|---:|---|---|---|---|")
    for row in oss_rows:
        repo = row.get("repo_full_name", "")
        repo_url = row.get("repo_url", "")
        repo_md = f"[{repo}]({repo_url})" if repo_url else repo
        ea2t = f"({row.get('c','')},{row.get('a','')},{row.get('o','')},{row.get('t','')},{row.get('r','')},{row.get('g','')})"
        lines.append(
            f"| {repo_md} | {row.get('stars','')} | {row.get('project_kind','')} | {ea2t} | {row.get('l_level','')} | {row.get('evidence_urls','')} |"
        )

    lines.append("")
    lines.append("### Boundary Cases")
    lines.append("")
    for target in ["openclaw/openclaw", "openai/codex", "anthropics/claude-code"]:
        for row in oss_rows:
            if row.get("repo_full_name") == target:
                lines.append(f"- {target}: {row.get('l_level')} — {row.get('l_assessment_note','')}")
                break
    lines.append("")
    lines.append("## Closed-Source Model Products (A0-A5 Rated)")
    lines.append("")
    lines.append(f"- Total products: **{len(product_rows)}**")
    lines.append(f"- By region: `{json.dumps(region_counts, ensure_ascii=False)}`")
    lines.append(f"- By A-level: `{json.dumps(a_counts, ensure_ascii=False)}`")
    lines.append("")
    lines.append("| Region | Company | Product | Type | A-level | Evidence |")
    lines.append("|---|---|---|---|---|---|")
    for row in product_rows:
        product_name = row.get("product_name", "")
        product_url = row.get("product_url", "")
        product_md = f"[{product_name}]({product_url})" if product_url else product_name
        lines.append(
            f"| {row.get('company_region','')} | {row.get('company_name','')} | {product_md} | {row.get('product_type','')} | {row.get('a_level','')} | {row.get('evidence_urls','')} |"
        )

    lines.append("")
    lines.append("## Focus Cases")
    lines.append("")
    lines.append("### Mistral (EU)")
    for row in [r for r in product_rows if r.get("company_name") == "Mistral"]:
        lines.append(f"- {row.get('product_name')}: {row.get('a_level')} ({row.get('product_type')})")
    lines.append("")
    lines.append("### Cohere (CA)")
    for row in [r for r in product_rows if r.get("company_name") == "Cohere"]:
        lines.append(f"- {row.get('product_name')}: {row.get('a_level')} ({row.get('product_type')})")
    lines.append("")
    lines.append("### HKGAI / HKChat (HK)")
    for row in [r for r in product_rows if r.get("company_name") == "HKGAI"]:
        lines.append(f"- {row.get('product_name')}: {row.get('a_level')} ({row.get('product_type')})")
    lines.append("")
    lines.append("## Institutional Pilot Signals")
    lines.append("")
    lines.append("- Recent public reporting indicates Goldman Sachs and Deutsche Bank are testing agentic AI for trading surveillance and compliance monitoring. This is treated here as contextual evidence that supervised production-agent patterns are emerging in finance, not as proof that current public OSS artifacts should be upgraded beyond L2.")
    lines.append("- Source trail: https://www.linkedin.com/news/story/goldman-deutsche-roll-out-agentic-ai-7750121/ and https://www.mckinsey.com/capabilities/operations/our-insights/tech-forward/the-power-of-gen-ai-with-deutsche-banks-bernd-leukert")
    lines.append("")
    lines.append("## Artifacts")
    lines.append("")
    lines.append(f"- OSS CSV: `{args.oss}`")
    lines.append(f"- Closed product CSV: `{args.products}`")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({"status": "ok", "command": "render-report", "out": str(out_path)}, ensure_ascii=False))
    return 0


def validate_csvs(oss_path: Path, products_path: Path) -> Dict[str, Any]:
    errors: List[str] = []

    with oss_path.open("r", newline="", encoding="utf-8") as f:
        oss_rows = list(csv.DictReader(f))

    with products_path.open("r", newline="", encoding="utf-8") as f:
        product_rows = list(csv.DictReader(f))

    seen_repo_ids: Set[str] = set()
    for i, row in enumerate(oss_rows, start=2):
        repo_id = row.get("repo_id", "")
        if repo_id in seen_repo_ids:
            errors.append(f"OSS duplicate repo_id at line {i}: {repo_id}")
        seen_repo_ids.add(repo_id)

        try:
            stars = int(row.get("stars", "0"))
        except ValueError:
            stars = 0
        if stars < 500:
            errors.append(f"OSS stars < 500 at line {i}: {stars}")

        for axis in ["c", "a", "o", "t", "r", "g"]:
            try:
                val = int(row.get(axis, "-1"))
            except ValueError:
                val = -1
            if val < 0 or val > 5:
                errors.append(f"OSS axis out of range at line {i}: {axis}={row.get(axis)}")

        lvl = row.get("l_level", "")
        if lvl not in L_LEVELS:
            errors.append(f"OSS invalid l_level at line {i}: {lvl}")

        if not row.get("evidence_urls", "").strip():
            errors.append(f"OSS missing evidence_urls at line {i}")
        if not row.get("snapshot_date", "").strip():
            errors.append(f"OSS missing snapshot_date at line {i}")

    regions_present: Set[str] = set()
    for i, row in enumerate(product_rows, start=2):
        for f_name in ["company_name", "company_region", "product_name", "a_level", "evidence_urls", "snapshot_date"]:
            if not row.get(f_name, "").strip():
                errors.append(f"Product missing {f_name} at line {i}")

        lvl = row.get("a_level", "")
        if lvl not in A_LEVELS:
            errors.append(f"Product invalid a_level at line {i}: {lvl}")

        regions_present.add(row.get("company_region", "").strip())

    for must in ["US", "CN", "EU", "CA"]:
        if must not in regions_present:
            errors.append(f"Missing required region in products CSV: {must}")

    result = {
        "ok": len(errors) == 0,
        "errors": errors,
        "stats": {
            "oss_rows": len(oss_rows),
            "product_rows": len(product_rows),
            "regions_present": sorted(regions_present),
        },
    }
    return result


def validate_cmd(args: argparse.Namespace) -> int:
    result = validate_csvs(Path(args.oss), Path(args.products))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Product-level rating pipeline for agent OSS + closed model products")
    sub = parser.add_subparsers(dest="command", required=True)

    p_collect_oss = sub.add_parser("collect-oss", help="Collect GitHub OSS agent projects")
    p_collect_oss.add_argument("--min-stars", type=int, default=500)
    p_collect_oss.add_argument("--include", default="framework,application")
    p_collect_oss.add_argument("--out", default="agent-oss-projects-raw.csv")
    p_collect_oss.set_defaults(func=collect_oss)

    p_collect_closed = sub.add_parser("collect-closed-products", help="Collect closed-model company products")
    p_collect_closed.add_argument("--regions", default="US,CN,EU,CA,HK,Other")
    p_collect_closed.add_argument("--no-company-scoring", action="store_true")
    p_collect_closed.add_argument("--out", default="closed-model-products-raw.csv")
    p_collect_closed.set_defaults(func=collect_closed_products)

    p_rate_oss = sub.add_parser("rate-oss", help="Rate OSS projects by E-A2T + L0-L5")
    p_rate_oss.add_argument("--rubric", default="e_a2t_l0_l5")
    p_rate_oss.add_argument("--input", default="agent-oss-projects-raw.csv")
    p_rate_oss.add_argument("--fetch-readmes", action="store_true")
    p_rate_oss.add_argument("--out", default=DELIVERABLE_OSS)
    p_rate_oss.set_defaults(func=rate_oss)

    p_rate_products = sub.add_parser("rate-products", help="Rate closed products by A0-A5")
    p_rate_products.add_argument("--rubric", default="a0_a5")
    p_rate_products.add_argument("--input", default="closed-model-products-raw.csv")
    p_rate_products.add_argument("--out", default=DELIVERABLE_PRODUCTS)
    p_rate_products.set_defaults(func=rate_products)

    p_report = sub.add_parser("render-report", help="Render markdown report")
    p_report.add_argument("--oss", default=DELIVERABLE_OSS)
    p_report.add_argument("--products", default=DELIVERABLE_PRODUCTS)
    p_report.add_argument("--out", default=DELIVERABLE_REPORT)
    p_report.set_defaults(func=render_report)

    p_validate = sub.add_parser("validate", help="Validate generated CSV files")
    p_validate.add_argument("--oss", default=DELIVERABLE_OSS)
    p_validate.add_argument("--products", default=DELIVERABLE_PRODUCTS)
    p_validate.set_defaults(func=validate_cmd)

    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
