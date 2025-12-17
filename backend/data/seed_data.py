import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.structured import init_database, DATABASE_PATH
from services.retrieval import add_documents, get_document_count
import sqlite3

def seed_financial_data():
    """Seed the database with sample financial data."""
    init_database()
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM financial_data")
    
    companies = [
        ("AAPL", "Apple Inc.", "Technology", 3000000000000, 28.5, "Consumer electronics and software company"),
        ("MSFT", "Microsoft Corporation", "Technology", 2800000000000, 32.1, "Software and cloud computing company"),
        ("GOOGL", "Alphabet Inc.", "Technology", 1800000000000, 25.3, "Search engine and advertising technology"),
        ("AMZN", "Amazon.com Inc.", "Consumer Cyclical", 1600000000000, 60.2, "E-commerce and cloud services"),
        ("JPM", "JPMorgan Chase", "Financial Services", 500000000000, 11.2, "Multinational investment bank"),
        ("V", "Visa Inc.", "Financial Services", 450000000000, 29.8, "Payment technology company"),
        ("NVDA", "NVIDIA Corporation", "Technology", 1200000000000, 65.4, "Graphics processing and AI chips"),
        ("META", "Meta Platforms Inc.", "Technology", 900000000000, 23.1, "Social media and virtual reality"),
    ]
    
    cursor.executemany(
        "INSERT INTO financial_data (symbol, company_name, sector, market_cap, pe_ratio, description) VALUES (?, ?, ?, ?, ?, ?)",
        companies
    )
    
    conn.commit()
    conn.close()
    print("Financial data seeded successfully!")

def seed_documents():
    """Seed vector store with sample documents."""
    documents = [
        {
            "id": "doc1",
            "content": "Machine learning is a subset of artificial intelligence that enables systems to learn from data. Key techniques include supervised learning, unsupervised learning, and reinforcement learning.",
            "metadata": {"topic": "AI/ML", "type": "educational"}
        },
        {
            "id": "doc2", 
            "content": "The Federal Reserve sets monetary policy in the United States. Interest rate decisions affect borrowing costs, inflation, and economic growth.",
            "metadata": {"topic": "Finance", "type": "educational"}
        },
        {
            "id": "doc3",
            "content": "RAG (Retrieval-Augmented Generation) combines information retrieval with text generation. It retrieves relevant documents and uses them as context for generating responses.",
            "metadata": {"topic": "AI/ML", "type": "technical"}
        },
        {
            "id": "doc4",
            "content": "Portfolio diversification reduces risk by spreading investments across different asset classes. A balanced portfolio might include stocks, bonds, real estate, and commodities.",
            "metadata": {"topic": "Finance", "type": "educational"}
        },
        {
            "id": "doc5",
            "content": "Vector databases store embeddings for semantic search. They enable finding similar content based on meaning rather than exact keyword matches.",
            "metadata": {"topic": "AI/ML", "type": "technical"}
        },
    ]
    
    print("Adding documents to vector store (this may take a moment)...")
    add_documents(documents)
    print(f"Added {len(documents)} documents to vector store!")

if __name__ == "__main__":
    seed_financial_data()
    seed_documents()
    print("Seeding complete!")
