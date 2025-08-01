from pathlib import Path
from tkinter import Tk, Canvas, Button, PhotoImage, Frame, Label, Entry
from PIL import Image, ImageTk
import cv2
import HandTrackingModule as htm

OUTPUT_PATH = Path(__file__).parent

ASSETS_PATH_main = Path(r"D:\VS codes\GUI_Last\GUI_Last\assets\frame0")
ASSETS_PATH_frame1 = Path(r"D:\VS codes\GUI_Last\GUI_Last\assets\frame1")
ASSETS_PATH_frame2 = Path(r"D:\VS codes\GUI_Last\GUI_Last\assets\frame2")
ASSETS_PATH_frame3 = Path(r"D:\VS codes\GUI_Last\GUI_Last\assets\frame3")
ASSETS_PATH_frame4 = Path(r"D:\VS codes\GUI_Last\GUI_Last\assets\frame4")

def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH_main / Path(path)

window = Tk()
window.title('Vmouse')
window.iconbitmap('D:\VS codes\GUI_Last\GUI_Last\stark_project_with_out_word-01.ico')
window.geometry("900x600")
window.configure(bg = "#37539E")

container = Frame(window)
container.pack(fill="both", expand=True)

# Create frames to hold the canvas and other widgets
main_frame = Frame(container, bg="#37539E")
hand_tracking_frame = Frame(container, bg="#37539E")
micros_frame = Frame(container, bg="#37539E")
Shortcut_frame = Frame(container, bg="#37539E")
SC_Geasture_frame = Frame(container, bg="#37539E")

# Place the frames
for frame in (main_frame, hand_tracking_frame, micros_frame, Shortcut_frame, SC_Geasture_frame):
    frame.place(relwidth=1, relheight=1)

def show_frame(frame_to_show):
    frame_to_show.tkraise()

# Create main canvas
main_canvas = Canvas(
    main_frame,
    bg="#37539E",
    height=600,
    width=900,
    bd=0,
    highlightthickness=0,
    relief="ridge"
)
main_canvas.place(x=0, y=0)

# Create rectangles and buttons on the canvas
main_canvas.create_rectangle(
    0.0,
    0.0,
    210.0,
    600.0,
    fill="#18274C",
    outline=""
)

import tkinter as tk
import webbrowser
import os

Video_label1 = Label(main_frame, bg="#3A3737")
Video_label1.place(x=562, y=340, width=320, height=240)



main_image_1 = PhotoImage(
    file=relative_to_assets("image_1.png")
)
image_1 = main_canvas.create_image(
    105.0,
    80.0,
    image=main_image_1
)

main_canvas.create_rectangle(
    -5.0,
    155.0,
    210.0,
    160.0,
    fill="#FFFFFF",
    outline=""
)

main_button_1 = PhotoImage(
    file=relative_to_assets("button_1.png")
)
button_1 = Button(
    main_frame,
    image=main_button_1,
    borderwidth=0,
    highlightthickness=0,
    command=lambda:print("button_1 clicked"),
    relief="flat"
)
button_1.place(
    x=11.0,
    y=183.0,
    width=180.0,
    height=60.0
)

main_button_2 = PhotoImage(
    file=relative_to_assets("button_2.png")
)
button_2 = Button(
    main_frame,
    image=main_button_2,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: show_frame(micros_frame),
    relief="flat"
)
button_2.place(
    x=11.0,
    y=247.0,
    width=180.0,
    height=60.0
)

main_canvas.create_rectangle(
    -5.0,
    508.0,
    210.0,
    513.0,
    fill="#FFFFFF",
    outline=""
)

main_button_3 = PhotoImage(
    file=relative_to_assets("button_3.png")
)
button_3 = Button(
    main_frame,
    image=main_button_3,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print("button_3 clicked"),
    relief="flat"
)
button_3.place(
    x=3.0,
    y=521.0,
    width=204.0,
    height=73.0
)

main_canvas.create_text(
    562.0,
    6.0,
    anchor="nw",
    text="Cam",
    fill="#FFFFFF",
    font=("Sitara Regular", 30*-1)
)

main_button_4 = PhotoImage(
    file=relative_to_assets("button_4.png")
)
button_4 = Button(
    window,
    image=main_button_4,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: toggle_camera(button_4, camera_label),
    relief="flat"
)
button_4.place(
    x=848.0,
    y=12.0,
    width=32.0,
    height=36.0
)

