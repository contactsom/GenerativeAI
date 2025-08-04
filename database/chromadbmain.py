import chromadb
import csv

client = chromadb.Client()
collection = client.get_or_create_collection(name='medical_notes')

def ingest_notes(csv_path: str):
    with open(csv_path, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            patient_id = row["patient_id"]
            symptoms = row["symptoms"]
            collection.add(
                documents=[symptoms],
                metadatas=[row],
                ids=[patient_id]
            )

def query_notes(symptoms: str, top_k: int = 5):
    results = collection.query(query_texts=[symptoms], n_results=top_k)

    for i, (doc, metadata) in enumerate(zip(results["documents"][0], results["metadatas"][0])):
        print(f"\nResult {i+1}:")
        print(f"Symptoms: {doc}")
        print(f"Diagnosis: {metadata['diagnosis']}")
        print(f"Treatment: {metadata['treatment']}")
        print(f"Doctor Notes: {metadata['doctor_notes']}")
    return results

ingest_notes('/Users/om/GenerativeAI/data/healthcare_patient_records.csv')
query_notes('Sharp back pain and numbness in legs')