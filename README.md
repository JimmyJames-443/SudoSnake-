SudoSniffer: Automated Sudo Session & Configuration Auditor
---
SudoSniffer is a high-performance, lightweight Python utility designed for Local Privilege Escalation (LPE) research. It automates the discovery of active sudo session tokens, misconfigured NOPASSWD directives, and privileged group memberships during authorized security assessments.
The tool follows a tiered discovery logic to identify the path of least resistance to root access:
Session Hijacking: Leverages sudo -n -v to perform a non-interactive probe of the credential cache. If a valid timestamp exists, the tool initiates a subshell hijack.
Policy Analysis: Audits the sudoers policy for NOPASSWD exceptions that allow specific binaries to bypass authentication.
Contextual Enumeration: Identifies high-value group memberships (e.g., wheel, sudo, docker) that indicate a high probability of successful escalation.
Vulnerability Profiling: Fingerprints the sudo version to cross-reference against known CVEs (e.g., CVE-2021-3156).
 ---
 it is a direct execution tool ,
but
 For environments where disk-writing is restricted or monitored, use the Base64 one-liner:
python3 -c "import base64; exec(base64.b64decode('BASE64_STRING_HERE'))"