image_image_2 = PhotoImage(
    file=relative_to_assets("image_2.png")
)

# Label to display the camera feed
camera_label = Label(window, bg="#3A3737", image=image_image_2)
camera_label.place(x=562, y=55, width=320, height=240)

# Variables to manage camera state
cap = None
camera_running = False

# Function to toggle the camera on and off
def toggle_camera(button, label):
    global cap, camera_running

    if not camera_running:
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            start_camera(label)
            button.config(image=main_button_4)
            camera_running = True
    else:
        if cap:
            cap.release()
            cap = None
        label.config(image=image_image_2)
        button.config(image=main_button_4)
        camera_running = False

# Function to start the camera with hand tracking
def start_camera(label):
    detector = htm.handDetector()

    def update_frame():
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                # Flip the frame horizontally
                frame = cv2.flip(frame, 1)
                frame = detector.findHands(frame)

                if detector.handOnScreen():
                    detector.mouse(frame)
                frame = cv2.resize(frame, (320, 240))
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(frame)
                imgtk = ImageTk.PhotoImage(image=img)
                label.imgtk = imgtk  # Keep a reference to avoid garbage collection
                label.configure(image=imgtk)
        label.after(10, update_frame)

    update_frame()

# Frame with gesture preview
main_canvas.create_text(
    562.0,
    295.0,
    anchor="nw",
    text="Preview Gesture",
    fill="#FFFFFF",
    font=("Sitara Regular", 30*-1)
)

main_image_3 = PhotoImage(
    file=relative_to_assets("image_3.png"))


main_canvas.create_text(
    228.0,
    6.0,
    anchor="nw",
    text="Main Gesture",
    fill="#FFFFFF",
    font=("Sitara Regular", 30*-1)
)

main_canvas.create_rectangle(
    228.0,
    55.0,
    541.0,
    580.0,
    fill="#18274C",
    outline=""
)
video_playing = False
cap=None

def open_video_button5(label):
    video_path = 'D:\VS codes\GUI_Last\preview\move.gif'
    global video_playing, cap

    if video_playing:
        video_playing = False
        cap.release()
        label.configure(image=main_image_3)  # Clear the label when the video ends
        return
    else:
        video_playing = True
        cap = cv2.VideoCapture(video_path)

    def update_frame():
        if not video_playing:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends
            return

        ret, frame = cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            label.imgtk = imgtk
            label.configure(image=imgtk)
            label.after(50, update_frame)
        else:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends

    update_frame()



main_button_5 = PhotoImage(
    file=relative_to_assets("button_5.png")
)
button_5 = Button(
    main_frame,
    image=main_button_5,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: open_video_button5(Video_label1),
    relief="flat"
)
button_5.place(
    x=247.0,
    y=79.0,
    width=129.5340576171875,
    height=104.30107879638672
)
def open_video_button6(label):
    video_path = 'D:\VS codes\GUI_Last\preview\click.gif'
    global video_playing, cap

    if video_playing:
        video_playing = False
        cap.release()
        label.configure(image=main_image_3)  # Clear the label when the video ends
        return
    else:
        video_playing = True
        cap = cv2.VideoCapture(video_path)

    def update_frame():
        if not video_playing:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends
            return

        ret, frame = cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            label.imgtk = imgtk
            label.configure(image=imgtk)
            label.after(50, update_frame)
        else:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends

    update_frame()
    
main_button_6 = PhotoImage(
    file=relative_to_assets("button_6.png")
)
button_6 = Button(
    main_frame,
    image=main_button_6,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: open_video_button6(Video_label1),
    relief="flat"
)
button_6.place(
    x=393.0,
    y=79.0,
    width=129.5340576171875,
    height=104.30107879638672
)

def open_video_button7(label):
    global video_playing, cap
    video_path = 'D:\\VS codes\\GUI_Last\\preview\\right_click.gif'

    if video_playing:
        video_playing = False
        cap.release()
        label.configure(image=main_image_3)  # Clear the label when the video ends
        
        return
    else:
        video_playing = True
        cap = cv2.VideoCapture(video_path)
        

    def update_frame():
        if not video_playing:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends
            
            return

        ret, frame = cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            label.imgtk = imgtk
            label.configure(image=imgtk)
            label.after(50, update_frame)
            
        else:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends
            print("End of video or read error.")

    update_frame()
    
