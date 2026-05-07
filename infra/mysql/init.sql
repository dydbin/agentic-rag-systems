CREATE TABLE IF NOT EXISTS users (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255),
    display_name VARCHAR(255),
    status VARCHAR(50) NOT NULL DEFAULT 'ACTIVE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS user_profiles (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL UNIQUE,
    expertise_summary TEXT,
    preferred_language VARCHAR(50) DEFAULT 'ko',
    personal_system_prompt TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_user_profiles_user
        FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS documents (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL,
    title VARCHAR(255) NOT NULL,
    source_type VARCHAR(100) NOT NULL,
    storage_uri VARCHAR(500),
    status VARCHAR(50) NOT NULL DEFAULT 'UPLOADED',
    summary TEXT,
    tags JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_documents_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    INDEX idx_documents_user_status (user_id, status)
);

CREATE TABLE IF NOT EXISTS document_chunks (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    document_id BIGINT NOT NULL,
    user_id BIGINT NOT NULL,
    chunk_index INT NOT NULL,
    content TEXT NOT NULL,
    token_count INT,
    page_number INT,
    section_title VARCHAR(255),
    vector_store VARCHAR(50) NOT NULL DEFAULT 'qdrant',
    vector_collection VARCHAR(100) NOT NULL DEFAULT 'personal_knowledge_chunks',
    vector_id VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_document_chunks_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    CONSTRAINT fk_document_chunks_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    UNIQUE KEY uk_document_chunks_vector_id (vector_id),
    INDEX idx_document_chunks_document (document_id),
    INDEX idx_document_chunks_user (user_id)
);

CREATE TABLE IF NOT EXISTS chat_sessions (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL,
    title VARCHAR(255),
    status VARCHAR(50) NOT NULL DEFAULT 'ACTIVE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_chat_sessions_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    INDEX idx_chat_sessions_user_status (user_id, status)
);

CREATE TABLE IF NOT EXISTS chat_messages (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    session_id BIGINT NOT NULL,
    user_id BIGINT NOT NULL,
    role VARCHAR(50) NOT NULL,
    content TEXT NOT NULL,
    model_name VARCHAR(255),
    latency_ms INT,
    confidence DOUBLE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_chat_messages_session
        FOREIGN KEY (session_id) REFERENCES chat_sessions(id),
    CONSTRAINT fk_chat_messages_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    INDEX idx_chat_messages_session (session_id)
);

CREATE TABLE IF NOT EXISTS agent_runs (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL,
    session_id BIGINT,
    message_id BIGINT,
    query_text TEXT NOT NULL,
    workflow VARCHAR(100) NOT NULL,
    status VARCHAR(50) NOT NULL DEFAULT 'STARTED',
    selected_experts JSON,
    latency_ms INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_agent_runs_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_agent_runs_session
        FOREIGN KEY (session_id) REFERENCES chat_sessions(id),
    CONSTRAINT fk_agent_runs_message
        FOREIGN KEY (message_id) REFERENCES chat_messages(id),
    INDEX idx_agent_runs_user_created (user_id, created_at)
);

CREATE TABLE IF NOT EXISTS expert_runs (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    agent_run_id BIGINT NOT NULL,
    expert_name VARCHAR(100) NOT NULL,
    input_summary TEXT,
    output_summary TEXT,
    status VARCHAR(50) NOT NULL DEFAULT 'STARTED',
    confidence DOUBLE,
    latency_ms INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_expert_runs_agent_run
        FOREIGN KEY (agent_run_id) REFERENCES agent_runs(id),
    INDEX idx_expert_runs_agent (agent_run_id)
);

CREATE TABLE IF NOT EXISTS retrieval_logs (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    agent_run_id BIGINT NOT NULL,
    chunk_id BIGINT,
    document_id BIGINT,
    rank_position INT NOT NULL,
    score DOUBLE,
    retriever_name VARCHAR(100),
    query_variant TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_retrieval_logs_agent_run
        FOREIGN KEY (agent_run_id) REFERENCES agent_runs(id),
    CONSTRAINT fk_retrieval_logs_chunk
        FOREIGN KEY (chunk_id) REFERENCES document_chunks(id),
    CONSTRAINT fk_retrieval_logs_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    INDEX idx_retrieval_logs_agent (agent_run_id)
);

CREATE TABLE IF NOT EXISTS citations (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    message_id BIGINT NOT NULL,
    document_id BIGINT,
    chunk_id BIGINT,
    rank_position INT NOT NULL,
    score DOUBLE,
    quote_preview TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_citations_message
        FOREIGN KEY (message_id) REFERENCES chat_messages(id),
    CONSTRAINT fk_citations_document
        FOREIGN KEY (document_id) REFERENCES documents(id),
    CONSTRAINT fk_citations_chunk
        FOREIGN KEY (chunk_id) REFERENCES document_chunks(id),
    INDEX idx_citations_message (message_id)
);

CREATE TABLE IF NOT EXISTS user_feedback (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL,
    message_id BIGINT NOT NULL,
    rating INT,
    feedback_text TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_user_feedback_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_user_feedback_message
        FOREIGN KEY (message_id) REFERENCES chat_messages(id),
    INDEX idx_user_feedback_message (message_id)
);

CREATE TABLE IF NOT EXISTS prompt_templates (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT,
    name VARCHAR(255) NOT NULL,
    purpose VARCHAR(255),
    template TEXT NOT NULL,
    version INT NOT NULL DEFAULT 1,
    active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_prompt_templates_user
        FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS harness_tests (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL,
    name VARCHAR(255) NOT NULL,
    purpose VARCHAR(255),
    source_document_id BIGINT,
    status VARCHAR(50) NOT NULL DEFAULT 'DRAFT',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_harness_tests_user
        FOREIGN KEY (user_id) REFERENCES users(id),
    CONSTRAINT fk_harness_tests_document
        FOREIGN KEY (source_document_id) REFERENCES documents(id),
    INDEX idx_harness_tests_user (user_id)
);

CREATE TABLE IF NOT EXISTS harness_test_cases (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    harness_test_id BIGINT NOT NULL,
    question TEXT NOT NULL,
    expected_answer TEXT,
    expected_citation_hint TEXT,
    evaluation_rubric TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_harness_test_cases_test
        FOREIGN KEY (harness_test_id) REFERENCES harness_tests(id),
    INDEX idx_harness_test_cases_test (harness_test_id)
);

CREATE TABLE IF NOT EXISTS harness_test_results (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    harness_test_case_id BIGINT NOT NULL,
    agent_run_id BIGINT,
    score DOUBLE,
    result_summary TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_harness_test_results_case
        FOREIGN KEY (harness_test_case_id) REFERENCES harness_test_cases(id),
    CONSTRAINT fk_harness_test_results_agent_run
        FOREIGN KEY (agent_run_id) REFERENCES agent_runs(id),
    INDEX idx_harness_test_results_case (harness_test_case_id)
);

CREATE TABLE IF NOT EXISTS model_adapters (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT,
    name VARCHAR(255) NOT NULL,
    base_model VARCHAR(255) NOT NULL,
    adapter_uri VARCHAR(500) NOT NULL,
    active BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_model_adapters_user
        FOREIGN KEY (user_id) REFERENCES users(id)
);
