-- Medical Hub Database Setup for Supabase
-- Run this script in your Supabase SQL editor

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create user_profiles table
CREATE TABLE IF NOT EXISTS user_profiles (
    health_id VARCHAR(12) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    contact VARCHAR(15) NOT NULL,
    dob DATE NOT NULL,
    aadhar_no VARCHAR(12) UNIQUE NOT NULL,
    gender VARCHAR(10) NOT NULL,
    blood_group VARCHAR(5) NOT NULL,
    chronic_conditions TEXT,
    profile VARCHAR(500),
    report VARCHAR(500),
    address VARCHAR(255) NOT NULL,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(100) NOT NULL,
    pincode VARCHAR(6) NOT NULL,
    start_date DATE DEFAULT CURRENT_DATE,
    exp_date DATE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create hospitals table
CREATE TABLE IF NOT EXISTS hospitals (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    address TEXT NOT NULL,
    contact VARCHAR(15) NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create contact_messages table
CREATE TABLE IF NOT EXISTS contact_messages (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create patient_visits table
CREATE TABLE IF NOT EXISTS patient_visits (
    id SERIAL PRIMARY KEY,
    patient_id VARCHAR(12) NOT NULL,
    visit_date DATE DEFAULT CURRENT_DATE,
    doctor_name VARCHAR(100) NOT NULL,
    symptoms TEXT NOT NULL,
    diagnosis TEXT NOT NULL,
    tests_ordered TEXT,
    test_results TEXT,
    doctor_notes TEXT,
    hospital_name VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_user_profiles_email ON user_profiles(email);
CREATE INDEX IF NOT EXISTS idx_user_profiles_health_id ON user_profiles(health_id);
CREATE INDEX IF NOT EXISTS idx_user_profiles_aadhar_no ON user_profiles(aadhar_no);

CREATE INDEX IF NOT EXISTS idx_hospitals_email ON hospitals(email);

CREATE INDEX IF NOT EXISTS idx_patient_visits_patient_id ON patient_visits(patient_id);
CREATE INDEX IF NOT EXISTS idx_patient_visits_visit_date ON patient_visits(visit_date);

-- Create updated_at trigger function
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Create triggers for updated_at
CREATE TRIGGER update_user_profiles_updated_at 
    BEFORE UPDATE ON user_profiles 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_hospitals_updated_at 
    BEFORE UPDATE ON hospitals 
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Enable Row Level Security (RLS) for better security
ALTER TABLE user_profiles ENABLE ROW LEVEL SECURITY;
ALTER TABLE hospitals ENABLE ROW LEVEL SECURITY;
ALTER TABLE contact_messages ENABLE ROW LEVEL SECURITY;
ALTER TABLE patient_visits ENABLE ROW LEVEL SECURITY;

-- Create policies for public access (you can modify these based on your security requirements)
CREATE POLICY "Allow public read access to user_profiles" ON user_profiles
    FOR SELECT USING (true);

CREATE POLICY "Allow public insert access to user_profiles" ON user_profiles
    FOR INSERT WITH CHECK (true);

CREATE POLICY "Allow public read access to hospitals" ON hospitals
    FOR SELECT USING (true);

CREATE POLICY "Allow public insert access to hospitals" ON hospitals
    FOR INSERT WITH CHECK (true);

CREATE POLICY "Allow public insert access to contact_messages" ON contact_messages
    FOR INSERT WITH CHECK (true);

CREATE POLICY "Allow public insert access to patient_visits" ON patient_visits
    FOR INSERT WITH CHECK (true);

CREATE POLICY "Allow public read access to patient_visits" ON patient_visits
    FOR SELECT USING (true);

-- Insert sample data (optional)
-- You can uncomment and modify these if you want to add sample data

/*
INSERT INTO hospitals (name, email, address, contact, password) VALUES
('City General Hospital', 'hospital@citygeneral.com', '123 Main Street, City Center', '9876543210', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8KqQKqG');

INSERT INTO contact_messages (name, email, message) VALUES
('John Doe', 'john@example.com', 'This is a test message from the contact form.');
*/ 