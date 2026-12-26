---
number: 259
id: supabase/each-subscription-has-a-name-and-a-watched-status
title: Give each subscription its own name and watch its status
kind: rule
summary: Each component instance opens its realtime channel under a unique name, watches its status, and removes the channel on unmount.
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
- handle the status callback: log an error, a timeout or an unexpected close. If the client library
  retries by itself, as Supabase's does after an error or a timeout, do not add a second retry; open a
  new channel only after an unexpected close;
- load the data again once the channel is back, because events sent in between are lost;
- remove the channel when the component goes away, and do not reconnect after that.

## Why

The client returns the existing channel when the name is already in use. Two components then share
one, and the first to close it silences the other. A connection that dropped gives no error on the
page: the data simply stops changing.

## Notes

Not reconnecting after the component's own removal was added in extraction, because a removal also
reports the channel as closed.

Corrected in review (2026-12-23): the source reconnects by hand after an error or a timeout as well. The
client's code already rejoins in those cases. Loading the data again was added.

## Further reading

- [Supabase: silent disconnections](https://supabase.com/docs/guides/troubleshooting/realtime-handling-silent-disconnections-in-backgrounded-applications-592794):
  why a tab in the background loses its connection, and how to notice.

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