main_button_7 = PhotoImage(
    file=relative_to_assets("button_7.png")
)
button_7 = Button(
    main_frame,
    image=main_button_7,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: open_video_button7(Video_label1),
    relief="flat"
)
button_7.place(
    x=247.0,
    y=203.0,
    width=130.0,
    height=104.0
)

def open_video_button8(label):
    video_path = 'D:\\VS codes\\GUI_Last\\preview\\double_click.gif'
    global video_playing, cap

    if video_playing:
        video_playing = False
        cap.release()
        label.configure(image=main_image_3)  # Clear the label when the video ends
        return
    else:
        video_playing = True
        cap = cv2.VideoCapture(video_path)

    def update_frame():
        if not video_playing:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends
            return

        ret, frame = cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            label.imgtk = imgtk
            label.configure(image=imgtk)
            label.after(50, update_frame)
        else:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends

    update_frame()

main_button_8 = PhotoImage(
    file=relative_to_assets("button_8.png")
)
button_8 = Button(
    main_frame,
    image=main_button_8,
    borderwidth=0,
    highlightthickness=0,
    command=lambda:open_video_button8(Video_label1),
    relief="flat"
)
button_8.place(
    x=393.0,
    y=203.0,
    width=130.0,
    height=104.0
)

def open_video_button9(label):
    video_path = 'D:\VS codes\GUI_Last\preview\hold.gif'
    global video_playing, cap

    if video_playing:
        video_playing = False
        cap.release()
        label.configure(image=main_image_3)  # Clear the label when the video ends
        return
    else:
        video_playing = True
        cap = cv2.VideoCapture(video_path)

    def update_frame():
        if not video_playing:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends
            return

        ret, frame = cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            label.imgtk = imgtk
            label.configure(image=imgtk)
            label.after(50, update_frame)
        else:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends

    update_frame()

main_button_9 = PhotoImage(
    file=relative_to_assets("button_9.png")
)
button_9 = Button(
    main_frame,
    image=main_button_9,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: open_video_button9(Video_label1),
    relief="flat"
)
button_9.place(
    x=247.0,
    y=328.0,
    width=130.0,
    height=105.0
)

def open_video_button10(label):
    video_path = 'D:\VS codes\GUI_Last\preview\scroll_wheel.gif'
    global video_playing, cap

    if video_playing:
        video_playing = False
        cap.release()
        label.configure(image=main_image_3)  # Clear the label when the video ends
        return
    else:
        video_playing = True
        cap = cv2.VideoCapture(video_path)

    def update_frame():
        if not video_playing:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends
            return

        ret, frame = cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            label.imgtk = imgtk
            label.configure(image=imgtk)
            label.after(50, update_frame)
        else:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends

    update_frame()

main_button_10 = PhotoImage(
    file=relative_to_assets("button_10.png")
)
button_10 = Button(
    main_frame,
    image=main_button_10,
    borderwidth=0,
    highlightthickness=0,
    command=lambda:open_video_button10(Video_label1),
    relief="flat"
)
button_10.place(
    x=393.0,
    y=328.0,
    width=130.0,
    height=105.0
)



def open_video_button11(label):
    global video_playing, cap
    video_path = 'D:\\VS codes\\GUI_Last\\preview\\scroll_up.gif'

    if video_playing:
        video_playing = False
        cap.release()
        label.configure(image=main_image_3)  # Clear the label when the video ends
        return
    else:
        video_playing = True
        cap = cv2.VideoCapture(video_path)

    def update_frame():
        if not video_playing:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends
            return

        ret, frame = cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            label.imgtk = imgtk
            label.configure(image=imgtk)
            label.after(50, update_frame)
        else:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends

    update_frame()



main_button_11 = PhotoImage(
    file=relative_to_assets("button_11.png")
)
button_11 = Button(
    main_frame,
    image=main_button_11,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: open_video_button11(Video_label1),
    relief="flat"
)
button_11.place(
    x=247.0,
    y=455.0,
    width=130.0,
    height=105.0
)

