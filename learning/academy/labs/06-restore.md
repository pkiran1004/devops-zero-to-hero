# Lab 06: Backup and restore

Run `python3 learning/academy/examples/restore.py` from repo root. Script uses a temporary directory, creates SQLite sample records, backs up to a separate file, deletes a record from source to model data loss, restores backup to a new DB, checks integrity and verifies count. It prints measured restore time; a real RTO includes detection, decision, provisioning, validation and service recovery. RPO depends on backup timestamp and writes since it. Extension: record a backup timestamp, create newer writes, restore and count lost writes. Never use production data.
