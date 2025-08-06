#!/bin/bash
echo "Deploying Durable Function..."
func azure functionapp publish archive-billing-func

echo "Deploying Terraform infra..."
cd infra/terraform
terraform init
terraform apply
