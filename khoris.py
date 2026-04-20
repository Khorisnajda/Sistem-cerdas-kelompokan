    import streamlit as st

    # --- 1. TAMPILAN ANTARMUKA (UI) ---
    st.set_page_config(page_title="Rekomendasi Rakitan PC", page_icon="🖥️")
    st.title("🖥️ Sistem Pakar Rakitan PC")
    st.write("Anggota : \n- Ahmad Samhan (2313010642) \n- Khoris Najda (2313010623) \n- Bagas Dzaki (2313010636)")
    st.divider()

    # --- 2. INPUT FAKTA DARI PENGGUNA (5 Fakta) ---
    st.subheader("⚙️ Kriteria Kebutuhan PC:")

    col1, col2 = st.columns(2)
    with col1:
        fakta_tujuan = st.selectbox("1. Apa kegunaan utama PC ini?", ["Pilih", "Tugas Kantor / Sekolah / Browsing", "Gaming eSports & AAA", "Video Editing / Content Creation"])
        fakta_budget = st.selectbox("2. Berapa kisaran anggaran (Budget)?", ["Pilih", "Cuma 50 Ribu (Rp 50.000)", "Entry-Level (Di bawah Rp 5 Juta)", "Mid-Range (Rp 5 - 10 Juta)", "High-End (Rp 10 - 20 Juta)", "Enthusiast (Di atas Rp 20 Juta)"])
        fakta_ukuran = st.selectbox("3. Preferensi ukuran casing PC?", ["Pilih", "Standar / Besar (ATX/mATX)", "Kecil & Ringkas (Mini-ITX)"])

    with col2:
        fakta_brand_cpu = st.selectbox("4. Preferensi merek Prosesor (CPU)?", ["Pilih", "Bebas / Yang Paling Worth It", "Kubu Biru (Intel)", "Kubu Merah (AMD)"])
        # Pertanyaan ke-5 diubah menjadi VGA sesuai permintaan
        fakta_brand_vga = st.selectbox("5. Preferensi merek Kartu Grafis (VGA)?", ["Pilih", "Bebas / Terserah", "Kubu Hijau (NVIDIA)", "Kubu Merah (AMD Radeon)"])

    st.divider()

    # --- 3. MESIN INFERENSI (Aturan IF-THEN Dinamis) ---
    if st.button("🔍 Racik PC Saya!"):
        
        # Validasi input
        if "Pilih" in [fakta_tujuan, fakta_budget, fakta_ukuran, fakta_brand_cpu, fakta_brand_vga]:
            st.warning("⚠️ Harap lengkapi semua 5 pertanyaan di atas bang!")
        else:
            
            # ==========================================
            # JOKE RULE: BUDGET 50 RIBU (EASTER EGG)
            # ==========================================
            if fakta_budget == "Cuma 50 Ribu (Rp 50.000)":
                st.error("""
                🥷 **REKOMENDASI: JALUR NINJA (TIDAK DISARANKAN)**
                
                * **Modal Utama:** Linggis, Masker Hitam, dan Karung Beras.
                * **Target Operasi:** Ambil di Warnet terdekat atau bongkar PC di Lab Komputer Sekolah pas satpam lagi tidur.
                * **Perhatian:** Risiko ditanggung penumpang (dan hukum pidana). Mending duit 50 ribunya dipake buat beli Nasi Padang sambil nabung bang! 🤣
                """)
                st.stop() # Hentikan proses agar tidak muncul rekomendasi lain
                
                
            # ==========================================
            # LOGIKA PENENTUAN KOMPONEN BERDASARKAN BRAND
            # ==========================================
            cpu_choice = ""
            vga_choice = ""
            ram_storage = ""
            
            # 1. Tentukan Komponen Berdasarkan Budget & Brand
            if fakta_budget == "Entry-Level (Di bawah Rp 5 Juta)":
                cpu_choice = "Intel Core i3-12100F" if fakta_brand_cpu == "Kubu Biru (Intel)" else "AMD Ryzen 5 4600G" if fakta_brand_cpu == "Kubu Merah (AMD)" else "Intel Core i3-12100F / AMD Ryzen 5 4600G"
                vga_choice = "NVIDIA GTX 1650 (Bekas)" if fakta_brand_vga == "Kubu Hijau (NVIDIA)" else "AMD Radeon RX 580 (Bekas)" if fakta_brand_vga == "Kubu Merah (AMD Radeon)" else "Radeon Vega (IGP) / RX 580 Bekas"
                ram_storage = "16GB (2x8GB) DDR4 & 512GB NVMe SSD."
                
            elif fakta_budget == "Mid-Range (Rp 5 - 10 Juta)":
                cpu_choice = "Intel Core i5-12400F" if fakta_brand_cpu == "Kubu Biru (Intel)" else "AMD Ryzen 5 5600" if fakta_brand_cpu == "Kubu Merah (AMD)" else "Intel Core i5-12400F / AMD Ryzen 5 5600"
                vga_choice = "NVIDIA RTX 3060 12GB" if fakta_brand_vga == "Kubu Hijau (NVIDIA)" else "AMD Radeon RX 6600 8GB" if fakta_brand_vga == "Kubu Merah (AMD Radeon)" else "AMD RX 6600 (Best Value)"
                ram_storage = "16GB (2x8GB) DDR4 3200MHz & 1TB NVMe SSD."

            elif fakta_budget == "High-End (Rp 10 - 20 Juta)":
                cpu_choice = "Intel Core i5-13600K" if fakta_brand_cpu == "Kubu Biru (Intel)" else "AMD Ryzen 5 7600X" if fakta_brand_cpu == "Kubu Merah (AMD)" else "AMD Ryzen 5 7600X (Soket AM5 Future-proof)"
                vga_choice = "NVIDIA RTX 4070 SUPER" if fakta_brand_vga == "Kubu Hijau (NVIDIA)" else "AMD Radeon RX 7800 XT" if fakta_brand_vga == "Kubu Merah (AMD Radeon)" else "NVIDIA RTX 4070 SUPER"
                ram_storage = "32GB (2x16GB) DDR5 6000MHz & 1TB NVMe SSD Gen 4."
                
            elif fakta_budget == "Enthusiast (Di atas Rp 20 Juta)":
                cpu_choice = "Intel Core i9-14900K" if fakta_brand_cpu == "Kubu Biru (Intel)" else "AMD Ryzen 7 7800X3D (Raja Gaming)" if fakta_brand_cpu == "Kubu Merah (AMD)" else "AMD Ryzen 7 7800X3D"
                vga_choice = "NVIDIA RTX 4080 SUPER / RTX 4090" if fakta_brand_vga == "Kubu Hijau (NVIDIA)" else "AMD Radeon RX 7900 XTX" if fakta_brand_vga == "Kubu Merah (AMD Radeon)" else "NVIDIA RTX 4090"
                ram_storage = "32GB / 64GB DDR5 6000MHz CL30 & 2TB NVMe SSD Gen 4."

            # 2. Modifikasi tambahan berdasarkan Ukuran & Tujuan
            catatan = "Rekomendasi ini sudah seimbang dan tidak *bottleneck*."
            if fakta_ukuran == "Kecil & Ringkas (Mini-ITX)":
                catatan += " **Karena kamu pilih Mini-ITX, PASTIKAN kamu beli Motherboard ITX dan Power Supply SFX ya!**"
            
            if fakta_tujuan == "Video Editing / Content Creation" and fakta_brand_vga == "Kubu Merah (AMD Radeon)":
                catatan += " *(Saran: Untuk Adobe Premiere Pro, VGA NVIDIA biasanya lebih stabil, tapi AMD Radeon barusan tetep kenceng kok!)*"

            # ==========================================
            # OUTPUT HASIL AKHIR
            # ==========================================
            st.success("✨ Analisis Selesai! Berikut spesifikasi PC racikan sistem:")
            st.info(f"""
            💻 **HASIL RAKITAN PC KAMU:**
            * **Prosesor (CPU):** {cpu_choice}
            * **Kartu Grafis (VGA):** {vga_choice}
            * **RAM & Storage:** {ram_storage}
            
            📌 **Catatan Sistem:** {catatan}
            """)

    st.divider()

    # --- 4. KNOWLEDGE BASE & REFERENSI ---
    st.subheader("📚 Sumber & Fakta Hardware")
    with st.expander("Klik di sini untuk info seputar pemilihan part PC"):
        st.markdown("""
        1. **Kenapa Intel Core i5 / Ryzen 5 jadi favorit?** Karena punya 6 core yang sudah sangat pas untuk gaming masa kini tanpa mubazir harga.
        2. **NVIDIA vs AMD Radeon:** NVIDIA menang telak di fitur *Ray Tracing* dan untuk kebutuhan rendering AI/Video. Tapi kalau buat *pure gaming* (fps tinggi) dengan harga murah, AMD Radeon seringkali ngasih performa (*rasterization*) lebih baik di harga yang sama.
        3. **Awas PSU Abal-abal!** Rakitan mahal tapi pakai Power Supply murahan ibarat nunggu bom waktu meledak. Cek list PSU bagus di tier-list internasional.
        """)