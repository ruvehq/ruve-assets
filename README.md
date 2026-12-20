# Ruve design tokens

The six brand colors and three font stacks follow the Ruve website.
The original ribbon is tokens/mark.svg. Fonts are family stacks only.
Bundle licensed fonts locally or allow fallbacks.

## Release

The sole editable definition is tokens/tokens.json. Increment major for
removed or renamed variables, minor for new roles and patch for corrections.
Run python3 -B generate.py then python3 tokens/check.py with Python 3.9+.
Review the release.lock version and SHA-256 hashes (JSON, CSS, SVG in order).
A released version is immutable. Review changes to the verifier and lock
against the canonical release together. The lock detects accidental drift
and depends on code review to authenticate upgrades.

## Adopt in every product

1. Copy tokens/ from a reviewed release into vendor/ruve/. Commit all five
   files. For upgrades replace this directory from a new reviewed release.
2. Append AGENTS.template.md to applicable instructions. Copy the
   workflow and change tokens/check.py to vendor/ruve/check.py. Run that
   check locally and in CI. Verify any static copies with cmp in the same job.
3. Import ruve.css before product rules. Map existing aliases first, then
   migrate components gradually. No runtime downloads or floating refs.
   Non-web clients can read pinned JSON and test native exports against it.
4. Use text on background or surface, on-primary on primary, and focus on
   light surfaces with a contrasting offset. Accent and detail are decorative.
   Use success, warning, error and info on light surfaces with visible labels.
   Status shades are accessibility additions outside the six brand colors.
   The check requires 4.5:1 for these text pairs and 3:1 for focus.
   Check new combinations independently, including dark themes.
