from opensearchpy import OpenSearch

INDEX_NAME = "documents"

client = OpenSearch(
    hosts=[{"host": "opensearch", "port": 9200}],
    http_compress=True
)

def create_index():
    if client.indices.exists(INDEX_NAME):
        client.indices.delete(index=INDEX_NAME)

    settings = {
        "settings": {"number_of_shards": 1, "number_of_replicas": 0},
        "mappings": {
            "properties": {
                "title": {"type": "text"},
                "content": {"type": "text"},
                "content_type": {"type": "keyword"}
            }
        }
    }
    client.indices.create(index=INDEX_NAME, body=settings)

def load_documents():
    docs = [
        {"title": "Python tutorial", "content": "Learn Python step by step", "content_type": "article"},
        {"title": "Docker guide", "content": "Docker is great for deploying apps", "content_type": "guide"},
        {"title": "FastAPI intro", "content": "FastAPI makes APIs fast and easy", "content_type": "article"},
        {"title": "OpenSearch basics", "content": "OpenSearch is a search engine based on Elasticsearch", "content_type": "doc"},
        {"title": "Random note", "content": "Some random note for testing", "content_type": "note"},
    ]
    for i, doc in enumerate(docs):
        client.index(index=INDEX_NAME, id=i+1, body=doc)
