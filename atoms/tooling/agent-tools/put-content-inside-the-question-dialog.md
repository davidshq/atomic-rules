---
number: 380
id: tooling/put-content-inside-the-question-dialog
title: Put the content to decide on inside the question dialog
kind: rule
summary: When asking for a decision with the question tool, show the content, such as before and after, inside the dialog, never only in chat text before it.
scope: universal
tags: [questions, tools]
related:
  - tooling/ask-in-chat-when-the-question-tool-is-missing
status: draft
---

## Rule

When you ask the user to approve or choose something with the structured question tool, put what they are
deciding on inside the dialog: the diff, the before and after, or the text itself. Never leave it only in
chat text written before the dialog.

- If the tool has a preview field, give each option a preview of its own result. For an edit, that is the
  text before and after.
- If it has none, put the content in the question text.
- Apply only what the user picked.

## Why

The dialog can hide the chat text written before it. The user is then asked to approve something they
cannot see, and has to guess or close the dialog to look.

## Seen in practice

An agent showed a diff in chat and then opened a dialog asking whether to apply it. The dialog hid the
diff, and the user could not see what they were approving.

## In other rule sets

- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/blob/1d2fa0359d54fa43430476b8b444ca40ba6b341a/skills/ce-setup/references/communication.md#L8)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/3c761b60f7ef4c27c8254692b7138b63ff9a90df/.opencode/skills/impeccable/reference/overdrive.md#L17)

## Sources

```yaml
- repo: local
  commit: none
  path: the agent's memory
  locator: put-content-inside-question-dialogs
  origin: user
  backed_by: incident
  date: 2026-12-21
```
