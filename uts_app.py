import streamlit as st
import base64
import os
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

st.set_page_config(page_title="AES Encryption App", layout="centered")

st.title("🔐 AES Encryption & Decryption")
st.write("Masukkan plaintext dan kunci untuk melakukan enkripsi atau dekripsi AES (mode ECB).")

# ===============================
# Bagian Input Plaintext
# ===============================
plaintext = st.text_area("📝 Plaintext", placeholder="Masukkan teks yang akan dienkripsi")

# ===============================
# Bagian Input Kunci
# ===============================
st.subheader("Kunci AES (Base64)")
key_option = st.radio(
    "Pilih cara input kunci",
    ("Generate baru", "Masukkan manual")
)

key_b64 = ""

if key_option == "Generate baru":
    key_length = st.selectbox("Pilih panjang kunci", ("AES-128 (16 byte)", "AES-192 (24 byte)", "AES-256 (32 byte)"))

    if key_length == "AES-128 (16 byte)":
        key_bytes = os.urandom(16)
    elif key_length == "AES-192 (24 byte)":
        key_bytes = os.urandom(24)
    else:
        key_bytes = os.urandom(32)

    key_b64 = base64.b64encode(key_bytes).decode('utf-8')
    st.success(f"Kunci (Base64): {key_b64}")

elif key_option == "Masukkan manual":
    key_input = st.text_input("Masukkan kunci dalam format Base64")

    if key_input:
        try:
            key_bytes = base64.b64decode(key_input)
            # validasi panjang kunci
            if len(key_bytes) not in (16, 24, 32):
                st.error("❌ Panjang kunci tidak valid. Gunakan 16, 24, atau 32 byte.")
                key_bytes = b""
            else:
                key_b64 = key_input
        except Exception:
            st.error("❌ Format Base64 tidak valid.")
            key_bytes = b""
    else:
        key_bytes = b""

# ===============================
# Tombol Enkripsi & Dekripsi
# ===============================
col1, col2 = st.columns(2)

with col1:
    enc_button = st.button("🔒 Enkripsi")
with col2:
    dec_button = st.button("🔓 Dekripsi")

# ===============================
# Proses Enkripsi
# ===============================
if enc_button:
    if not plaintext or not key_bytes:
        st.error("❗ Isi plaintext dan kunci dulu.")
    else:
        cipher = AES.new(key_bytes, AES.MODE_ECB)
        ciphertext_bytes = cipher.encrypt(pad(plaintext.encode('utf-8'), AES.block_size))
        ciphertext_b64 = base64.b64encode(ciphertext_bytes).decode('utf-8')

        st.success("✅ Enkripsi Berhasil!")
        st.code(ciphertext_b64, language="text")

# ===============================
# Proses Dekripsi
# ===============================
if dec_button:
    ciphertext_input = st.text_area("Masukkan ciphertext (Base64) untuk dekripsi")
    if not ciphertext_input or not key_bytes:
        st.error("❗ Isi ciphertext dan kunci dulu.")
    else:
        try:
            ciphertext_bytes = base64.b64decode(ciphertext_input)
            cipher = AES.new(key_bytes, AES.MODE_ECB)
            decrypted_bytes = unpad(cipher.decrypt(ciphertext_bytes), AES.block_size)
            decrypted_text = decrypted_bytes.decode('utf-8')
            st.success("✅ Dekripsi Berhasil!")
            st.code(decrypted_text, language="text")
        except Exception as e:
            st.error(f"❌ Dekripsi gagal: {e}")
