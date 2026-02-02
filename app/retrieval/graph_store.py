from neo4j import GraphDatabase
from app.config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD


class GraphStore:

    def __init__(self):
        self.driver = GraphDatabase.driver(
            NEO4J_URI,
            auth=(NEO4J_USER, NEO4J_PASSWORD)
        )

    def close(self):
        self.driver.close()

    def upsert_document(self, doc_id):

        with self.driver.session() as session:
            session.run(
                """
                MERGE (d:Document {id: $doc_id})
                """,
                doc_id=doc_id,
            )

    def upsert_chunk(self, chunk):

        with self.driver.session() as session:
            session.run(
                """
                MATCH (d:Document {id: $doc_id})
                MERGE (c:Chunk {id: $chunk_id})
                SET c.page = $page,
                    c.text = $text
                MERGE (d)-[:HAS_CHUNK]->(c)
                """,
                doc_id=chunk["doc_id"],
                chunk_id=chunk["chunk_id"],
                page=chunk["page"],
                text=chunk["text"],
            )

    def upsert_entity(self, entity):

        with self.driver.session() as session:
            session.run(
                """
                MERGE (e:Entity {name: $name, type: $type})
                """,
                name=entity["text"],
                type=entity["label"],
            )

    def link_chunk_entity(self, chunk_id, entity):

        with self.driver.session() as session:
            session.run(
                """
                MATCH (c:Chunk {id: $chunk_id})
                MATCH (e:Entity {name: $name, type: $type})
                MERGE (c)-[:MENTIONS]->(e)
                """,
                chunk_id=chunk_id,
                name=entity["text"],
                type=entity["label"],
            )
