import tkinter as tk
from tkinter import font

# --- 기본 창 설정 ---
window = tk.Tk()
window.title("오늘의 정보")
window.geometry("600x400")

# --- 전체적인 스타일 설정 ---
# 창 배경색 설정
window.configure(bg='#f0f0f0')
# 기본 폰트 설정
default_font = font.Font(family="Malgun Gothic", size=12)
title_font = font.Font(family="Malgun Gothic", size=16, weight="bold")

# --- 상단: 현재 날씨 정보 프레임 ---
# LabelFrame을 사용하여 구역을 나누고 제목을 표시합니다.
weather_frame = tk.LabelFrame(window, text="현재 날씨", font=title_font, labelanchor="n", bd=2, relief="groove", bg='#ffffff', padx=15, pady=15)
weather_frame.pack(fill="both", expand=True, padx=20, pady=(20, 10))

# 날씨 정보가 표시될 라벨
# 실제 데이터를 가져오기 전, 임시 텍스트를 표시합니다.
weather_info_label = tk.Label(weather_frame, text="날씨 정보를 가져오는 중입니다...", font=default_font, bg='#ffffff')
weather_info_label.pack(pady=20)


# --- 하단: 버스 도착 정보 프레임 ---
# LabelFrame을 사용하여 구역을 나누고 제목을 표시합니다.
bus_frame = tk.LabelFrame(window, text="버스 도착 정보", font=title_font, labelanchor="n", bd=2, relief="groove", bg='#ffffff', padx=15, pady=15)
bus_frame.pack(fill="both", expand=True, padx=20, pady=(10, 20))

# 버스 도착 정보가 표시될 라벨
# 실제 데이터를 가져오기 전, 임시 텍스트를 표시합니다.
bus_info_label = tk.Label(bus_frame, text="버스 도착 정보를 가져오는 중입니다...", font=default_font, bg='#ffffff')
bus_info_label.pack(pady=20)


# --- 메인 루프 실행 ---
# 창이 화면에 표시되고 사용자 입력을 기다립니다.
window.mainloop()
