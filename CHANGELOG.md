# Changelog

## 0.1.19 - Stable - 2026-12-23

- Center the first Renamer window over the invoking Blender window on Windows.
- Reuse and focus the existing Renamer window on repeated launches without
  changing its position or creating extra windows.
- Owner-approved release. Runtime, GUI and Undo/Redo checks passed on Windows
  Blender 5.2.5 LTS (`5f2fd03c4701`).

## 0.1.18 - Stable - 2026-12-21

- Add a bottom gap, divider, and Blender Output Properties heading after all Object Renamer inputs, information, and the Rename Objects button. This separates the tool from Blender's built-in Format and output panels.
- Implement the footer in the vendored shared Properties panel; sidebar layouts are unaffected. Naming behavior, window ownership, and source-context handling are unchanged.
- Owner approved the tested 0.1.18 ZIP as stable after reporting that the popup looks great. Preserve stable 0.1.17 for rollback; generated development builds remain in ignored dist/.
