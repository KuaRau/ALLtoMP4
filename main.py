import tkinter as tk
from tkinter import filedialog, messagebox
import moviepy as mp
import os

def select_input_file():

    file_path = filedialog.askopenfilename(
        title="Выберите видеофайл",
        filetypes=(
            ("Видеофайлы", "*.avi *.mov *.h264 *.mp4 *.mkv *.flv *.wmv"),
            ("Все файлы", "*.*")
        )
    )
    if file_path:
        input_file_path.set(file_path)

def select_output_folder():

    folder_path = filedialog.askdirectory(title="Выберите папку для сохранения")
    if folder_path:
        output_folder_path.set(folder_path)

def convert_to_mp4():

    input_path = input_file_path.get()
    output_folder = output_folder_path.get()

    if not input_path:
        messagebox.showerror("Ошибка", "Пожалуйста, выберите входной файл.")
        return

    if not output_folder:
        messagebox.showerror("Ошибка", "Пожалуйста, выберите папку для сохранения.")
        return

    try:

        file_name = os.path.splitext(os.path.basename(input_path))[0]
        output_path = os.path.join(output_folder, f"{file_name}.mp4")


        video_clip = mp.VideoFileClip(input_path)


        video_clip.write_videofile(output_path, codec='libx264', audio_codec='aac')

        messagebox.showinfo("Успех", f"Файл успешно сконвертирован и сохранен как:\n{output_path}")

    except Exception as e:
        messagebox.showerror("Ошибка конвертации", f"Произошла ошибка:\n{e}")
    finally:
        if 'video_clip' in locals():
            video_clip.close()

# интерфейс
root = tk.Tk()
root.title("Конвертер видео в MP4")
root.geometry("500x250")

input_file_path = tk.StringVar()
output_folder_path = tk.StringVar()


input_frame = tk.Frame(root)
input_frame.pack(pady=10, padx=10, fill='x')

input_label = tk.Label(input_frame, text="Входной файл:")
input_label.pack(side='left')

input_entry = tk.Entry(input_frame, textvariable=input_file_path, width=40)
input_entry.pack(side='left', expand=True, fill='x', padx=5)

input_button = tk.Button(input_frame, text="Выбрать...", command=select_input_file)
input_button.pack(side='left')


output_frame = tk.Frame(root)
output_frame.pack(pady=10, padx=10, fill='x')

output_label = tk.Label(output_frame, text="Конечная папка:")
output_label.pack(side='left')

output_entry = tk.Entry(output_frame, textvariable=output_folder_path, width=40)
output_entry.pack(side='left', expand=True, fill='x', padx=5)

output_button = tk.Button(output_frame, text="Выбрать...", command=select_output_folder)
output_button.pack(side='left')

# --- Кнопка конвертации ---
convert_button = tk.Button(root, text="Конвертировать в MP4", command=convert_to_mp4, font=("Arial", 12, "bold"))
convert_button.pack(pady=20)


root.mainloop()