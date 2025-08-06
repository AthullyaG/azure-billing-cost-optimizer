ChatGPT Conversation - Azure Cost Optimization 
Overview
This document captures the technical interaction with ChatGPT to design a cost-efficient Azure billing record system. Athullya led the design with precise problem framing, leveraging LLMs to co-develop an architecture that is performant, resilient, and cost-optimized — all while maintaining zero downtime and preserving existing API contracts.

Me:
We use Azure Cosmos DB to store billing records for our service. It’s read-heavy, and old data isn’t accessed often. Over the years, storage cost has skyrocketed. How can I reduce costs efficiently without changing the API or losing data?

ChatGPT:
To reduce storage and RU cost on Cosmos DB without breaking API contracts:
Retain hot data (last 3 months) in Cosmos DB.
Archive cold data (older than 3 months) to Azure Blob or Data Lake.
Add a Unified Access Layer to support reads from both sources.
Use Azure Functions to migrate data in the background.
Would you like architecture diagrams and implementation code?

Me:
Yes. Include:
An architecture diagram
Code for data archival (Azure Function)
Unified data access logic
Cloud infra using Bicep
Use JSON for archived records and organize by customer ID and month.

ChatGPT:
Understood. Here’s the proposed architecture:

Client → Unified Access API
     ├── Cosmos DB (< 3 months)
     └── Azure Blob Storage (> 3 months)
         └── Optional: Redis (for caching cold reads)
For archival, I’ll use:
Time-based queries in Cosmos DB (timestamp field)
An idempotent archival function
Folder structure: customerId/YYYY-MM/recordId.json
Let’s handle late-arriving data and retry logic using Durable Functions and timestamps.

Me:
Copy-then-delete archival with retries
Resilient fallback reads
Cold data caching
Alerting on archival failure or high cold read latency
Also ensure:
No API contract change
No downtime
No data loss

ChatGPT:
Confirmed. The design ensures:
Seamless data transition using background jobs
Unified read logic to abstract source complexity
