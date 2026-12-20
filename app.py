import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo dữ liệu
data = {
    'Họ tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [8.0, 9.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.0, 9.5],
    'Giữa kỳ': [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.5, 9.0],
    'Cuối kỳ': [8.0, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 6.5, 7.5, 9.5]
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết & Xếp loại
df['Tổng kết'] = (0.2 * df['Chuyên cần'] + 0.3 * df['Giữa kỳ'] + 0.5 * df['Cuối kỳ']).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

# 3. Hiển thị bảng điểm
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# 4. Hiển thị thống kê
st.subheader("Thống kê lớp học")
diem_tb = df['Tổng kết'].mean()
sv_max = df.loc[df['Tổng kết'].idxmax()]
sv_min = df.loc[df['Tổng kết'].idxmin()]
so_sv_dat = (df['Tổng kết'] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
    st.metric("Số sinh viên đạt (>= 5.0)", f"{so_sv_dat}/10")
with col2:
    st.write(f"**Cao nhất:** {sv_max['Họ tên']} ({sv_max['Tổng kết']} điểm)")
    st.write(f"**Thấp nhất:** {sv_min['Họ tên']} ({sv_min['Tổng kết']} điểm)")

# 5. Tra cứu từng sinh viên bằng Selectbox
st.subheader("Tra cứu điểm sinh viên")
ten_sv = st.selectbox("Chọn sinh viên:", df['Họ tên'])
sv_duoc_chon = df[df['Họ tên'] == ten_sv].iloc[0]

st.info(
    f"**Chuyên cần:** {sv_duoc_chon['Chuyên cần']} | "
    f"**Giữa kỳ:** {sv_duoc_chon['Giữa kỳ']} | "
    f"**Cuối kỳ:** {sv_duoc_chon['Cuối kỳ']} | "
    f"**Tổng kết:** {sv_duoc_chon['Tổng kết']} | "
    f"**Xếp loại:** {sv_duoc_chon['Xếp loại']}"
)

# 6. Hiển thị biểu đồ
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df['Họ tên'], df['Tổng kết'], color='#5D9CEC')
ax.set_xlim(0, 10)
ax.set_xlabel('Điểm tổng kết')
ax.set_ylabel('Sinh viên')
ax.set_title('Điểm tổng kết của 10 sinh viên')
ax.invert_yaxis()
ax.grid(axis='x', linestyle='--', alpha=0.6)
st.pyplot(fig)

# 7. Thông tin người tạo (chữ nhỏ ở cuối trang)
st.divider()
st.caption("Người tạo ứng dụng: Nguyễn Cao Hoàng Sơn - MSSV: 051208003876")
