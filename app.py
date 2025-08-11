import streamlit as st
import pandas as pd
import gspread
from google.oauth2.service_account import Credentials

# Set page config first
st.set_page_config(page_title="Data Akomodasi", layout="wide")

SCOPES = [
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/drive'
]

@st.cache_resource
def connect_to_google_sheets():
    try:
        # Load credentials from Streamlit secrets
        creds = Credentials.from_service_account_info(
            st.secrets["gcp_service_account"],
            scopes=SCOPES
        )
        
        client = gspread.authorize(creds)
        spreadsheet = client.open("Data Akomodasi")
        worksheet = spreadsheet.worksheet("Villa, Hotel, Resort Sidemen")
        worksheet_2 = spreadsheet.worksheet("Villa, Hotel, Resort Amed")
        worksheet_3 = spreadsheet.worksheet("Villa, Hotel, Resort Abang")
      
        return worksheet, worksheet_2, worksheet_3
    except gspread.exceptions.SpreadsheetNotFound:
        st.error("Spreadsheet 'Data Akomodasi' tidak ditemukan. Pastikan nama sudah benar dan Service Account memiliki akses.")
        return None, None, None
    except Exception as e:
        st.error(f"Gagal terhubung ke Google Sheets: {e}")
        st.error("Pastikan semua field di secrets sudah diisi dengan benar, terutama private_key.")
        return None, None, None

def get_sheet_data(worksheet):

    try:
        data = worksheet.get_all_records()
        if data:
            return pd.DataFrame(data)
        else:
            return pd.DataFrame()
    except Exception as e:
        st.error(f"Error reading data: {e}")
        return pd.DataFrame()

# Connect to Google Sheets
worksheet, worksheet_2, worksheet_3 = connect_to_google_sheets()

# Check if connection was successful
if worksheet is None or worksheet_2 is None or worksheet_3 is None:
    st.error("Tidak dapat terhubung ke Google Sheets. Silakan periksa konfigurasi.")
    st.stop()

# Judul utama aplikasi web.
st.title('🏡 Database Akomodasi')
st.write('Situs ini menampilkan data akomodasi dari Google Spreadsheet.')

# Membuat tab untuk setiap sheet.
tab1, tab2, tab3 = st.tabs(["Villa Sidemen", "Villa Amed", "Villa Abang"])

with tab1:
    st.header("Data Villa di Sidemen")
    df_sidemen = get_sheet_data(worksheet)
    if not df_sidemen.empty:
        st.dataframe(df_sidemen, use_container_width=True)
    else:
        st.warning("Tidak ada data untuk ditampilkan")

with tab2:
    st.header("Data Villa di Amed")
    df_amed = get_sheet_data(worksheet_2)
    if not df_amed.empty:
        st.dataframe(df_amed, use_container_width=True)
    else:
        st.warning("Tidak ada data untuk ditampilkan")

with tab3:
    st.header("Data Villa di Abang")
    df_abang = get_sheet_data(worksheet_3)
    if not df_abang.empty:
        st.dataframe(df_abang, use_container_width=True)
    else:
        st.warning("Tidak ada data untuk ditampilkan")