def open_video_button12(label):
    global video_playing, cap
    video_path = 'D:\VS codes\GUI_Last\preview\scroll_down.gif'

    if video_playing:
        video_playing = False
        cap.release()
        label.configure(image=main_image_3)  # Clear the label when the video ends
        return
    else:
        video_playing = True
        cap = cv2.VideoCapture(video_path)

    def update_frame():
        if not video_playing:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends
            return

        ret, frame = cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            label.imgtk = imgtk
            label.configure(image=imgtk)
            label.after(50, update_frame)
        else:
            cap.release()
            label.configure(image=main_image_3)  # Clear the label when the video ends

    update_frame()


main_button_12 = PhotoImage(
    file=relative_to_assets("button_12.png")
)
button_12 = Button(
    main_frame,
    image=main_button_12,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: open_video_button12(Video_label1),
    relief="flat"
)
button_12.place(
    x=393.0,
    y=455.0,
    width=130.0,
    height=105.0
)

show_frame(main_frame)



# Release the camera when the window is closed



def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH_frame1 / Path(path)

micros_canvas = Canvas(
    micros_frame,
    bg = "#37539E",
    height = 600,
    width = 900,
    bd = 0,
    highlightthickness = 0,
    relief = "ridge"
)

micros_canvas.place(x = 0, y = 0)
micros_canvas.create_rectangle(
    0.0,
    0.0,
    210.0,
    600.0,
    fill="#18274C",
    outline="")

micros_image_1 = PhotoImage(
    file=relative_to_assets("image_1.png"))
image_1 = micros_canvas.create_image(
    105.0,
    80.0,
    image=micros_image_1
)

micros_canvas.create_rectangle(
    -5.0,
    155.0,
    210.0,
    160.0,
    fill="#FFFFFF",
    outline="")

micros_button_1 = PhotoImage(
    file=relative_to_assets("button_1.png"))
button_1 = Button(
    micros_frame,
    image=micros_button_1,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: show_frame(main_frame),
    relief="flat"
)
button_1.place(
    x=11.0,
    y=183.0,
    width=180.0,
    height=60.0
)

micros_button_2 = PhotoImage(
    file=relative_to_assets("button_2.png"))
button_2 = Button(
    micros_frame,
    image=micros_button_2,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print("button_2 clicked"),
    relief="flat"
)
button_2.place(
    x=11.0,
    y=247.0,
    width=180.0,
    height=60.0
)

micros_canvas.create_rectangle(
    -5.0,
    508.0,
    210.0,
    513.0,
    fill="#FFFFFF",
    outline="")

micros_button_3 = PhotoImage(
    file=relative_to_assets("button_3.png"))
button_3 = Button(
    micros_frame,
    image=micros_button_3,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print("button_3 clicked"),
    relief="flat"
)
button_3.place(
    x=3.0,
    y=521.0,
    width=204.0,
    height=73.0
)

micros_canvas.create_text(
    562.0,
    6.0,
    anchor="nw",
    text="Cam",
    fill="#FFFFFF",
    font=("Sitara Regular", 30 * -1)
)

micros_button_4 = PhotoImage(
    file=relative_to_assets("button_4.png"))
button_4 = Button(
    micros_frame,
    image=micros_button_4,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print("button_4 clicked"),
    relief="flat"
)
button_4.place(
    x=848.0,
    y=12.0,
    width=32.0,
    height=36.0
)

micros_image_2 = PhotoImage(
    file=relative_to_assets("image_2.png"))
image_2 = micros_canvas.create_image(
    722.0,
    175.0,
    image=micros_image_2
)

micros_canvas.create_text(
    562.0,
    295.0,
    anchor="nw",
    text="Preview Gesture",
    fill="#FFFFFF",
    font=("Sitara Regular", 30 * -1)
)

micros_image_3 = PhotoImage(
    file=relative_to_assets("image_3.png"))
image_3 = micros_canvas.create_image(
    722.0,
    460.0,
    image=micros_image_3
)

micros_canvas.create_rectangle(
    228.0,
    55.0,
    541.0,
    580.0,
    fill="#18274C",
    outline="")

micros_canvas.create_text(
    228.0,
    6.0,
    anchor="nw",
    text="Micros",
    fill="#FFFFFF",
    font=("Sitara Regular", 30 * -1)
)

micros_button_5 = PhotoImage(
    file=relative_to_assets("button_5.png"))
