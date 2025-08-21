# from langchain_community.document_loaders import PyPDFLoader
# import streamlit as st
# import tempfile
# from pypdf import PdfReader  # or use PyPDF2 if preferred

# if "current_page" not in st.session_state:
#     st.session_state.current_page = "ui1"

# # if "file_content" not in st.session_state:
# #     st.session_state.file_content=""


# def go_to_ui1():
#     st.session_state.current_page ='ui1'

# def go_to_ui2():
#     st.session_state.current_page ='ui2'



# if st.session_state.current_page=="ui1":
#     uploaded_file=st.file_uploader("Upload your File",type='pdf')
#     if uploaded_file:
#         st.success("Successfuly File Uploaded")
#         st.session_state.uploaded_file=uploaded_file
#         st.button("Go to UI 2", on_click=go_to_ui2)

# if st.session_state.current_page=='ui2':
#     if "uploaded_file" in st.session_state:
#         uploaded_file = st.session_state.uploaded_file

#         if uploaded_file is not None:
#             # Save uploaded file to a temp file
#             with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
#                 tmp_file.write(uploaded_file.read())
#                 temp_file_path = tmp_file.name

#             File = PyPDFLoader(temp_file_path)
#             doc=File.load()

#                 # File = PyPDFLoader(r'C:\Users\Nielit\Desktop\Harshal\Streamlit\thebook.pdf')





#                 # print(type(doc))

#                 # print(len(doc))

#                 # print(type(doc[0]))

#                 # print("Page Content is \n",doc[10].page_content)
#                 # print("Meta Data is : \n",doc[11].metadata)

#                 from langchain.text_splitter import RecursiveCharacterTextSplitter

#                 text_splitter=RecursiveCharacterTextSplitter(
#                     chunk_size=1000,
#                     chunk_overlap=200,
#                     separators=["\n\n", "\n", ".", " "]
#                 )

#                 chunks = text_splitter.split_documents(doc)

#                 # print(f"\nNumber of chunks: {len(chunks)}")
#                 # print(f"First chunk:\n{chunks[10].page_content}")
#                 # print(f"First chunk metadata:\n{chunks[0].metadata}")


#                 from langchain_community.embeddings import HuggingFaceEmbeddings
#                 from langchain_community.vectorstores import FAISS

#                 # Local embeddings — no API key required
#                 embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

#                 vectorstore = FAISS.from_documents(
#                     documents=chunks,
#                     embedding=embedding_model
#                 )

#                 # print(vectorstore.index_to_docstore_id)


#                 retriver=vectorstore.as_retriever(search_type='similarity',search_kwargs={"k":4})

#                 # print(retriver.invoke("what is ML"))
#                 from langchain_core.prompts import PromptTemplate
#                 from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace

#                 llm=HuggingFaceEndpoint(
#                     repo_id='openai/gpt-oss-120b',
#                     task='text-generation',
#                     huggingfacehub_api_token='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',
#                     max_new_tokens=100
#                 )

#                 model=ChatHuggingFace(llm=llm)

#                 promt=PromptTemplate(
#                     template="""
#                 You are a helpful assistant.
#                 Answer ONLY from provided context.
#                 If the context is insufficinet,just say don't know.
#                 {context}
#                 Question:{Question}
#                 """,
#                 input_variables=['context','Question']
#                 )

#                 # Question="What is Machine Learning"

#                 # retriver_docs = retriver.invoke(Question)

#                 # context_text="\n\n".join(doc.page_content for doc in retriver_docs)

#                 # # print(context_text)


#                 # final_prompt=promt.invoke({"context":context_text,"Question":Question})

#                 # answer=model.invoke(final_prompt)

#                 # # print(answer.content)



#                 from langchain_core.runnables import RunnableParallel,RunnableLambda,RunnablePassthrough
#                 from langchain_core.output_parsers import StrOutputParser

#                 def format_docs(retriver_docs):
#                     context_text="\n\n".join(doc.page_content for doc in retriver_docs)
#                     return context_text

#                 parallal_cain=RunnableParallel({
#                     'context':retriver | RunnableLambda(format_docs),
#                     'Question':RunnablePassthrough()
#                 })

