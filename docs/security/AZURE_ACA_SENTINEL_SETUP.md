# Azure Container Apps + Microsoft Sentinel: Minimal Initial Setup

## Architecture decision

For the initial project phase, use:

- **Azure Container Apps (ACA)** for containerized application services.
- **One Log Analytics workspace** as ACA's logging destination and the data workspace for Microsoft Sentinel.
- **Microsoft Sentinel** enabled on that workspace for analytics, hunting, and incident management.

The bootstrap script reuses a workspace with the specified name in the selected resource group, creating it only if that exact workspace is absent. It creates one ACA environment and does not deploy app revisions, databases, registries, private networking, or other Azure resources. Check the subscription and resource group carefully: an identically named workspace outside that resource group is not detected, so pass the right resource group/name to avoid an unintended duplicate.

This is a repository deployment scaffold, not evidence that Azure resources exist. It has not been run against the user's subscription.

## Cost and data-minimization choices

- Use a single workspace initially; avoid separate workspaces per app unless isolation, residency, access, or compliance needs require them.
- The script sets Analytics retention to **30 days** as an initial, adjustable choice. Confirm current Azure pricing and organizational retention requirements before deployment; Sentinel and Log Analytics charges depend on ingestion, retention, region, and plan.
- Control volume at source. Log security/operational metadata only. Never log chat text, prompts, clinical information, cancer dataset rows, credentials, access tokens, or request/response bodies.
- Configure a budget and cost alerts in Azure Cost Management before enabling production ingestion. Cost alerts notify; they do not automatically cap spending.
- Review diagnostic categories before enabling them. Avoid collecting high-volume verbose logs by default.
- Prefer managed identity for app-to-Azure service access. The ACA workspace bootstrap uses a shared key because the documented ACA environment creation interface requires it; the script obtains the key at runtime and does not write it to the repository. Treat the runner shell/process as sensitive, disable tracing, use a trusted workstation, and avoid pasting output containing credentials. Where deployment automation is later introduced, use an approved secret-handling mechanism and least-privilege identity.

## Prerequisites

1. An Azure subscription and an **existing resource group** in the intended region.
2. Azure CLI installed and authenticated to the intended subscription (`az account show`).
3. Permission to create/read the workspace and create the ACA environment. The identity also needs permission to retrieve workspace shared keys for this bootstrap flow.
4. Azure Container Apps CLI support installed/available (`az extension add --name containerapp` if required by the local CLI).
5. A selected workspace/environment name and review of Azure pricing, data location, access, and retention requirements.

Do not put workspace keys or other secrets in Git, command transcripts, tickets, or chat.

## Provision workspace if absent and create the ACA environment

The script is intentionally manual; it does not deploy automatically from GitHub Actions.

```bash
export AZURE_RESOURCE_GROUP="<existing-resource-group>"
export AZURE_LOCATION="<azure-region>"
export LOG_ANALYTICS_WORKSPACE_NAME="<project-workspace-name>"
export ACA_ENVIRONMENT_NAME="<project-aca-environment-name>"
bash infra/azure/bootstrap-monitoring.sh
```

The script:

1. verifies the active Azure CLI account and resource group;
2. reuses a workspace with the requested name in that resource group, or creates one with PerGB2018 pricing and 30-day Analytics retention;
3. retrieves the workspace ID and shared key at runtime;
4. creates an ACA environment configured for Log Analytics collection;
5. refuses to modify an existing ACA environment automatically.

If an ACA environment already exists, inspect its current logging destination first. Use Azure's supported environment update procedure only after confirming the intended workspace and reviewing impact. Do not delete/recreate an environment just to change monitoring without an approved migration/rollback plan.

## Enable Sentinel

After the workspace exists, onboard that same workspace in the Azure portal:

1. Open Microsoft Sentinel and choose **Create** / add the existing Log Analytics workspace.
2. Confirm the selected subscription, workspace, region, permissions, and pricing.
3. Configure analytics rules and incident assignment only after defining an accountable alert owner and escalation channel.

Sentinel onboarding is not performed by the bootstrap script. Verify Sentinel is connected to this exact workspace before claiming monitoring is active.

## Deploying app containers later

The repository currently has local-development Docker configurations. Before production ACA deployment, separately review production container build targets, image registry and provenance, health probes, ingress/authentication, secrets, database placement, TLS, scaling bounds, and rollback. Do not expose a public endpoint before authentication and security configuration are reviewed. Keep user health content and dataset records out of operational/security logs.

## Verification and acceptance evidence

After deployment, the operator should capture evidence outside the public source repository:

- subscription, region, resource group, workspace and ACA environment resource IDs;
- workspace retention, pricing/usage configuration, budget and alert configuration;
- ACA environment logging destination and a successful test event in the workspace;
- Sentinel workspace association, enabled data sources/rules, alert owner and escalation path;
- confirmation that test telemetry contains no user message, clinical, dataset, or secret content;
- a controlled alert exercise, triage record, false-positive review, and corrective-action owner.

Useful verification checks (run in the intended subscription):

```bash
az monitor log-analytics workspace show -g "$AZURE_RESOURCE_GROUP" -n "$LOG_ANALYTICS_WORKSPACE_NAME" --query '{id:id,location:location,retention:retentionInDays,sku:sku.name}'
az containerapp env show -g "$AZURE_RESOURCE_GROUP" -n "$ACA_ENVIRONMENT_NAME" --query '{id:id,location:location,logs:properties.appLogsConfiguration}'
```

These checks confirm resource configuration only; they do not prove alert coverage, operational review, or effective incident response. Test an innocuous application event and verify it arrives, then run an authorized alert exercise.

## Operational ownership

Before production, name a person/team for alert review, coverage hours, severity decisions, containment authority, provider escalation, and incident communications. Document review cadence and test the identify → assess → respond → monitor → improve loop. A configured workspace alone is not continuous monitoring.
