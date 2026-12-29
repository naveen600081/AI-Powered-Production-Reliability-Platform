# AI-Powered Production Reliability & DevOps Capstone

> An end-to-end, production-grade reliability platform combining infrastructure-as-code, Kubernetes orchestration, synthetic load testing, OpenTelemetry observability, automated chaos drills, and a human-approved AI incident copilot.

![Status](https://img.shields.io/badge/status-in--progress-yellow)
![Budget](https://img.shields.io/badge/cloud--budget-%2425%2Fmo-blue)
![Focus](https://img.shields.io/badge/focus-SRE%20%7C%20DevOps%20%7C%20AI--Ops-green)

---

## 🎯 Project Goal

This repository documents the architecture, implementation, and operational runbooks for an **AI-Powered Production Reliability Platform** built from scratch on a strict **$25/month cloud budget**.

It is designed to bridge the gap between **performance engineering** (synthetic load generation, tail latency analysis, bottleneck isolation) and **modern cloud-native DevOps/SRE** (Linux internals, containers, Kubernetes, Terraform, CI/CD, and SLO-driven observability).

---

## 🏗️ Planned Architecture

```text
[ k6 Load Generator ] 
         │
         ▼
[ Target Microservice (Docker / Kubernetes) ] ──▶ [ AWS Infrastructure (Terraform) ]
         │
         ▼
[ OpenTelemetry Collector ] ──▶ [ Metrics / Logs / Traces Backend ]
         │
         ▼
[ SLO Burn-Rate Alerts ] ──▶ [ Python Automation & Human-Approved AI Incident Copilot ]