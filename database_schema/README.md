# Database documentation

`schema.sql` reconstructs the historical PostgreSQL table definitions and column migrations from `db.py:init_db`. It contains no records or credentials. Logical joins include students.id to student_id and ai_interactions.id to llm_evaluations.ai_interaction_id; the original DDL does not declare foreign keys for these links.

`export_data_dictionary.csv` is a field-only projection of the November 7 research export dictionary; counts and uniqueness statistics are omitted. It documents the later export format, not the June physical schema. Later export tables (including learner_attempts) must not be inferred to exist in the historical DDL.
