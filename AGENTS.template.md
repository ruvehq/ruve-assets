
## Shared Ruve design

Every visual change must use ruvehq/ruve-assets via vendor/ruve/ruve.css.
Prefer --ruve-* semantic roles. Preserve the isometric block r and supply text for statuses.
Do not edit vendor/ruve, duplicate palette values or load remote tokens.
Run python3 vendor/ruve/check.py before handoff and test the rendered UI.
Upgrade only by copying the complete tokens directory from a reviewed immutable
release into vendor/ruve and reviewing release.lock and any local asset copies.
Keep the mark terracotta (#C4542D) on every background. Only the lettering may switch for contrast.
