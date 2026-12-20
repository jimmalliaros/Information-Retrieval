import json
import sys

from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk
from pprint import pprint

client = Elasticsearch("http://localhost:9200")

all_json_data = [] # the json entries
with open("IR2026/documents.jsonl", "r", encoding="utf-8") as file:
    for line in file:
        json_data = json.loads(line)    #convert the JSON string into a Python dictionary
        #print(json_data) DEBUG
        all_json_data.append(json_data) #append the document to the list

# make sure the docs are ok
print(f" Datatype all_json_data: {type(all_json_data)}")
#print(f" Datatype json_data: {type(json_data)}")
print(f" Length of the list: {len(all_json_data)}")

# pprint(all_json_data[0]) #DEBUG

# print all files
#for jd in all_json_data:
    #print(f"Title: {jd['title']}, Runtime: {jd['runtime']}, Plot: {jd['plot']}, Keyscene: {jd['keyScene']} Genre: {jd['genre']}, Released: {jd['released']}")

# shows the attributes of each field DEBUG
#for field, value in all_json_data[0].items():
    #print(f"{field:12} : {type(value).__name__}")

# Define the name of the index
index_name = "my_docs"

# Delete the index if it already exists
if client.indices.exists(index=index_name):
    client.indices.delete(index = index_name)
    print(f"Index '{index_name}' deleted.")
else:
    print(f"Index '{index_name}' does not exist.")

# ES settings
settings = {
    "number_of_shards": 1, # ολο το index σε ενα κομματι
    "number_of_replicas": 0 # 0 αντιγραφα
}
# Mapping settings
mapping = {
    "properties": {
        "text": {
          "type": "text",
          "analyzer": "english", # uses Porter's Stemming algo
          "similarity": "BM25"
        },
        "title": {
            "type": "text", # Docs type
            "analyzer": "english",
            "similarity": "BM25"
        }
    }
} # in order to get better results Krovetz's algo or N-gram may be used as well.
  # Furhetr experimentation may be needed in the future

response = client.indices.create(
    index=index_name,
    settings=settings,
    mappings=mapping
)
print(response.body)

# Inspect the index mapping
pprint(client.indices.get_mapping(index=index_name).body)

print("Number of documents:",
      client.count(index=index_name)["count"])

# Seperates the id from the rest of the doc, and makes a bundle of em
documents = []
for doc in all_json_data:
    doc_id = doc["_id"]
    contents = {"title": doc["title"],
                "text": doc["text"]}
    documents.append({"_index": index_name,
        "_id": doc_id,
        "_source": contents})

# sends the bundle to ES
success, errors = bulk(
    client,
    documents,
    refresh=True
)
print(f"Successfully indexed documents: {success}")
print("Number of documents added to ES:",
      client.count(index=index_name)["count"])
print("number of docs that failed: ", errors)

# Make the indexed documents available for searching
client.indices.refresh(index=index_name)

print(f"Done indexing documents into '{index_name}'!")




