from core.text import tokenize, create_chunks, Chunk

print(tokenize("I am going to the market, and I will buy some fruits!"))

print(tokenize(""))

print(create_chunks("This is a sample text that will be split into chunks.", "sample_doc", 10, 2))