button_5 = Button(
    micros_frame,
    image=micros_button_5,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: show_frame(Shortcut_frame),
    relief="flat"
)
button_5.place(
    x=247.0,
    y=79.0,
    width=275.0,
    height=103.6231918334961
)

# Shortcut_frame

def add_custom_widgets_to_micros_frame():
    def relative_to_assets(path: str) -> Path:
        return ASSETS_PATH_frame4 / Path(path)
    button_image_5 = PhotoImage(file=relative_to_assets("button_5.png"))
    button_5 = Button(
        micros_frame,
        image=button_image_5,
        borderwidth=0,
        highlightthickness=0,
        command=lambda: print("button_5 clicked"),
        relief="flat"
    )
    button_5.image = button_image_5  # Keep a reference to avoid garbage collection
    button_5.place(
        x=247.0,
        y=207,
        width=100.0,
        height=100.0
    )

    micros_canvas.create_rectangle(
        356.0,
        207.0,
        522.0,
        305.0,
        fill="#37539E",
        outline=""
    )

    micros_canvas.create_text(
        378.0,
        237.0,
        anchor="nw",
        text="Shortcut 1",
        fill="#FFFFFF",
        font=("Sitara Regular", 25 * -1)
    )



def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH_frame2 / Path(path)

Shortcut_canvas = Canvas(
    Shortcut_frame,
    bg = "#37539E",
    height = 600,
    width = 900,
    bd = 0,
    highlightthickness = 0,
    relief = "ridge"
)

Shortcut_canvas.place(x = 0, y = 0)
Shortcut_canvas.create_rectangle(
    0.0,
    0.0,
    210.0,
    600.0,
    fill="#18274C",
    outline="")

Shortcut_image_1 = PhotoImage(
    file=relative_to_assets("image_1.png"))
image_1 = Shortcut_canvas.create_image(
    105.0,
    80.0,
    image=Shortcut_image_1
)

Shortcut_canvas.create_rectangle(
    -5.0,
    155.0,
    210.0,
    160.0,
    fill="#FFFFFF",
    outline="")

Shortcut_button_1 = PhotoImage(
    file=relative_to_assets("button_1.png"))
button_1 = Button(
    Shortcut_frame,
    image=Shortcut_button_1,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: show_frame(main_frame),
    relief="flat"
)
button_1.place(
    x=11.0,
    y=183.0,
    width=180.0,
    height=60.0
)

Shortcut_button_2 = PhotoImage(
    file=relative_to_assets("button_2.png"))
button_2 = Button(
    Shortcut_frame,
    image=Shortcut_button_2,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: show_frame(micros_frame),
    relief="flat"
)
button_2.place(
    x=11.0,
    y=247.0,
    width=180.0,
    height=60.0
)

Shortcut_canvas.create_rectangle(
    -5.0,
    508.0,
    210.0,
    513.0,
    fill="#FFFFFF",
    outline="")

Shortcut_button_3 = PhotoImage(
    file=relative_to_assets("button_3.png"))
button_3 = Button(
    Shortcut_frame,
    image=Shortcut_button_3,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print("button_3 clicked"),
    relief="flat"
)
button_3.place(
    x=3.0,
    y=521.0,
    width=204.0,
    height=73.0
)

Shortcut_canvas.create_text(
    562.0,
    6.0,
    anchor="nw",
    text="Cam",
    fill="#FFFFFF",
    font=("Sitara Regular", 30 * -1)
)

Shortcut_button_4 = PhotoImage(
    file=relative_to_assets("button_4.png"))
button_4 = Button(
    Shortcut_frame,
    image=Shortcut_button_4,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print("button_4 clicked"),
    relief="flat"
)
button_4.place(
    x=848.0,
    y=12.0,
    width=32.0,
    height=36.0
)

Shortcut_image_2 = PhotoImage(
    file=relative_to_assets("image_2.png"))
image_2 = Shortcut_canvas.create_image(
    722.0,
    175.0,
    image=Shortcut_image_2
)

Shortcut_canvas.create_text(
    562.0,
    295.0,
    anchor="nw",
    text="Preview Gesture",
    fill="#FFFFFF",
    font=("Sitara Regular", 30 * -1)
)

Shortcut_image_3 = PhotoImage(
    file=relative_to_assets("image_3.png"))
image_3 = Shortcut_canvas.create_image(
    722.0,
    460.0,
    image=Shortcut_image_3
)

