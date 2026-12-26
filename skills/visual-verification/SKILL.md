---
name: visual-verification
description: Verify a user interface by rendering real states, capturing screenshots and checking layout, contrast, theme precedence and interactive reachability against its design specification. Use before merging UI changes or when layout, clipping or visual regressions could slip past headless logic tests.
metadata:
  kind: instruction
  surface: skill
---
# Visual verification

Logic tests and DOM assertions can pass while text clips behind a title
bar, controls overflow a narrow pane or dark mode drops below readable
contrast. Use this skill to inspect what a person actually sees across
the states, themes and viewport sizes a change can reach. If a change
affects no rendered interface, skip this method and test the behavioral
contract directly.

Under the [role limits](execution.json), `HELP_HUMAN`, `HELPS_HUMANS`,
`WORKING_ITEMS` and `TASK` may execute visual verification and report
evidence within their assignment. A visual check supplies empirical
evidence at one revision; it does not replace acceptance by the owner or
independent review.

## Gather the starting inputs

Start from the exact commit under check, the product's design system
specification (such as `docs/DESIGN.md`, token definitions or host skin
contract) and the affected user journeys. Check that the built artifact
or dev server reflects the exact revision being verified rather than a
stale cache or pre-built bundle.

Identify the minimum matrix of conditions where visual defects actually
appear:

- **Themes and overrides:** light mode, dark mode and any host-selected
  theme or font override the product must yield to.
- **Window sizes and chrome:** default desktop size, minimum supported
  width and height, maximized/tall viewports, and native title-bar or
  panel chrome offsets.
- **Content extremes:** empty state, dense real-scale tables or long
  labels, error banners, modals and active selection states.

## Render and inspect the real surface

Drive the real rendered application (browser or desktop WebView) rather
than a mocked DOM stub. Capture screenshots tied to the examined commit,
exercise primary interactive controls in the rendered view where reach
could be obscured, and inspect the captures directly alongside the
governing tokens and layout rules.

Check each consequential failure class:

| Defect class | What to check in the rendered view | What logic tests often miss |
|---|---|---|
| **Clipping and chrome offset** | Headers, footers, scroll containers and window chrome leave full content height usable | Configured window height includes the title bar, losing 24–36 px at the bottom |
| **Overflow and wrapping** | Toolbars, action groups, chips and long identifiers wrap or scroll cleanly without hiding controls | Sibling controls pushed off-screen or overlapping on narrower panes |
| **Contrast and semantic tokens** | Primary, muted, badge and error text stay legible across light, dark and custom themes; single-meaning tokens are not overloaded | Hard-coded colours that pass in light mode but disappear in dark mode |
| **State and control visibility** | Focus rings, errors, disabled states and fallback actions remain visible and reachable | Styling rules that accidentally conceal a host badge or approval prompt |

For example, if a stylesheet maps a warning badge to the interactive
focus accent, DOM or logic assertions for badge presence still pass
while operators misread a stale warning as the active selection.
Checking rendered screenshots against the token contract catches the
collision before merge.

## What following this method can still miss

Static screenshots at fixed viewport sizes do not prove smooth scroll
behavior, keyboard focus order, transparent-overlay or `pointer-events`
click interception, animation jank, screen-reader semantics or native OS
font rendering differences between Linux headless Chromium and macOS
WebKit/desktop builds. Name which platform rendered the screenshots and
what remains unverified (such as native window chrome, hit-testing or
live user data scale).

## Record evidence and handle interruption

Report the exact commit SHA, rendering environment (OS, browser/WebView
and viewport dimensions), states inspected, any defects found and
repaired, and what could not be rendered. Keep scratch screenshots
outside the repository (and delete any saved inside the working tree)
before finishing unless the repository explicitly retains them. When
used alongside [conduct-independent-review](../conduct-independent-review/SKILL.md),
the reviewer inspects the rendered change at the reviewed commit rather
than relying on the author's summary alone. If verification stops early,
record which states were inspected, which remain unrendered and who
decides whether to hold merge.
