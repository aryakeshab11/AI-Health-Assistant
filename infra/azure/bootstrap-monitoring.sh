#!/usr/bin/env bash
# Provision a minimal Log Analytics workspace and ACA environment for the project.
# Run only after reviewing Azure pricing, subscription, region, and access scope.
set -euo pipefail
set +x

: "${AZURE_RESOURCE_GROUP:?Set AZURE_RESOURCE_GROUP to an existing resource group}"
: "${AZURE_LOCATION:?Set AZURE_LOCATION (for example eastus)}"
: "${LOG_ANALYTICS_WORKSPACE_NAME:?Set LOG_ANALYTICS_WORKSPACE_NAME}"
: "${ACA_ENVIRONMENT_NAME:?Set ACA_ENVIRONMENT_NAME}"

if ! command -v az >/dev/null 2>&1; then
  echo "Azure CLI (az) is required." >&2
  exit 1
fi

az account show --only-show-errors >/dev/null
az group show --name "$AZURE_RESOURCE_GROUP" --only-show-errors >/dev/null

if az monitor log-analytics workspace show \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --workspace-name "$LOG_ANALYTICS_WORKSPACE_NAME" \
  --only-show-errors >/dev/null 2>&1; then
  echo "Using existing workspace: $LOG_ANALYTICS_WORKSPACE_NAME"
else
  echo "Creating Log Analytics workspace: $LOG_ANALYTICS_WORKSPACE_NAME"
  az monitor log-analytics workspace create \
    --resource-group "$AZURE_RESOURCE_GROUP" \
    --workspace-name "$LOG_ANALYTICS_WORKSPACE_NAME" \
    --location "$AZURE_LOCATION" \
    --sku PerGB2018 \
    --retention-time 30 \
    --only-show-errors >/dev/null
fi

if az containerapp env show \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --name "$ACA_ENVIRONMENT_NAME" \
  --only-show-errors >/dev/null 2>&1; then
  echo "ACA environment '$ACA_ENVIRONMENT_NAME' already exists. Not changing its logging configuration automatically." >&2
  echo "Inspect it and follow docs/security/AZURE_ACA_SENTINEL_SETUP.md to attach or verify the workspace." >&2
  exit 2
fi

workspace_id=$(az monitor log-analytics workspace show \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --workspace-name "$LOG_ANALYTICS_WORKSPACE_NAME" \
  --query customerId --output tsv --only-show-errors)
workspace_key=$(az monitor log-analytics workspace get-shared-keys \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --workspace-name "$LOG_ANALYTICS_WORKSPACE_NAME" \
  --query primarySharedKey --output tsv --only-show-errors)

if [[ -z "$workspace_id" || -z "$workspace_key" ]]; then
  echo "Could not obtain workspace logging credentials." >&2
  exit 1
fi

# Azure Container Apps requires the workspace shared key at environment creation.
# Do not enable shell tracing or run this on a shared/untrusted workstation.
az containerapp env create \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --name "$ACA_ENVIRONMENT_NAME" \
  --location "$AZURE_LOCATION" \
  --logs-workspace-id "$workspace_id" \
  --logs-workspace-key "$workspace_key" \
  --only-show-errors >/dev/null
unset workspace_key

echo "Created ACA environment with Log Analytics destination."
echo "Next: onboard the workspace to Microsoft Sentinel and deploy app containers using the setup guide."
