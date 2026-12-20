import json
from elasticsearch import Elasticsearch

client = Elasticsearch("http://localhost:9200")
index_name = "my_docs"

k_values=[20,30,50]

queries = []


with open("IR2026/queries.jsonl", "r", encoding="utf-8") as queries_file:
  for line in queries_file:
    queries.append(json.loads(line))

for k in k_values:

    with open(f"IR2026/results_{k}.txt", "w", encoding="utf-8") as results_k:
      for query in queries:
        _id = query["_id"]  
        _text = query["text"]

        # 3. Indented inside the loop, using _text
        search_results = client.search(
            index=index_name,
            size=k,
            query={
                "multi_match": {
                    "query": _text,
                    "fields": ["title", "text"],
                }
            },
        )

        hits = search_results["hits"]["hits"]
        
        for rank, hit in enumerate(hits[:k], start=1):
          results_k.write(
              f"{_id} Q0 {hit['_id']} {rank} {hit['_score']:.6f} top{k}\n"
          )

        print(f"Done! Results saved to IR2026/results_{k}.txt")




    
        
        
        
        
        


