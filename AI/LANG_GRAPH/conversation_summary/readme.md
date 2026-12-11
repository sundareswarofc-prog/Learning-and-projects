What is summarization?
 Instead of keeping all old messages in the LLM's input, we convert them into a short summary.

 The main idea
    Think of it like this:
    - First time: Process older messages and create a summary.
    - Next conversations: Reuse the existing summary.
    - When new messages accumulate: Update the summary.
    So your understanding is correct: We send older messages to the LLM to generate the summary, but we avoid repeatedly sending the entire original conversation for every subsequent answer.