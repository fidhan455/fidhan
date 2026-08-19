import streamlit as st
st.title('Calculator App Using Streamlit')
st.write("---------------------------")
num1 = st.number_input('Enter the First Number')
num2 = st.number_input('Enter the Second Number')
operation = st.radio(
    'Select the Operation',
    ('Add', 'Subtract', 'Multiply', 'Divide'))
ans = 0
if operation == 'Add':
    ans = num1 + num2
elif operation == 'Subtract':
    ans = num1 - num2
elif operation == 'Multiply':
    ans = num1 * num2
elif operation == 'Divide':
    if num2 != 0:
        ans = num1 / num2
    else:
        ans='not defined'
st.success(f'answer={ans}')
if st.button('calculate result'):
  calculate()
