# azure-billing-cost-optimizer
Cost-optimized serverless billing architecture using Azure tiered storage

## 🔍 Problem Statement

- Azure serverless system storing 2M+ billing records in Cosmos DB (~600GB)
- Read-heavy workload
- Records older than 3 months are rarely accessed
- Goal: Optimize cost with **no API changes**, **no data loss**, **no downtime**

---

## Solution Overview

We implement a **multi-tiered storage architecture**:

| Tier       | Platform                  | Purpose                           |
|------------|---------------------------|-----------------------------------|
| Hot Tier   | Azure Cosmos DB           | Recent data (< 3 months)          |
| Cold Tier  | Azure Data Lake / Blob    | Archived data (> 3 months)        |
| Index Tier | Azure Table / Cosmos DB   | Metadata of cold records          |
| Cache      | Azure Redis (Optional)    | Speed up repeated cold reads      |

---

## Key Features

- **Durable Function Archival Pipeline** with retries and orchestration
- **Cold Index Table** to locate archived data fast
- **Optional caching** with Redis for sub-second cold reads
- **Parquet support** in Blob for analytics-friendly storage
- **Rehydration endpoint** to restore cold records back into hot tier

---

## Repository Structure

azure-billing-cost-optimizer/
├── README.md
├── architecture/
│ └── diagram.png
├── functions/
│ ├── durable-archive-orchestrator.py
│ ├── cold-read-proxy.py
│ ├── rehydrate-endpoint.py
├── infra/
│ ├── terraform/
│ │ └── main.tf
├── docs/
│ └── ChatGPT_Conversation.md
├── scripts/
│ └── deploy_pipeline.sh


---

## Technologies Used

- Azure Cosmos DB
- Azure Blob / Data Lake Storage
- Azure Durable Functions
- Redis (optional)
- Terraform / Bicep
- Application Insights

---

## Monitoring

- App Insights logging
- Alerts on archival failures and fallback reads
- Dashboards for RU/s, blob growth, and cache hits

---

## Testing

- Simulated fallback reads
- Chaos tests on Blob availability
- Load tests for cold reads

---

## Notes

- No changes to existing read/write APIs
- Zero downtime archival
- Easy rollback via rehydration

---

