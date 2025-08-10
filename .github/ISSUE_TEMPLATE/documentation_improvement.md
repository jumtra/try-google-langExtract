---
name: Documentation Improvement
about: Suggest an improvement to the documentation
labels: 'documentation'
assignees: ''
---

## What part of the documentation needs improvement?

Specify the file or section of the documentation.
**Example:** The "Getting Started" section in `README.md`, specifically step 3 "Install Python dependencies".

## Describe the improvement you'd like

A clear and concise description of what you want to happen.
**Example:** Step 3 currently says "uv sync". It would be helpful to add a note that `uv` needs to be installed first if it's not already available globally or via `nix develop`. Perhaps a command like `pip install uv` or a link to `uv` installation instructions.

## Additional context

Add any other context or screenshots about the documentation improvement here.
**Example:** I encountered an error "command not found: uv" when trying to run `uv sync` for the first time, as I wasn't using the Nix environment.