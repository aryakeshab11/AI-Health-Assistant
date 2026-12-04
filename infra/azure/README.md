# Azure Container Apps and Sentinel bootstrap

This folder contains a manually run, cost-conscious bootstrap for the project's initial Azure monitoring architecture. Review `docs/security/AZURE_ACA_SENTINEL_SETUP.md` before use.

The script can create/reuse the specified Log Analytics workspace and create one ACA environment connected to it. It does not deploy the application, enable Sentinel, create alert rules, or prove that monitoring is operational. Azure usage charges may apply.
