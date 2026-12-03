$ErrorActionPreference = "Stop"
docker build -t auth-service:local ./auth-service
docker build -t catalog-service:local ./catalog-service
