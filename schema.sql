CREATE TABLE disruptions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    location TEXT NOT NULL,
    description TEXT,
    risk_score INT, -- 1 to 10
    resolved BOOLEAN DEFAULT FALSE
);

-- Index for faster searching by location
CREATE INDEX idx_disruption_location ON disruptions(location);