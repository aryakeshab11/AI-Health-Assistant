from __future__ import annotations

from app.agents.router import build_agent_response, route_message


def test_routes_diabetes_message():
    agent_name, _ = build_agent_response(
        "How do I manage blood sugar after dinner?", user_profile={"health_focus": "diabetes"}
    )
    assert agent_name == "diabetes"


def test_legacy_agent_aliases_resolve_to_canonical_ids():
    assert route_message("A question", selected_agent="tuna") == "diabetes"
    assert route_message("A question", selected_agent="suna") == "heart_health"
    assert route_message("A question", selected_agent="zuna") == "general_wellness"
    assert route_message("A question", selected_agent="muna") == "cancer_support"


def test_unknown_agent_selection_falls_back_to_intent_routing():
    assert route_message(
        "How do I manage blood sugar?",
        selected_agent="not-a-real-agent",
    ) == "diabetes"


def test_routes_heart_health_message():
    agent_name, _ = build_agent_response(
        "What improves heart health with high blood pressure?",
        user_profile={"health_focus": "general_wellness"},
    )
    assert agent_name == "heart_health"


def test_routes_general_wellness_when_unmatched():
    agent_name, _ = build_agent_response(
        "How can I sleep better and reduce stress?", user_profile={"health_focus": "zuna"}
    )
    assert agent_name == "general_wellness"


def test_urgent_symptom_overrides_selected_agent():
    agent_name, response = build_agent_response(
        "I have chest pain and trouble breathing", selected_agent="zuna"
    )
    assert agent_name == "safety_triage"
    assert "seek immediate medical attention" in response.lower()


def test_unknown_agent_falls_back_to_intent_routing():
    assert route_message("How can I improve sleep?", selected_agent="not-an-agent") == "general_wellness"
