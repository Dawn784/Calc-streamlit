import streamlit as st
st.title("Mini Calculator")
n1=st.number_input("Enter 1st number: ")
n2=st.number_input("Enter 2nd number: ")
op=st.radio("Enter operation: ",('Add','Sub','Mul','Div'),horizontal=True)
if op=='Add':
    ans=n1+n2
    st.success("Addition: {}.".format(ans))
if op=='Sub':
    ans=n1-n2
    st.success("Subtraction: {}.".format(ans))
if op=='Mul':
    ans=n1*n2
    st.success("Multiplication: {}.".format(ans))
if op=='Div':
    ans=n1/n2
    st.success("Division: {}.".format(ans))