Shortcut_button_5 = PhotoImage(
    file=relative_to_assets("button_5.png"))
button_5 = Button(
    Shortcut_frame,
    image=Shortcut_button_5,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: show_frame(micros_frame),
    relief="flat"
)
button_5.place(
    x=228.0,
    y=14.0,
    width=22.0,
    height=22.0
)

Shortcut_canvas.create_text(
    254.0,
    6.0,
    anchor="nw",
    text="Micros Studio",
    fill="#FFFFFF",
    font=("Sitara Regular", 30 * -1)
)

Shortcut_canvas.create_rectangle(
    228.0,
    55.0,
    541.0,
    580.0,
    fill="#18274C",
    outline="")

Shortcut_canvas.create_text(
    247.0,
    66.0,
    anchor="nw",
    text="Shortcut Name",
    fill="#FFFFFF",
    font=("Sitara Regular", 25 * -1)
)

Shortcut_entry_1 = PhotoImage(
    file=relative_to_assets("entry_1.png"))
entry_bg_1 = Shortcut_canvas.create_image(
    384.5,
    125.0,
    image=Shortcut_entry_1
)
entry_1 = Entry(
    Shortcut_frame,
    bd=0,
    bg="#D9D9D9",
    fg="#000716",
    highlightthickness=0
)
entry_1.place(
    x=247.0,
    y=109.0,
    width=275.0,
    height=30.0
)

Shortcut_canvas.create_text(
    247.0,
    147.0,
    anchor="nw",
    text="Choose Gesture",
    fill="#FFFFFF",
    font=("Sitara Regular", 25 * -1)
)

Shortcut_button_6 = PhotoImage(
    file=relative_to_assets("button_6.png"))
button_6 = Button(
    Shortcut_frame,
    image=Shortcut_button_6,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print("button_6 clicked"),
    relief="flat"
)
button_6.place(
    x=247.0,
    y=192.48388671875,
    width=129.5340576171875,
    height=104.30107879638672
)

Shortcut_button_7 = PhotoImage(
    file=relative_to_assets("button_7.png"))
button_7 = Button(
    Shortcut_frame,
    image=Shortcut_button_7,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print("button_7 clicked"),
    relief="flat"
)
button_7.place(
    x=392.0,
    y=192.0,
    width=130.0,
    height=104.0
)

Shortcut_canvas.create_text(
    247.0,
    301.0,
    anchor="nw",
    text="Record Keybinds ",
    fill="#FFFFFF",
    font=("Sitara Regular", 25 * -1)
)

Shortcut_button_8 = PhotoImage(
    file=relative_to_assets("button_8.png"))
button_8 = Button(
    Shortcut_frame,
    image=Shortcut_button_8,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print("button_8 clicked"),
    relief="flat"
)
button_8.place(
    x=247.0,
    y=357.0,
    width=93.0,
    height=37.0
)

Shortcut_entry_2 = PhotoImage(
    file=relative_to_assets("entry_2.png"))
entry_bg_2 = Shortcut_canvas.create_image(
    440.0,
    375.0,
    image=Shortcut_entry_2
)
entry_2 = Entry(
    Shortcut_frame,
    bd=0,
    bg="#D9D9D9",
    fg="#000716",
    highlightthickness=0
)
entry_2.place(
    x=358.0,
    y=357.0,
    width=164.0,
    height=34.0
)

Shortcut_button_9 = PhotoImage(
    file=relative_to_assets("button_9.png"))
button_9 = Button(
    Shortcut_frame,
    image=Shortcut_button_9,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: add_custom_widgets_to_micros_frame(),
    relief="flat"
)
button_9.place(
    x=260.0,
    y=529.0,
    width=120.0,
    height=34.0
)

Shortcut_button_10 = PhotoImage(
    file=relative_to_assets("button_10.png"))
button_10 = Button(
    Shortcut_frame,
    image=Shortcut_button_10,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: print("button_10 clicked"),
    relief="flat"
)
button_10.place(
    x=390.0,
    y=529.0,
    width=120.0,
    height=34.0
)

Shortcut_canvas.create_text(
    397.0,
    344.0,
    anchor="nw",
    text="  ",
    fill="#000000",
    font=("Almarai Regular", 25 * -1)
)






window.resizable(False, False)
window.mainloop()