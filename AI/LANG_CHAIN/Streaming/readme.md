* invoke() and stream()

Method	                Behaviour	                       Returns
invoke()	   Waits for complete response	               One AIMessage
stream()	   Produces response chunks	             Iterator of AIMessageChunk
ainvoke()	   Asynchronous complete response	          Awaitable AIMessage
astream()	   Asynchronous streaming	                Async iterator of chunks