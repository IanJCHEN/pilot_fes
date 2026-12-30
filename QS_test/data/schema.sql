PRAGMA foreign_keys = ON;

CREATE TABLE metadata (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE TABLE papers (
    paper_id TEXT PRIMARY KEY,
    zotero_key TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    authors TEXT NOT NULL,
    publication_date TEXT,
    doi TEXT,
    publication TEXT,
    selection_reason TEXT NOT NULL
);

CREATE TABLE instruments (
    instrument_id TEXT PRIMARY KEY,
    paper_id TEXT NOT NULL REFERENCES papers(paper_id),
    title TEXT NOT NULL,
    language TEXT NOT NULL,
    version_description TEXT NOT NULL,
    locator TEXT NOT NULL,
    extraction_status TEXT NOT NULL,
    review_status TEXT NOT NULL
);

CREATE TABLE evidence (
    evidence_id TEXT PRIMARY KEY,
    instrument_id TEXT NOT NULL REFERENCES instruments(instrument_id),
    zotero_attachment_key TEXT NOT NULL,
    source_path TEXT NOT NULL,
    source_sha256 TEXT NOT NULL,
    format TEXT NOT NULL CHECK (format IN ('pdf_page', 'docx_xml')),
    pdf_page INTEGER CHECK (pdf_page > 0),
    artifact_path TEXT NOT NULL,
    native_text_path TEXT,
    ocr_psm6_path TEXT,
    ocr_psm11_path TEXT,
    region_json TEXT
);

CREATE TABLE categories (
    category_id TEXT PRIMARY KEY,
    definition TEXT NOT NULL
);

CREATE TABLE question_groups (
    group_id TEXT PRIMARY KEY,
    instrument_id TEXT NOT NULL REFERENCES instruments(instrument_id),
    source_label TEXT NOT NULL,
    stem TEXT NOT NULL,
    instructions TEXT,
    evidence_id TEXT NOT NULL REFERENCES evidence(evidence_id)
);

CREATE TABLE questions (
    question_id TEXT PRIMARY KEY,
    instrument_id TEXT NOT NULL REFERENCES instruments(instrument_id),
    group_id TEXT REFERENCES question_groups(group_id),
    item_order INTEGER NOT NULL,
    source_label TEXT NOT NULL,
    text_verbatim TEXT NOT NULL,
    subitem_label TEXT,
    construct TEXT NOT NULL,
    response_type TEXT NOT NULL CHECK (response_type IN (
        'binary', 'single_choice', 'multiple_choice', 'categorical_choice_unspecified',
        'ordinal_scale', 'likert_scale', 'graphic_rating_scale',
        'open_text', 'open_numeric', 'date', 'time'
    )),
    response_cardinality TEXT NOT NULL CHECK (response_cardinality IN ('single', 'multiple', 'unspecified', 'open')),
    cardinality_basis TEXT NOT NULL,
    scale_points INTEGER CHECK (scale_points >= 2),
    scale_min REAL,
    scale_max REAL,
    scale_resolution TEXT,
    unit TEXT,
    collection_method TEXT NOT NULL,
    time_reference TEXT,
    conditional_on TEXT,
    instructions TEXT,
    evidence_id TEXT NOT NULL REFERENCES evidence(evidence_id),
    source_region_json TEXT,
    word_blocks_json TEXT,
    wording_origin TEXT NOT NULL CHECK (wording_origin IN ('verbatim', 'shared_stem_subitem', 'field_label')),
    review_status TEXT NOT NULL,
    notes TEXT,
    UNIQUE (instrument_id, item_order),
    CHECK (scale_min IS NULL OR scale_max IS NULL OR scale_min < scale_max)
);

CREATE TABLE question_categories (
    question_id TEXT NOT NULL REFERENCES questions(question_id),
    category_id TEXT NOT NULL REFERENCES categories(category_id),
    role TEXT NOT NULL CHECK (role IN ('primary', 'secondary')),
    PRIMARY KEY (question_id, category_id)
);

CREATE UNIQUE INDEX one_primary_category ON question_categories(question_id)
    WHERE role = 'primary';

CREATE TABLE response_options (
    option_id TEXT PRIMARY KEY,
    question_id TEXT NOT NULL REFERENCES questions(question_id),
    option_order INTEGER NOT NULL,
    label_verbatim TEXT NOT NULL,
    source_code TEXT,
    numeric_code REAL,
    code_status TEXT NOT NULL CHECK (code_status IN ('printed', 'not_printed')),
    option_group TEXT,
    is_anchor INTEGER NOT NULL CHECK (is_anchor IN (0, 1)),
    requires_text INTEGER NOT NULL DEFAULT 0 CHECK (requires_text IN (0, 1)),
    notes TEXT,
    UNIQUE(question_id, option_order),
    CHECK ((code_status = 'printed' AND source_code IS NOT NULL)
        OR (code_status = 'not_printed' AND source_code IS NULL AND numeric_code IS NULL))
);

CREATE TABLE quality_issues (
    issue_id TEXT PRIMARY KEY,
    paper_id TEXT NOT NULL REFERENCES papers(paper_id),
    question_id TEXT REFERENCES questions(question_id),
    issue_type TEXT NOT NULL,
    severity TEXT NOT NULL CHECK (severity IN ('info', 'warning', 'error')),
    detail TEXT NOT NULL,
    disposition TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('documented', 'resolved', 'needs_source_clarification'))
);

CREATE VIEW paper_entries AS
SELECT p.*,
    (SELECT COUNT(*) FROM instruments i WHERE i.paper_id=p.paper_id) AS instrument_count,
    (SELECT COUNT(*) FROM questions q JOIN instruments i USING(instrument_id)
        WHERE i.paper_id=p.paper_id) AS question_count,
    (SELECT COUNT(*) FROM response_options o JOIN questions q USING(question_id)
        JOIN instruments i USING(instrument_id) WHERE i.paper_id=p.paper_id) AS option_count
FROM papers p;

CREATE VIEW question_catalog AS
SELECT p.zotero_key, p.title, p.authors, p.publication_date, p.doi,
    i.instrument_id, q.*,
    (SELECT category_id FROM question_categories c
        WHERE c.question_id=q.question_id AND role='primary') AS primary_category,
    (SELECT group_concat(category_id, ', ') FROM question_categories c
        WHERE c.question_id=q.question_id AND role='secondary') AS secondary_categories,
    (SELECT COUNT(*) FROM response_options o WHERE o.question_id=q.question_id) AS option_count,
    e.pdf_page, e.zotero_attachment_key
FROM questions q JOIN instruments i USING(instrument_id)
JOIN papers p USING(paper_id) JOIN evidence e USING(evidence_id);
