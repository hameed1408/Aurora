class DeviceSecurityAuditor:
    @staticmethod
    def audit_device(client_data=None):
        if client_data is None:
            client_data = {}

        score = 100
        checks = []
        recommendations = []

        # 1. HTTPS Connection Enforcement Check
        is_https = client_data.get('is_https', True)
        if is_https:
            checks.append({'category': 'Connection Security', 'status': 'PASS', 'title': 'Secure HTTPS Connection Active', 'weight': 15})
        else:
            score -= 15
            checks.append({'category': 'Connection Security', 'status': 'FAIL', 'title': 'Unencrypted HTTP Connection In Use', 'weight': 15})
            recommendations.append("Ensure you only access websites using HTTPS to protect your network traffic.")

        # 2. Browser & OS Security Check
        user_agent = client_data.get('user_agent', '')
        if 'Chrome' in user_agent or 'Firefox' in user_agent or 'Safari' in user_agent or 'Edg' in user_agent:
            checks.append({'category': 'Browser Security', 'status': 'PASS', 'title': 'Modern Secure Web Browser Detected', 'weight': 15})
        else:
            score -= 10
            checks.append({'category': 'Browser Security', 'status': 'WARNING', 'title': 'Outdated or Unrecognized Web Browser', 'weight': 10})
            recommendations.append("Update your browser to the latest version to receive security patches.")

        # 3. Password Strength Self-Assessment
        password_strength = client_data.get('password_strength', 'STRONG') # WEAK, MODERATE, STRONG
        if password_strength == 'STRONG':
            checks.append({'category': 'Account Security', 'status': 'PASS', 'title': 'Strong Master Password Habits', 'weight': 20})
        elif password_strength == 'MODERATE':
            score -= 10
            checks.append({'category': 'Account Security', 'status': 'WARNING', 'title': 'Moderate Password Complexity', 'weight': 10})
            recommendations.append("Upgrade passwords to at least 12 characters including symbols, numbers, and uppercase letters.")
        else:
            score -= 20
            checks.append({'category': 'Account Security', 'status': 'FAIL', 'title': 'Weak or Reused Passwords Detected', 'weight': 20})
            recommendations.append("Urgent: Change weak passwords immediately. Use a password manager to generate random passwords.")

        # 4. OS Update & Firewall Status (User-reported / Diagnostic)
        os_updated = client_data.get('os_updated', True)
        if os_updated:
            checks.append({'category': 'System Health', 'status': 'PASS', 'title': 'Operating System Security Updates Current', 'weight': 15})
        else:
            score -= 15
            checks.append({'category': 'System Health', 'status': 'FAIL', 'title': 'Pending System Security Updates', 'weight': 15})
            recommendations.append("Go to your computer/phone settings and install all pending OS security updates.")

        # 5. Antivirus & Firewall Active Check
        av_active = client_data.get('antivirus_active', True)
        if av_active:
            checks.append({'category': 'Endpoint Protection', 'status': 'PASS', 'title': 'Antivirus / Firewall Protection Active', 'weight': 20})
        else:
            score -= 20
            checks.append({'category': 'Endpoint Protection', 'status': 'FAIL', 'title': 'Antivirus or Firewall Disabled', 'weight': 20})
            recommendations.append("Enable Microsoft Defender or your installed antivirus software immediately.")

        # 6. Two-Factor Authentication (2FA) Status
        tfa_enabled = client_data.get('tfa_enabled', True)
        if tfa_enabled:
            checks.append({'category': 'Identity Protection', 'status': 'PASS', 'title': 'Two-Factor Authentication (2FA) Enabled', 'weight': 15})
        else:
            score -= 15
            checks.append({'category': 'Identity Protection', 'status': 'WARNING', 'title': 'Two-Factor Authentication Missing', 'weight': 15})
            recommendations.append("Turn on 2FA (Authenticator App or SMS OTP) for your email, bank, and social media accounts.")

        final_score = max(0, min(100, score))

        if final_score >= 80:
            health_verdict = "EXCELLENT"
            summary = "Your device digital safety score is EXCELLENT! Maintain these strong habits."
        elif final_score >= 50:
            health_verdict = "MODERATE"
            summary = "Your device safety score is MODERATE. Review the recommended security fixes below."
        else:
            health_verdict = "NEEDS_ATTENTION"
            summary = "ATTENTION REQUIRED: High-risk security vulnerabilities detected on your device environment."

        return {
            "health_score": final_score,
            "verdict": health_verdict,
            "summary": summary,
            "checks": checks,
            "recommendations": recommendations,
            "scope_disclaimer": "This audit evaluates browser connection security, environment privacy headers, and user-confirmed device settings. It does not scan your local disk without explicit user file uploads."
        }
