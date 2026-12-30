PRAGMA foreign_keys = ON;

CREATE TABLE metadata (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
CREATE TABLE papers (
    paper_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    authors TEXT,
    publication_date TEXT,
    doi TEXT,
    journal TEXT,
    questionnaire_locator TEXT,
    extraction_status TEXT NOT NULL,
    notes TEXT
);
CREATE TABLE source_documents (
    attachment_key TEXT PRIMARY KEY,
    paper_id TEXT NOT NULL REFERENCES papers,
    title TEXT,
    format TEXT NOT NULL,
    original_path TEXT NOT NULL,
    original_sha256 TEXT NOT NULL,
    fulltext_path TEXT NOT NULL,
    fulltext_sha256 TEXT NOT NULL,
    page_count INTEGER
);
CREATE TABLE evidence (
    evidence_id TEXT PRIMARY KEY,
    paper_id TEXT NOT NULL REFERENCES papers,
    attachment_key TEXT NOT NULL REFERENCES source_documents,
    format TEXT NOT NULL,
    pdf_page INTEGER,
    image_path TEXT,
    image_sha256 TEXT,
    native_text_path TEXT,
    word_blocks_path TEXT,
    ocr_psm6_path TEXT,
    ocr_psm11_path TEXT
);
CREATE TABLE instruments (
    instrument_id TEXT PRIMARY KEY,
    paper_id TEXT NOT NULL REFERENCES papers,
    name TEXT NOT NULL,
    source_locator TEXT
);
CREATE TABLE categories (
    category_id TEXT PRIMARY KEY,
    definition TEXT NOT NULL
);
CREATE TABLE questions (
    question_id TEXT PRIMARY KEY,
    paper_id TEXT NOT NULL REFERENCES papers,
    instrument_id TEXT NOT NULL REFERENCES instruments,
    item_order INTEGER NOT NULL CHECK (item_order > 0),
    source_label TEXT,
    text_transcribed TEXT NOT NULL,
    wording_status TEXT NOT NULL,
    subitem_label TEXT,
    group_label TEXT,
    primary_category TEXT NOT NULL REFERENCES categories,
    response_type TEXT NOT NULL,
    response_cardinality TEXT NOT NULL,
    cardinality_basis TEXT,
    scale_points INTEGER,
    scale_min REAL,
    scale_max REAL,
    scale_resolution REAL,
    unit TEXT,
    conditional_on TEXT,
    instructions TEXT,
    collection_method TEXT,
    time_reference TEXT,
    word_blocks_json TEXT,
    source_region_json TEXT,
    evidence_id TEXT NOT NULL REFERENCES evidence,
    evidence_scope TEXT NOT NULL,
    options_status TEXT NOT NULL,
    review_status TEXT NOT NULL,
    notes TEXT,
    UNIQUE (paper_id, item_order)
);
CREATE TABLE question_categories (
    question_id TEXT NOT NULL REFERENCES questions,
    category_id TEXT NOT NULL REFERENCES categories,
    role TEXT NOT NULL CHECK (role IN ('primary', 'secondary')),
    PRIMARY KEY (question_id, category_id)
);
CREATE TABLE response_options (
    option_id TEXT PRIMARY KEY,
    question_id TEXT NOT NULL REFERENCES questions,
    option_order INTEGER NOT NULL CHECK (option_order > 0),
    label_transcribed TEXT,
    source_code TEXT,
    label_origin TEXT NOT NULL,
    description TEXT,
    UNIQUE (question_id, option_order)
);
CREATE TABLE study_context (
    paper_id TEXT PRIMARY KEY REFERENCES papers,
    cities TEXT,
    countries TEXT,
    site_count INTEGER CHECK (site_count > 0),
    site_count_unit TEXT,
    fieldwork_dates_as_reported TEXT,
    daily_time_windows_as_reported TEXT,
    seasons TEXT,
    study_design TEXT,
    source_attachment_key TEXT REFERENCES source_documents,
    evidence_pages_json TEXT,
    review_status TEXT NOT NULL,
    notes TEXT
);
CREATE TABLE study_sites (
    site_record_id TEXT PRIMARY KEY,
    paper_id TEXT NOT NULL REFERENCES papers,
    site_order INTEGER NOT NULL,
    description TEXT NOT NULL,
    record_granularity TEXT NOT NULL,
    source_attachment_key TEXT REFERENCES source_documents,
    evidence_pages_json TEXT,
    review_status TEXT NOT NULL
);
CREATE TABLE fieldwork_campaigns (
    campaign_id TEXT PRIMARY KEY,
    paper_id TEXT NOT NULL REFERENCES papers,
    activity TEXT NOT NULL,
    dates_as_reported TEXT,
    calendar_start TEXT,
    calendar_end TEXT,
    calendar_precision TEXT NOT NULL,
    boundary_semantics TEXT NOT NULL,
    source_attachment_key TEXT REFERENCES source_documents,
    evidence_pages_json TEXT,
    review_status TEXT NOT NULL,
    notes TEXT
);
CREATE TABLE survey_time_windows (
    window_id TEXT PRIMARY KEY,
    campaign_id TEXT NOT NULL REFERENCES fieldwork_campaigns,
    paper_id TEXT NOT NULL REFERENCES papers,
    daily_window_as_reported TEXT,
    start_local TEXT,
    end_local TEXT,
    schedule_status TEXT NOT NULL,
    timezone TEXT,
    notes TEXT
);
CREATE TABLE study_field_provenance (
    provenance_id TEXT PRIMARY KEY,
    paper_id TEXT NOT NULL REFERENCES papers,
    field_name TEXT NOT NULL,
    value_json TEXT,
    status TEXT NOT NULL,
    source_attachment_key TEXT REFERENCES source_documents,
    evidence_pages_json TEXT,
    transformation TEXT
);
CREATE TABLE quality_issues (
    issue_id TEXT PRIMARY KEY,
    paper_id TEXT NOT NULL REFERENCES papers,
    question_id TEXT REFERENCES questions,
    issue_type TEXT NOT NULL,
    detail TEXT NOT NULL,
    status TEXT NOT NULL
);
CREATE INDEX questions_paper ON questions (paper_id);
CREATE INDEX questions_category ON questions (primary_category, response_type);
CREATE INDEX options_question ON response_options (question_id);

CREATE VIEW paper_overview AS
SELECT p.*, s.cities, s.countries, s.site_count, s.site_count_unit,
       s.fieldwork_dates_as_reported, s.daily_time_windows_as_reported,
       s.seasons, s.study_design,
       (SELECT COUNT(*) FROM instruments i WHERE i.paper_id=p.paper_id) AS instrument_count,
       (SELECT COUNT(*) FROM questions q WHERE q.paper_id=p.paper_id) AS question_count,
       (SELECT COUNT(*) FROM questions q WHERE q.paper_id=p.paper_id AND
          q.options_status IN ('unresolved','partial_source_display')) AS incomplete_response_items,
       (SELECT COUNT(*) FROM study_field_provenance f WHERE f.paper_id=p.paper_id AND
          f.status='unresolved') AS unresolved_study_fields,
       (SELECT COUNT(*) FROM quality_issues e WHERE e.paper_id=p.paper_id) AS issue_count
FROM papers p JOIN study_context s USING (paper_id);

CREATE VIEW questionnaire_items AS
SELECT q.*, i.name AS instrument_name, p.title AS paper_title,
       (SELECT COUNT(*) FROM response_options o WHERE o.question_id=q.question_id) AS option_count
FROM questions q JOIN papers p USING (paper_id)
JOIN instruments i USING (instrument_id);
