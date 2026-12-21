from langgraph.store.memory import InMemoryStore

# Create a store
store = InMemoryStore()

# Define namespace
user_id = "user_101"
namespace = (user_id, "preferences")
namespace_2 = ("user_102", "preferences")


# Save information
store.put(
    namespace,
    "preference_1",
    {
        "language": "Python",
        "learning_style": "beginner-friendly"
    }
)

store.put(
    namespace_2,
    "preference_2",
    {
        "language": "TypeScript",
        "learning_style": "beginner-friendly"
    }
)

# Retrieve information
result = store.get(
    namespace,
    "preference_1"
)

search_value= store.search(namespace)

print("Retrieved information:", search_value)

print(result.value)


# for updating the existing value use the same key and name space
store.put(
    namespace,
    "preference_1",
    {
        "language": "JavaScript",
        "learning_style": "medium-level"
    }
)


result=store.get(namespace,
    "preference_1")

print(result.value)



result=store.get(namespace_2,
    "preference_2")

print(result.value)

# To delete a store value use the namespace and key to delete the specific store value
result=store.delete(namespace_2,
    "preference_2")


