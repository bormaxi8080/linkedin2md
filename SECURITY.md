# Security and privacy reports

For accidental personal-data exposure or a security issue, use [private vulnerability reporting](https://github.com/bormaxi8080/linkedin2md/security/advisories/new) or contact the maintainer privately through the [contact options on the profile](https://github.com/bormaxi8080#contact--support). Provide the affected version or commit, the path and a short description. Do not send the original records, contact details, private links or credentials. Use a fictional reproduction where possible.

Do not post personal records in a public issue. If exposure occurs, restrict further sharing promptly, review previous commits and copies, and follow [GitHub’s removal guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) when applicable.

## Maintainer checklist

Keep private vulnerability reporting, dependency graph, Dependabot alerts and security updates enabled. Check CodeQL results and review dependency pull requests before merging. Keep secret scanning and push protection enabled where available. These checks cannot identify every personal record.

Protect main against deletion and force pushes. Require an up-to-date pull request and the five checks in [the release process](VERSIONING.md). Block updates and deletions of tags matching `v*`. Recheck repository settings after changing workflow names or transferring the project.
