-- PostgreSQL DDL reconstructed from db.py:init_db at 7a21b461763ea4dc5c22f9af6e486e6730e4c0dd
-- No records. Logical links are not added as foreign-key constraints.
CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            participant_code TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            email TEXT,
            institution TEXT,
            academic_level TEXT,
            prior_python_level INTEGER DEFAULT 1,
            prior_quantum_level INTEGER DEFAULT 0,
            study_group TEXT,
            password_hash TEXT,
            created_at TEXT,
            last_login_at TEXT,
            is_active INTEGER DEFAULT 1
        );

CREATE TABLE IF NOT EXISTS password_reset_tokens (
            id SERIAL PRIMARY KEY,
            student_id INTEGER NOT NULL,
            token_hash TEXT UNIQUE NOT NULL,
            created_at TEXT,
            expires_at TEXT,
            used_at TEXT
        );

CREATE TABLE IF NOT EXISTS test_attempts (
            id SERIAL PRIMARY KEY,
            student_id INTEGER NOT NULL,
            attempt_type TEXT NOT NULL,
            score REAL NOT NULL,
            correct_count INTEGER NOT NULL,
            total_count INTEGER NOT NULL,
            answers_json TEXT NOT NULL,
            per_concept_json TEXT NOT NULL,
            created_at TEXT,
            UNIQUE(student_id, attempt_type)
        );

CREATE TABLE IF NOT EXISTS lesson_progress (
            id SERIAL PRIMARY KEY,
            student_id INTEGER NOT NULL,
            lesson_id TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            reflection_text TEXT,
            updated_at TEXT,
            UNIQUE(student_id, lesson_id)
        );

CREATE TABLE IF NOT EXISTS ai_interactions (
            id SERIAL PRIMARY KEY,
            student_id INTEGER NOT NULL,
            module TEXT,
            concept TEXT,
            task TEXT,
            prompt TEXT,
            response TEXT,
            mode TEXT,
            provider TEXT,
            model TEXT,
            diagnostic TEXT,
            created_at TEXT
        );

CREATE TABLE IF NOT EXISTS llm_evaluations (
            id SERIAL PRIMARY KEY,
            ai_interaction_id INTEGER NOT NULL,
            evaluator_username TEXT,
            conceptual_accuracy INTEGER,
            answer_relevance INTEGER,
            pedagogical_clarity INTEGER,
            scaffolding_quality INTEGER,
            qiskit_alignment INTEGER,
            reflection_support INTEGER,
            personalization INTEGER,
            overall_comment TEXT,
            created_at TEXT,
            UNIQUE(ai_interaction_id)
        );

CREATE TABLE IF NOT EXISTS survey_responses (
            id SERIAL PRIMARY KEY,
            student_id INTEGER UNIQUE NOT NULL,
            responses_json TEXT NOT NULL,
            open_feedback_json TEXT NOT NULL,
            created_at TEXT
        );

CREATE TABLE IF NOT EXISTS question_responses (
            id SERIAL PRIMARY KEY,
            student_id INTEGER NOT NULL,
            attempt_type TEXT NOT NULL,
            question_id TEXT NOT NULL,
            concept TEXT NOT NULL,
            question_text TEXT,
            cognitive_level TEXT,
            selected_index INTEGER,
            selected_answer TEXT,
            correct_index INTEGER,
            correct_answer TEXT,
            is_correct INTEGER NOT NULL,
            explanation TEXT,
            created_at TEXT,
            UNIQUE(student_id, attempt_type, question_id)
        );

CREATE TABLE IF NOT EXISTS consent_records (
            id SERIAL PRIMARY KEY,
            student_id INTEGER NOT NULL,
            consent_text TEXT NOT NULL,
            consent_version TEXT DEFAULT 'v1',
            created_at TEXT
        );

CREATE TABLE IF NOT EXISTS events_log (
            id SERIAL PRIMARY KEY,
            student_id INTEGER,
            actor_role TEXT NOT NULL,
            event_type TEXT NOT NULL,
            event_detail TEXT,
            created_at TEXT
        );

CREATE TABLE IF NOT EXISTS adaptive_recommendations (
            id SERIAL PRIMARY KEY,
            student_id INTEGER UNIQUE NOT NULL,
            weak_concepts_json TEXT NOT NULL,
            recommended_lessons_json TEXT NOT NULL,
            created_at TEXT
        );

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS latency_ms INTEGER;

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS response_word_count INTEGER;

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS student_input_language TEXT;

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS response_language TEXT;

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS error_type TEXT;

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS is_fallback_used INTEGER DEFAULT 0;

ALTER TABLE test_attempts ADD COLUMN IF NOT EXISTS locked INTEGER DEFAULT 1;

ALTER TABLE test_attempts ADD COLUMN IF NOT EXISTS app_version TEXT;

ALTER TABLE survey_responses ADD COLUMN IF NOT EXISTS locked INTEGER DEFAULT 1;

ALTER TABLE survey_responses ADD COLUMN IF NOT EXISTS app_version TEXT;

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS app_version TEXT;

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS prompt_template_version TEXT;

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS lesson_id TEXT;

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS activity_id TEXT;

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS selected_text TEXT;

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS student_usefulness_rating INTEGER;

ALTER TABLE ai_interactions ADD COLUMN IF NOT EXISTS student_ai_feedback TEXT;
