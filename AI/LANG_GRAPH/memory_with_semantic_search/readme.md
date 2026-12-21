1. How semantic search works

     Imagine the user has saved these three memories:
          Key	    Saved information
          fact_1	I am learning Python.
          fact_2	I want to become a backend developer.
          fact_3	I am building a student management API.
     Now the user asks:
     
     "What is my career ambition?"
     
     The search system compares the meaning of the question with the meaning of saved memories.
     
     It finds:
     
     I want to become a backend developer.
     
     It doesn't need to know that the memory is stored under fact_2.

2. Difference between the three retrieval methods
    Method	                                     Example	                           How it works
    store.get()	                                Key = fact_2	                     Exact key lookup
    store.search(namespace)	                       No query	                     Lists/searches items in namespace
    store.search(namespace, query=...)	"""What is my career ambition?"""	           Semantic search