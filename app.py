import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM

def get_blog(input_text,no_words,blog_style):
    
    llm=OllamaLLM(model="phi3:mini",temperature=0.7,max_new_tokens=256)
   
    template="""  Write a {no_words}-word blog article about "{input_text}" 
    for an audience of "{blog_style}". 
    Make sure it is:
    - engaging
    - informative
    - easy to read
    """
    prompt=PromptTemplate(input_variables=["input_text","no_words","blog_style"],
    template=template
    )
    final_prompt=prompt.format(input_text=input_text,no_words=no_words,blog_style=blog_style)
    response=llm.invoke(final_prompt)
    print(response)
    return response

st.set_page_config(page_title="Blog Generation App", 
                   layout="centered",initial_sidebar_state="collapsed")
st.header("Blog Generation App")

input_text=st.text_input("Enter a topic for the blog post:")

col1,col2=st.columns([5,5])

with col1:
    no_words=st.text_input("Enter number of words for the blog post:")
with col2:
    blog_style=st.selectbox("Writing the blog for:",
                            ('Common Audience','Researchers','Children','Professionals'),index=0)

submit=st.button("Generate ")

if submit:
    st.write(get_blog(input_text,no_words,blog_style))
