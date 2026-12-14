# zonecontrol

Cloudflare Zones Settings Automation using GitHub Actions

- Source: https://github.com/fabriziosalmi/zonecontrol
- Language: Python
- License: AGPL-3.0
- Topics: automation, cloudflare, cloudflare-api, cloudflare-dns, cloudflare-zone, cybersecurity, dnssec, domains, https, infrastructure-as-code, security, settings, tls13, waf, workflow, zones

# 🌐 ZoneControl (Cloudflare Zones Settings Automation)

Welcome to **Zonecontrol** (Cloudflare Zones Settings Automation, previously named Flared), a powerful, scalable, and fully automated solution for managing and applying your Cloudflare zone configurations across multiple domains. This tool allows you to define default configurations and customize settings for individual domains, all while leveraging Cloudflare’s robust API for performance, security, and caching management.

## 🚀 Project Summary

This project provides an **automated and centralized solution** to manage multiple Cloudflare domains (zones) using a **single YAML configuration file**. By defining your zone configurations in a declarative manner, you can easily apply settings such as SSL/TLS configurations, HTTP/3, caching rules, and performance optimizations across all your domains with a simple script.

### Key Features:
- **Multi-domain support** for scalable zone management.
- **Declarative YAML configuration** for easy adjustments.
- **CI/CD automation** with GitHub Actions or other pipelines.
- **Free plan compatibility** with Cloudflare’s most essential settings.

## ✨ Features Overview

### Core Features
- **Multi-Domain Support**: Manage multiple Cloudflare zones/domains from a single configuration file.
- **Default Configurations**: Define default settings that apply to all zones, with the ability to override them for specific domains.
- **Customization**: Tailor settings like SSL/TLS versions, HTTP/3, Rocket Loader, Brotli compression, caching, and more.
- **Free Plan Compatible**: Out-of-the-box support for Cloudflare's free plan settings.

### Automation and Security
- **API Token Security**: Securely handle Cloudflare API tokens via GitHub Secrets.
- **Automation**: Integrate with GitHub Actions or CI/CD tools for recurring updates.
- **Error Handling & Logging**: Comprehensive logging and robust error handling, ensuring unsupported configurations are skipped without breaking the workflow.
- **Version Control**: Automatically push updates to your repository for easy configuration tracking.

## 🛠️ How It Works

### 1. **Configuration**
Define all zone settings in a YAML file. Common configurations are placed under a `default` section, while customizations are made on a per-zone basis.

### 2. **Execution**
The script reads the configuration, applies settings using Cloudflare’s API, and commits any configuration updates back to your repository.

### 3. **Automation**
This setup works seamlessly with GitHub Actions (or any CI/CD tool) to automate the configuration process on a schedule or trigger.

## 📄 YAML Configuration Example

The configuration is written in YAML format for simplicity. Below is an example that defines default settings and customizations for specific domains.

[Cut here. The rest is in the README at the source.]
