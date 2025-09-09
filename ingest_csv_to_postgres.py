#!/usr/bin/env python3
"""Placeholder ingestion script:
Expect environment variables or arguments to point to CSV and Postgres connection.
This script demonstrates reading a CSV and writing to Postgres using sqlalchemy.
"""
import os
import pandas as pd
from sqlalchemy import create_engine

def main():
    csv_path = os.environ.get('TICKETS_CSV', '/opt/data/tickets.csv')
    pg_uri = os.environ.get('POSTGRES_URI', 'postgresql://user:pass@localhost:5432/yourdb')
    df = pd.read_csv(csv_path)
    # basic cleaning
    df = df.drop_duplicates(subset=['Ticket ID'])
    # normalize column names if needed
    df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]
    engine = create_engine(pg_uri)
    df.to_sql('tickets', engine, schema='raw', if_exists='replace', index=False)
    print('Ingested', len(df), 'rows to raw.tickets')

if __name__ == '__main__':
    main()