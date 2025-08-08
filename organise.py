from docx.api import Document
import os, shutil
import spacy
import numpy as np
from rake_nltk import Rake
import nltk
from nltk.corpus import stopwords
from nltk import punkt
import string 
import streamlit as st
import tempfile

nlp = spacy.load("en_core_web_lg")

# Streamlit interface to get file path from user
st.title("Document Sorter")

file_to_sort = st.text_input("Enter the full path of the .docx file to sort:", value="/Users/sriramvarma/Desktop/Mini/RawData/")
start_sort = st.button("Sort and Move File")

if start_sort and file_to_sort:
    mkey = ""
    pkey = ""
    ckey = ""
    file = Document("/Users/sriramvarma/Desktop/Mini/Keywords/MathKeywords2.docx")
    for p in file.paragraphs:
        mkey += p.text +" "
    file = Document("/Users/sriramvarma/Desktop/Mini/Keywords/chemKeywords.docx")
    for p in file.paragraphs:
        ckey += p.text+ " "
    file = Document("/Users/sriramvarma/Desktop/Mini/Keywords/PhysKeywords.docx")
    for p in file.paragraphs:
        pkey += p.text + " "
    mkey = mkey.lower()
    pkey = pkey.lower()
    ckey = ckey.lower()
    mkey = nlp(mkey)
    pkey = nlp(pkey)
    ckey = nlp(ckey)
    test = Document(file_to_sort)
    r = Rake()
    content = ""
    for p in test.paragraphs:
        content+= p.text
        content = content.replace("\n"," ")
    con = ""
    for i in content:
        if(ord(i) == 32 or (ord(i) > 64 and ord(i) < 91) or (ord(i) > 96 and ord(i) < 123)):
            con+=i
        else:
            con+=" "
    con = nlp(con)
    con_noun = " ".join([token.lemma_ for token in con if token.pos_ == "NOUN"])
    conkey = nlp(con_noun)
    c = conkey.similarity(ckey)
    m = conkey.similarity(mkey)
    p = conkey.similarity(pkey)
    if m>p and m>c:
        shutil.move(file_to_sort, "/Users/sriramvarma/Desktop/Mini/DataSet/Math")
        st.success("File moved to Math dataset.")
    elif p>m and p>c:
        shutil.move(file_to_sort, "/Users/sriramvarma/Desktop/Mini/DataSet/Physics")
        st.success("File moved to Physics dataset.")
    else:
        shutil.move(file_to_sort, "/Users/sriramvarma/Desktop/Mini/DataSet/Chemistry")
        st.success("File moved to Chemistry dataset.")
    st.write("Done")
