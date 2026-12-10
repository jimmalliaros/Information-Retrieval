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

pprint(all_json_data[0])

for field, value in all_json_data[0].items():
    print(f"{field:12} : {type(value).__name__}")

# Define the name of the index
index_name = "my_docs"

# Delete the index if it already exists
if client.indices.exists(index=index_name):
    client.indices.delete(index = index_name)
    print(f"Index '{index_name}' deleted.")
else:
    print(f"Index '{index_name}' does not exist.")