#                 # print(parallal_cain.invoke("what is Machine Learning"))

#                 parser=StrOutputParser()

#                 main_chain=parallal_cain | promt | model |parser

#                 user_input=st.chat_input("type heare")

#                 result=main_chain.invoke(user_input)
        

#     #CHATBOAT UI Part

#                 st.sidebar.button("Upload File",on_click=go_to_ui1)
               

#                 if 'message_history' not in st.session_state:
#                     st.session_state['message_history']=[]


#                 for message in st.session_state['message_history']:
#                     with st.chat_message(message['role']):
#                         st.text(message['content'])

#                 user_input = st.chat_input("Ask something about your PDF...")
#                 result=main_chain.invoke(user_input)
#                 output=result


               

#                 if user_input is not None and user_input.strip() != "":
#                     result = main_chain.invoke(user_input)
#                     st.session_state["message_history"].append({"role": "user", "content": user_input})
#                     with st.chat_message("user"):
#                         st.markdown(user_input)

#                     st.session_state["message_history"].append({"role": "ai", "content": result})
#                     with st.chat_message("ai"):
#                         st.markdown(result)



import streamlit as st
import tempfile
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.runnables import RunnableParallel, RunnableLambda, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser



# Initialize session state
if "current_page" not in st.session_state:
    st.session_state.current_page = "ui1"
if "message_history" not in st.session_state:
    st.session_state.message_history = []

# Navigation functions
def go_to_ui1():
    st.session_state.current_page = 'ui1'

def go_to_ui2():
    st.session_state.current_page = 'ui2'

# UI 1: Upload
if st.session_state.current_page == "ui1":
    uploaded_file = st.file_uploader("Upload your PDF file", type='pdf')
    if uploaded_file:
        st.success("File successfully uploaded.")
        st.session_state.uploaded_file = uploaded_file
        st.button("Go to Chat", on_click=go_to_ui2)

# UI 2: PDF Chat
if st.session_state.current_page == "ui2":
    if "uploaded_file" in st.session_state:
        uploaded_file = st.session_state.uploaded_file

        # ✅ Fix: Reset file stream before reading
        uploaded_file.seek(0)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            tmp_file.write(uploaded_file.read())
            temp_file_path = tmp_file.name

        # Load and process PDF
        loader = PyPDFLoader(temp_file_path)
        documents = loader.load()

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            separators=["\n\n", "\n", ".", " "]
        )
        chunks = text_splitter.split_documents(documents)

        # Embedding & vector store
        embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        vectorstore = FAISS.from_documents(documents=chunks, embedding=embedding_model)
        retriever = vectorstore.as_retriever(search_type='similarity', search_kwargs={"k": 4})

        # Prompt setup
        prompt = PromptTemplate(
            template="""
You are a helpful assistant.
Answer ONLY from the provided context.
If the context is insufficient, say "I don't know".

{context}
Question: {Question}
""",
            input_variables=['context', 'Question']
        )

        # LLM setup
        llm = HuggingFaceEndpoint(
            repo_id='openai/gpt-oss-120b',
            task='text-generation',
            huggingfacehub_api_token='api_key',
            max_new_tokens=100
        )
        model = ChatHuggingFace(llm=llm)

        # RAG chain
        def format_docs(retrieved_docs):
            return "\n\n".join(doc.page_content for doc in retrieved_docs)

        parallel_chain = RunnableParallel({
            'context': retriever | RunnableLambda(format_docs),
            'Question': RunnablePassthrough()
        })

        parser = StrOutputParser()
        main_chain = parallel_chain | prompt | model | parser

        # Chat UI
        st.sidebar.button("Upload New File", on_click=go_to_ui1)

        # Display past messages
        for message in st.session_state.message_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # New message input
        user_input = st.chat_input("Ask something about your PDF...")
        if user_input:
            # Run the RAG chain
            response = main_chain.invoke(user_input)

            # Save and display user + bot messages
            st.session_state.message_history.append({"role": "user", "content": user_input})
            with st.chat_message("user"):
                st.markdown(user_input)

            st.session_state.message_history.append({"role": "ai", "content": response})
            with st.chat_message("ai"):
                st.markdown(response)
