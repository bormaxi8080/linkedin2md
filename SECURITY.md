# Security and privacy reports

For accidental personal-data exposure or a security issue, use [private vulnerability reporting](https://github.com/bormaxi8080/linkedin2md/security/advisories/new) or contact the maintainer privately through the [contact options on the profile](https://github.com/bormaxi8080#contact--support). Provide the affected version or commit, the path and a short description. Do not send the original records, contact details, private links or credentials. Use a fictional reproduction where possible.

Do not post personal records in a public issue. If exposure occurs, restrict further sharing promptly, review previous commits and copies, and follow [GitHub’s removal guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) when applicable.

## Maintainer checklist

Keep private vulnerability reporting, dependency graph, Dependabot alerts and security updates enabled. Check CodeQL results and review dependency pull requests before merging. Keep secret scanning and push protection enabled where available. These checks cannot identify every personal record.

Protect main against deletion and force pushes. Require an up-to-date pull request and the five checks in [the release process](VERSIONING.md). Block updates and deletions of tags matching `v*`. Recheck repository settings after changing workflow names or transferring the project.

## Pillow in the optional PDF export

On 2026-12-24 we reviewed [GHSA-rr9w-vmjp-9cg9](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9)
for Pillow 13.0.0 with fpdf2 2.9.0. The installed package is affected. The
reported crash requires integer division or modulo in Pillow's ImageMath.
We found no path to those operations in the current converter.

`publish` copies photo attachments as bytes. It passes resume text to
`pdf_export.render`, which draws text with a local font. The PDF integration
test converts a profile with a photo in a fresh Python process and checks
that neither ImageMath nor its native module loads. This assessment covers
only linkedin2md. Other applications using the same environment need their
own review. Reassess before adding image processing or changing PDF dependencies.

The audit warns for this single advisory until midnight UTC at the start of 2027-01-23.
It blocks again if PyPI lists a fix or a different latest stable release,
the converter, renderer, integration test or dependency lock changes, or
another active advisory appears. Wheel hashes and the inventory remain
mandatory. Upgrade Pillow and remove the exception when a fix is available.
