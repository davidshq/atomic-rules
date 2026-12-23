---
id: web/each-subscription-has-a-name-and-a-watched-status
title: Give each subscription its own name and watch its status
kind: rule
summary: Each component instance opens its realtime channel under a unique name, reconnects when the status reports an error, and removes the channel on unmount.
scope: stack
applies_to: [supabase]
tags: [realtime, hooks]
params: {}
requires: []
conflicts: []
related:
  - web/refetch-when-a-live-event-arrives
  - code/release-what-you-register
  - web/ids-are-unique-per-instance
enforced_by: []
status: draft
---

## Rule

In the one hook that opens realtime channels:

- build the channel name from the table, the event and an id for the instance (`useId`);
- handle the status callback: on an error, a timeout or an unexpected close, log it and reconnect;
- remove the channel when the component goes away, and do not reconnect after that.

## Why

The client returns the existing channel when the name is already in use. Two components then share
one, and the first to close it silences the other. A connection that dropped gives no error on the
page: the data simply stops changing.

## Notes

Not reconnecting after the component's own removal was added in extraction, because a removal also
reports the channel as closed.

## Sources

```yaml
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/dev/REALTIME_PATTERNS.md
  locator: Key Design Decisions; Connection Health
  origin: unknown
  backed_by: stated
- repo: davidshq/mac
  commit: 27dadf95e08d
  path: docs/best-practices/SUPABASE_BEST_PRACTICES.md
  locator: Monitor Real-time Subscription Health
  origin: unknown
  backed_by: stated
```
