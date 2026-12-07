# # ნომერი 1, რაღაც არ მოსწონდა და ვერ მივხვდი,რა
# import streamlit as st
#
# st.title("👋 მისალმების ბარათი")
#
# name_input = st.text_input("სახელი")
# age = st.number_input("ასაკი", min_value=1, max_value=120, value=20, step=1)
# city = st.selectbox("ქალაქი", ["თბილისი", "ბათუმი", "ქუთაისი", "რუსთავი"])
#
# if st.button("მისალმება"):
#     name = name_input.strip()
#     if not name:
#         st.warning("გთხოვთ, შეიყვანოთ სახელი.")
#     else:
#         st.success(f"გამარჯობა, {name}! ასაკი: {age}, ქალაქი: {city}.")
#         if age < 18:
#             st.info("შენ ჯერ არასრულწლოვანი ხარ 🙂")
#
#
# # streamlit run C:\Users\Dato\PycharmProjects\PythonProject1\Homework_7.XII.2026.py [ana, 19]

# #სავარჯიშო 2. აქაც იგივე რაღაც არ მოეწონა
# import streamlit as st
#
# st.title("ანგარიშის გამყოფი")
#
# bill = st.number_input("ანგარიში (₾)", min_value=0.0, value=0.0, step=1.0)
# tip_percent = st.slider("მომსახურების საკომისიო (%)", min_value=0, max_value=30, value=10)
# people = st.number_input("ადამიანების რაოდენობა", min_value=1, value=2, step=1)
#
# if bill == 0:
#     st.info("შეიყვანეთ ანგარიშის თანხა.")
# else:
#     tip_amount = bill * (tip_percent / 100)
#     total = bill + tip_amount
#     per_person = total / people
#
#     col1, col2, col3 = st.columns(3)
#     col1.metric("საკომისიო", f"{tip_amount:.2f} ₾")
#     col2.metric("სულ", f"{total:.2f} ₾")
#     col3.metric("თითოეულზე", f"{per_person:.2f} ₾")
#
# #streamlit run C:\Users\Dato\PycharmProjects\PythonProject1\Homework_7.XII.2026.py [ARGUMENTS]