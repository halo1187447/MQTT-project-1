# MQTT Lab

A Docker Compose lab for MQTT security: attacks and countermeasures at four
security levels, from an insecure baseline (C0) to a hardened setup (C3).

Everything runs locally in an isolated Docker network.

## Requirements

- Docker Desktop (includes Docker Compose)

## Run the C0 baseline

```bash
docker compose up --build
```

You should see the sensor publishing to `home/kitchen/temp` and the dashboard
printing each message it receives. Stop with `Ctrl+C`, then `docker compose down`.

## Profiles

| Profile | Description | Status |
|---|---|---|
| C0 | No authentication, no TLS, no ACLs | In progress |
| C1 | Username and password | Planned |
| C2 | TLS | Planned |
| C3 | mTLS, ACLs, limits, flow control, payload signing | Planned |
j
