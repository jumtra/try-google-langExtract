---
name: Pull Request
about: Propose changes to the codebase
labels: ''
assignees: ''
---

## Description

Clearly and concisely describe the changes in this pull request.
**Example:** This PR fixes the bug where users could not submit the contact form due to a missing API endpoint. It adds the `/api/contact` endpoint and integrates it with the frontend form submission.

## Related Issue(s)

Link to any related issues (e.g., `Closes #123`, `Fixes #456`).
**Example:** Closes #42 (Contact form submission failing)

## Type of change

- [x] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Refactor (code improvement without changing external behavior)
- [ ] Documentation update
- [ ] Other (please describe):

## How Has This Been Tested?

Please describe the tests that you ran to verify your changes. Provide instructions so we can reproduce. Please also list any relevant configuration details.
**Example:**
1.  **Unit Tests:** Ran `pytest tests/` and all tests passed.
2.  **Manual Testing:**
    *   Started the local server (`make run`).
    *   Navigated to `/contact` page.
    *   Filled out the form with valid data.
    *   Clicked "Submit".
    *   Verified that a success message appeared and the form data was correctly received in the backend logs.

## Checklist:

- [x] My code follows the style guidelines of this project
- [x] I have performed a self-review of my own code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [x] I have made corresponding changes to the documentation (if applicable)
- [x] My changes generate no new warnings
- [x] I have added tests that prove my fix is effective or that my feature works
- [x] New and existing unit tests pass locally with my changes
- [ ] Any dependent changes have been merged and published in downstream modules