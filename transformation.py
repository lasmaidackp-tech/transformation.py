import streamlit as st
import numpy as np

st.title("Matrix Transformation Webapp — Translation Only")
st.write("Aplikasi ini melakukan operasi translasi (translation) pada titik 2D menggunakan matriks transformasi.")

st.header("Input Titik")
x = st.number_input("Masukkan nilai x:", value=0.0)
y = st.number_input("Masukkan nilai y:", value=0.0)

st.header("Input Translasi")
tx = st.number_input("Masukkan nilai translasi Tx:", value=0.0)
ty = st.number_input("Masukkan nilai translasi Ty:", value=0.0)

if st.button("Hitung Translasi"):
    # Titik bentuk homogen
    point = np.array([x, y, 1])

    # Matriks translasi
    T = np.array([
        [1, 0, tx],
        [0, 1, ty],
        [0, 0, 1]
    ])

    # Hasil transformasi
    result = T @ point

    st.subheader("Matriks Translasi")
    st.write(T)

    st.subheader("Titik Awal")
    st.write(point[:2])

    st.subheader("Hasil Translasi")
    st.write(result[:2])
