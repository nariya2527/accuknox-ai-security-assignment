# Assignment 2: AI and Machine Learning
# Question 1: Self Rating

|Topic | Self Rating


|Large Language Models(LLM) |B|
|Deep Learning |C|
|ArtificialIntelligenece (A|)|B|
|Machine Learning (ML) B|

## Question 2: High-Level Architecture of an LLM Chatbot

An LLM-based chatbot works through the following components:

1. *User Interface:* The user enters a question or message.
2. *Backend:* The backend receives the user's input and processes the request.
3. *Prompt Processing:* The input is prepared and sent to the LLM.
4. *LLM:* The Large Language Model understands the input and generates a response.
5. *Response Processing:* The generated response is checked and formatted.
6. *Output:* The response is sent back to the user through the interface.

*Basic Flow:*

User → User Interface → Backend → LLM → Response → User

An LLM chatbot can also use a vector database to retrieve relevant information and provide more context to the LLM.

## Question 3: Vector Database

A vector database is a database that stores and searches data in the form of numerical vectors called embeddings.

These embeddings represent the meaning or features of data such as text, images, and documents.

### Hypothetical Problem

Suppose we are building an AI chatbot that answers questions using company documents.

### Selected Vector Database: ChromaDB

I would choose ChromaDB for this project because:

1. It is easy to use with Python.
2. It supports storing and searching vector embeddings.
3. It can retrieve relevant documents based on semantic similarity.
4. It is suitable for building a small RAG-based chatbot.

### Conclusion

A vector database helps an AI chatbot find relevant information from stored documents and provide better answers.
