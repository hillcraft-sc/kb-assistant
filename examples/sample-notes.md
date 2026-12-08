# Sample source notes

Paste this into your AI along with the prompt below it to reproduce `sample-article.html`.

**Prompt:** Write a ServiceNow KB article from these notes. Audience: end users. Type: how-to.

## Notes

Password self-service reset

- Users reset their own password on the self-service portal. I don't have the portal URL yet.
- You must have enrolled in MFA before you forgot the password, or this won't work.
- Steps: open the portal, click "Forgot password", enter your username, enter the code from your
  authenticator app, choose a new password, then sign in with it.
- Password rules: at least 14 characters, and you can't reuse any of your last 10 passwords.
- If you never enrolled in MFA, contact the service desk. I don't have their phone number.
- The account locks after 5 failed sign-in attempts and unlocks by itself after 30 minutes.
