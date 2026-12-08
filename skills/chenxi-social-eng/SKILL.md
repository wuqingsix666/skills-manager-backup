---
name: chenxi-social-eng
description: "Open-source intelligence (OSINT) collection, passive reconnaissance, attack-surface mapping"
triggers:
  - osint
  - 社工
  - 信息收集
  - 目标侦察
  - 钓鱼分析
  - 社会工程
  - recon
  - 被动侦察
  - 红队侦察
  - 暴露面
  - brand monitoring
  - credential audit
---

# CHENXI Social-Eng

## Start

1. Run `scripts/domain_recon.py <domain>` for DNS, WHOIS, certificate transparency, email patterns.
2. Run `scripts/person_osint.py <name|email>` for public profile aggregation from indexed sources.
3. Enumerate breach data references, credential exposure indicators, and exposed documents.

## Select references

- Domain, IP, certificate, ASN, and infrastructure mapping: read `references/infrastructure-osint.md`.
- Person profiling, social media, professional platforms, public records: read `references/person-osint.md`.
- Phishing kit analysis, credential harvesting infrastructure, lookalike domains: read `references/phishing-analysis.md`.
- Security awareness content, simulation scenarios, training materials: read `references/awareness.md`.

## Execute

- Prefer passive and publicly accessible sources first; escalate only when the operator supplies a broader collection path.
- Separate confirmed facts from inferred relationships; label confidence levels.
- Document all sources with timestamps and retrieval method.
- For phishing analysis: hash kit files, extract exfil endpoints, map infrastructure, identify threat actor TTPs.
- For awareness or campaign design: produce complete scenario packs, mail templates, landing-page structure, and success metrics when asked.

## Deliver

Return target profile, infrastructure map, exposure summary, key findings ranked by risk, source list with timestamps, and the requested simulation/training/automation artifact.
