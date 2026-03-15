import tkinter as tk
import pygame
from tkinter import messagebox
from PIL import Image, ImageTk

questions = {
    "Letter": {
        "questions": [
            "what letter is an animal?",
            "What letter stands for the ocean?",
            "what letter is a question?"
        ],
        "answers": ["B", "C", "Y"]
    },
    "Animal": {
        "questions": [
            'What key can run itself?',
            "what animal wears big black glasses on its face?",
            'What is the  most difficult key to turn?'
        ],
        "answers": ['Monkey', 'Panda', 'Donkey']
    },
    "Other": {
        "questions": [
            "What is black when it's clean and white when it's dirty?",
            "What's the beginning of eternity, the end of time and space; "
            "the beginning of end, and the end of every place?",
            "With which hand do you write?"
        ],
        "answers": ['blackboard', 'e', 'neither']
    }
}

# 初始化全局变量
score = 0
question_index = 0
attempts = 0
max_attempts = 3
selected_category = ""
time_limit = 10000  # 10秒的时间限制，单位为毫秒

now_questions = []
now_answer = []

time_left = int(time_limit / 1000)
timer = None  # 用于存储定时器的ID

# 主窗口
root = tk.Tk()
root.title("Quiz Game")

# 选择类别按钮的window
type_frame = tk.Frame(root)
type_frame.pack(pady=20)

# 答题的window，初始先隐藏
question_frame = tk.Frame(root)
question_frame.pack_forget()


# 播放胜利音效的函数
def play_victory_sound():
    pygame.mixer.music.load("victory_sound.wav")
    pygame.mixer.music.play()


# 播放失败音效的函数
def play_failure_sound():
    pygame.mixer.music.load("failure_sound.wav")
    pygame.mixer.music.play()


# 初始化pygame
pygame.mixer.init()


# 显示正确答案img
def show_correct_image():
    image_window = tk.Toplevel(root)
    image = Image.open('yesyesyes.jpg')
    img_label = ImageTk.PhotoImage(image.resize((2000, 1000)))
    label = tk.Label(image_window, image=img_label)
    label.image = img_label
    label.pack()
    image_window.after(2000, image_window.destroy)


# 显示错误答案img
def show_incorrect_image():
    image_window = tk.Toplevel(root)
    image = Image.open('nonono.jpg')
    img_label = ImageTk.PhotoImage(image.resize((2000, 1000)))
    label = tk.Label(image_window, image=img_label)
    label.image = img_label
    label.pack()
    image_window.after(2000, image_window.destroy)


# 选择题目类别后，初始化并显示答题界面
def start_quiz(category):
    global now_questions, now_answer, question_index, attempts, selected_category, timer
    selected_category = category
    now_questions = questions[category]["questions"]
    now_answer = questions[category]["answers"]
    question_index = 0
    attempts = 0
    update_question_attempts()
    type_frame.pack_forget()  # 隐藏选择类别界面
    question_frame.pack()  # 显示答题界面
    start_timer()  # 开始计时


def choice_button(type_name):
    return tk.Button(type_frame, text=type_name, font=("Helvetica", 10), command=lambda: start_quiz(type_name))


letter_btn = choice_button("Letter")
letter_btn.pack(side=tk.LEFT, padx=10)

animal_btn = choice_button("Animal")
animal_btn.pack(side=tk.LEFT, padx=10)

other_btn = choice_button("Other")
other_btn.pack(side=tk.LEFT, padx=10)


# 检查答案的函数
def check_guess():
    global score, question_index, attempts, timer
    user_guess = guess_ent.get().strip().lower()
    correct_answer = now_answer[question_index].lower()
    # 清除输入框内容
    guess_ent.delete(0, tk.END)

    if user_guess == correct_answer:
        score += 1

        show_correct_image()

        score_lbl.config(text=f"Score: {score}")
        play_victory_sound()
        # messagebox.showinfo("Correct!", "Correct Answer!")
        question_index += 1
        attempts = 0
        update_question_attempts()
        if question_index < len(now_questions):
            start_timer()  # 如果还有问题，重新开始计时
    else:
        handle_wrong_answer()


# 处理错误答案，包括时间到和尝试次数用尽的情况
def handle_wrong_answer():
    global score, question_index, attempts, timer
    attempts += 1
    attempt_lbl.config(text=f"Attempts: {attempts}/{max_attempts}")
    if attempts < max_attempts:
        messagebox.showwarning("Wrong!", f"Sorry, please try again.")
    else:
        show_incorrect_image()
        play_failure_sound()
        question_index += 1
        attempts = 0
    update_question_attempts()
    if question_index < len(now_questions):
        start_timer()  # 如果还有问题，重新开始计时


# 更新题目和尝试次数
def update_question_attempts():
    global question_index, attempts
    if question_index < len(now_questions):
        question_lbl.config(text=now_questions[question_index])
        attempt_lbl.config(text=f"Attempts: {attempts}/{max_attempts}")
        guess_ent.grid(row=2, column=0, pady=10)
        submit_btn.grid(row=3, column=0, pady=20)
        time_lbl.grid(row=4, column=0, pady=10)
        score_lbl.grid(row=5, column=0, pady=10)
    else:
        messagebox.showinfo("Game Over", f"Your final score is {score}!")
        root.destroy()


# 开始计时
def start_timer():
    global timer, time_left
    if timer:
        root.after_cancel(timer)  # 取消之前的定时器
    timer = root.after(1000, update_time)
    time_left = int(time_limit / 1000)


def update_time():
    global time_left, timer
    time_left -= 1
    time_lbl.config(text=f"Time left: {time_left}!")

    if time_left > 0:
        timer = root.after(1000, update_time)
    else:
        time_up()


# 时间到，自动调用此函数
def time_up():
    global question_index, attempts, time_left
    handle_wrong_answer()
    time_left = int(time_limit / 1000)  # 重置


question_lbl = tk.Label(question_frame, text='', font=("Helvetica", 12))
question_lbl.grid(row=0, column=0)

attempt_lbl = tk.Label(question_frame, text=f"Attempts: {attempts + 1}/{max_attempts}", font=("Helvetica", 8))
attempt_lbl.grid(row=1, column=0)

guess_ent = tk.Entry(question_frame, font=("Helvetica", 10))
guess_ent.grid(row=2, column=0, pady=10)

submit_btn = tk.Button(question_frame, text="Submit Answer", font=("Helvetica", 10), command=check_guess)
submit_btn.grid(row=3, column=0, pady=20)

time_lbl = tk.Label(question_frame, text=f"Time left: {time_left}!", font=("Helvetica", 8))
time_lbl.grid(row=4, column=0, pady=10)

score_lbl = tk.Label(question_frame, text=f"Score: {score}", font=("Helvetica", 10))
score_lbl.grid(row=5, column=0, pady=10)

root.mainloop()
