# Microservices E-commerce

This repository is the starting point for a future e-commerce platform built with microservices. Local infrastructure is kept under `infrastructure/`, while development and smoke-test scripts are under `scripts/`.

## Local Azure Service Bus emulator

The repository includes a Docker Compose setup for the [Azure Service Bus emulator](https://learn.microsoft.com/azure/service-bus-messaging/overview-emulator). It runs the emulator together with Azure SQL Edge, which is required by the emulator.

### Prerequisites

- Docker Desktop with Docker Compose
- Python 3.10 or later, if you want to run the test scripts

### Start the emulator

From the repository root, create the local environment file:

```powershell
Copy-Item infrastructure/servicebus-emulator/.env.example infrastructure/servicebus-emulator/.env
```

Review the generated `.env` and replace `MSSQL_SA_PASSWORD` with a strong local-only password. Never commit `.env` or any file containing real credentials.

Start the containers:

```powershell
docker compose --env-file infrastructure/servicebus-emulator/.env -f infrastructure/servicebus-emulator/docker-compose.yml up -d
```

The emulator exposes:

- AMQP: `localhost:5672`
- Management endpoint: `http://localhost:5300`

The current `Config.json` creates the following entities in the `sbemulatorns` namespace:

- Queue: `pagos-retry-queue`
- Topic: `orden-creada`
  - Subscription: `inventario-sub`
  - Subscription: `notificaciones-sub`

The configuration is mounted into the emulator container and can be changed in `infrastructure/servicebus-emulator/Config.json`. Restart the stack after configuration changes:

```powershell
docker compose --env-file infrastructure/servicebus-emulator/.env -f infrastructure/servicebus-emulator/docker-compose.yml down
docker compose --env-file infrastructure/servicebus-emulator/.env -f infrastructure/servicebus-emulator/docker-compose.yml up -d
```

### Run the Python smoke tests

Install the test dependency:

```powershell
python -m pip install -r scripts/requirements.txt
```

Set the emulator connection string for the current PowerShell session. The emulator credential is for local development only:

```powershell
$env:SERVICEBUS_CONNECTION_STRING = "Endpoint=sb://localhost;SharedAccessKeyName=RootManageSharedAccessKey;SharedAccessKey=SAS_KEY_VALUE;UseDevelopmentEmulator=true;"
```

Run the publish and consume examples:

```powershell
python scripts/test_publish.py
python scripts/test_consume.py
```

The scripts use the `orden-creada` topic and the `notificaciones-sub` subscription. Update `SUBSCRIPTION_NAME` in `scripts/test_consume.py` to test `inventario-sub`.

Stop the emulator when it is no longer needed:

```powershell
docker compose --env-file infrastructure/servicebus-emulator/.env -f infrastructure/servicebus-emulator/docker-compose.yml down
```

## Secret-handling guidelines

- Commit `.env.example`, never `.env`.
- Keep production connection strings, passwords, tokens, certificates, and private keys in a secret manager or deployment environment.
- Do not place credentials directly in source code, `Config.json`, documentation, or test fixtures.
- If a secret is accidentally committed, rotate it immediately; removing it in a later commit does not remove it from Git history.
