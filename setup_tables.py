#!/usr/bin/env python
"""
Setup guide for ECAT Portal Supabase tables.

The Supabase SDK doesn't directly support running arbitrary SQL.
Instead, use one of these methods:

METHOD 1: Supabase Studio (Easiest)
====================================
1. Go to your Supabase project: https://supabase.com
2. Click "SQL Editor" in the left sidebar
3. Click "New Query"
4. Copy and paste the SQL below
5. Click "Run"

METHOD 2: Using psql (PostgreSQL command-line)
=================================================
1. Get your database password from Supabase Project Settings
2. Run: psql -h db.gifdqlperonzfklqlfmf.supabase.co -U postgres
3. When prompted, enter your database password
4. Copy and paste the SQL below
5. Type: \\q to exit

METHOD 3: Table Editor (UI-based)
==================================
1. Go to Supabase Studio
2. Click "Table Editor" in the left sidebar
3. Click "+ New Table" for each table
4. Fill in column names and types as shown below


SQL TO CREATE TABLES:
====================
"""

# Print all the SQL to the console
print(__doc__)

print("""
-- Create students table
CREATE TABLE IF NOT EXISTS students (
    id BIGSERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Create mcqs table
CREATE TABLE IF NOT EXISTS mcqs (
    id BIGSERIAL PRIMARY KEY,
    question TEXT NOT NULL,
    option1 TEXT NOT NULL,
    option2 TEXT NOT NULL,
    option3 TEXT NOT NULL,
    option4 TEXT NOT NULL,
    answer TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Create results table
CREATE TABLE IF NOT EXISTS results (
    id BIGSERIAL PRIMARY KEY,
    student_name TEXT NOT NULL,
    score INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);
""")
