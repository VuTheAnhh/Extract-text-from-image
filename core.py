import os
import pytesseract
from PIL import Image
from tkinter import Tk, Label, Button, filedialog, PhotoImage, Scrollbar, Text, Frame, BOTH, RIGHT, Y, LEFT

pytesseract.pytesseract.tesseract_cmd = r'C:\Users\THIS PC\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'

def resource_path(relative_path):
    """Hàm này giúp tìm đúng đường dẫn file trong cả môi trường dev và khi đóng gói"""
    try:
        # PyInstaller tạo thư mục tạm và lưu path trong _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    
    return os.path.join(base_path, relative_path)

def extract_text_from_multiple_images(image_folder_path, output_box):
    output_box.delete(1.0, 'end')  # Clear old content
    extracted_text = ""
    for filename in os.listdir(image_folder_path):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
            image_path = os.path.join(image_folder_path, filename)
            try:
                img = Image.open(image_path)
                text = pytesseract.image_to_string(img)
                extracted_text += f"--- {filename} ---\n{text}\n\n"
                img.close()
            except Exception as e:
                output_box.insert('end', f"❌ Lỗi xử lý {filename}: {e}\n")
    if extracted_text:
        output_box.insert('end', "✅ Đã xử lý xong.\n\n")
        output_box.insert('end', extracted_text)
    else:
        output_box.insert('end', "⚠️ Không có ảnh hợp lệ để xử lý.\n")

def extract_text_from_one_image(file_path, output_box):
    output_box.delete(1.0, 'end')
    try:
        img = Image.open(file_path)
        text = pytesseract.image_to_string(img)
        output_box.insert('end', f"✅ Đã xử lý: {file_path}\n\n")
        output_box.insert('end', text)
        img.close()
    except Exception as e:
        output_box.insert('end', f"❌ Lỗi xử lý ảnh: {e}\n")

def choose_folder():
    folder = filedialog.askdirectory()
    if folder:
        extract_text_from_multiple_images(folder, output_box)

def choose_file():
    file_path = filedialog.askopenfilename()
    if file_path:
        extract_text_from_one_image(file_path, output_box)

# GUI Setup
window = Tk()
img = PhotoImage(file=resource_path("git-icon.png"))
window.iconphoto(False, img)
window.title("Extract text from image")
window.geometry("700x500")

# Khung chính để chia bên trái - phải
top_frame = Frame(window)
top_frame.pack(padx=10, pady=10, fill='x')

# Khung bên trái: chứa ảnh
left_frame = Frame(top_frame)
left_frame.pack(side='right', padx=10)

img_display = PhotoImage(file=resource_path("git.png"))
image_label = Label(left_frame, image=img_display)
image_label.pack()

# Khung bên phải: chứa label + button
right_frame = Frame(top_frame)
right_frame.pack(side='left', padx=10, anchor='n')

label1 = Label(right_frame, text="Select an image (extract one image):")
label1.pack(anchor='w', pady=5)

button1 = Button(right_frame, text="Select an image", command=choose_file, bg="#3188D8", fg="white")
button1.pack(anchor='w', pady=5)

label2 = Label(right_frame, text="Select a folder (extract multiple images):")
label2.pack(anchor='w', pady=5)

button2 = Button(right_frame, text="Select a folder", command=choose_folder, bg="#4CAF50", fg="white")
button2.pack(anchor='w', pady=5)

# Frame for output box and scrollbar
output_frame = Frame(window)
output_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

scrollbar = Scrollbar(output_frame)
scrollbar.pack(side=RIGHT, fill=Y)

output_box = Text(output_frame, wrap="word", yscrollcommand=scrollbar.set)
output_box.pack(fill=BOTH, expand=True)
scrollbar.config(command=output_box.yview)

window.mainloop()
