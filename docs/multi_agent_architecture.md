# Multi-agent architecture and product specification
# File: docs/multi_agent_architecture.md

# AI Health Coach: Multi-Agent Architecture

## Product goal
Create a trustworthy AI health companion that combines general wellness guidance with condition-specific specialist agents. The user experience should feel personal, safe, and clinically-aware without presenting the system as a replacement for professional medical evaluation.

## Core principles
- One general wellness agent for broad non-diagnostic questions.
- Specialist agents for common health domains.
- A router selects the best agent based on user profile and intent.
- All responses include safe medical framing and guidance.
- The app supports user context and memory without overstepping clinical privacy or diagnostic authority.

## High-level system
- User profile and health context
- Intent router
- Specialist agents
- Safety triage layer
- Memory / context store
- UI & onboarding flow

## User profile inputs
- main health focus
- chronic conditions
- age range and risk profile
- symptom severity and urgency
- habits and goals
- medication and treatment context (if user provides it)

## Intended specialist agents
1. General Wellness Agent
   - daily habits, sleep, stress, movement, nutrition basics, general motivation
2. Diabetes Agent
   - glucose patterns, meal timing, lifestyle habits, monitoring trends, medication support context
3. Heart Health Agent
   - blood pressure, exercise, diet, vascular risk reduction, cardio fitness goals
4. Metabolic Health Agent
   - weight, nutrition, insulin resistance, general metabolic support
5. Mental Wellness Agent
   - stress, sleep, resilience, daily wellbeing support
6. Women’s Health Agent
   - hormonal patterns, cycle-related support, reproductive health education, general guidance
7. Safety Triage Agent
   - emergency or high-risk symptoms, escalation, clinician guidance

## Routing logic
The router should work in this order:
1. Check for urgent or high-risk symptom wording.
2. Detect explicit condition mention from the user profile or message.
3. Route to the relevant specialist agent.
4. If no domain signal matches, route to the general wellness agent.

## Safety rules
- If the message indicates chest pain, severe breathing difficulty, severe weakness, confusion, fainting, stroke symptoms, or other acute danger, route to Safety Triage.
- Safety Triage should prioritize emergency guidance and not continue routine coaching.
- Distinguish between general wellness and clinical advice.
- Provide clear caveat language: "This is general wellness guidance and not a medical diagnosis."

## Response structure
Each agent response should include:
- brief answer
- relevant tailoring to the user's profile
- suggested next actions or checklists
- caution / escalation guidance if relevant
- optional follow-up question to refine context

## Memory and privacy
- Remember user goals, focus areas, and relevant history in a structured way.
- Do not store or expose sensitive medical details without consent.
- Keep memory limited to health and wellness context relevant to coaching.
- Use provider-approved privacy rules if the product is clinical or regulated.

## UI flows
### Onboarding
- Ask: "What is your main health focus today?"
- Offer curated selections: Diabetes, Heart Health, General Wellness, Weight, Sleep, Stress, Men/Women's Health
- Ask optional profile questions: age range, conditions, risk concerns

### Chat UI
- show the active agent badge
- allow user to switch agents
- display context summary, e.g., "Heart Health profile active"
- support quick actions and follow-up prompts

### Safety banner
If user says something concerning:
- show red/yellow triage banner
- offer urgent care guidance
- ask if they are in immediate danger

## Technical implementation proposal
- backend/app/agents/ directory for agent definitions
- backend/app/router.py for routing logic
- backend/app/memory.py for user context
- backend/app/safety.py for escalation logic
- frontend flow that reflects current agent and user profile

## Success metrics
- higher relevance of agent response
- lower risk of generic advice and wrong routing
- better user retention in focused health journeys
- ability to measure specialist engagement separately

## Phase 1 MVP
- General Wellness Agent
- Diabetes Agent
- Heart Health Agent
- Router and profile selection
- Safety triage banner
- UI for switching agent and showing active health focus

## Phase 2 expansion
- Weight, sleep, stress, women’s health, metabolic agent
- memory and history personalization
- deeper clinician-reviewed prompt guardrails

## Example user flow
1. User signs up and selects health focus: Diabetes.
2. Router sees diabetes intent and activates Diabetes Agent.
3. User asks: "How should I handle blood sugar after dinner?"
4. Diabetes Agent responds with tailored guidance and follow-up questions.
5. User asks a general question: "How do I manage my energy during work?"
6. Router switches to General Wellness Agent.
7. If user reports chest pain, router triggers Safety Triage.

## Final note
This architecture keeps the product practical, safer, and more useful than a single generic agent. It allows the app to scale to real-world health journeys while staying modest and trustworthy during early releases.
