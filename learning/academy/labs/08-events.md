# Lab 08: Duplicate event delivery

Run `python3 learning/academy/examples/events.py`. Expect two distinct processed events and total 30 even though event A arrives twice. The example uses SQLite transaction and unique key; duplicates with changed payload should be rejected or audited in a real system. Discuss outbox/inbox, transaction boundaries, retries, dead-letter queues and idempotency retention. Extend with invalid input and a simulated transaction rollback.
