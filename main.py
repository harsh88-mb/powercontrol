
import customtkinter as ctk
import subprocess
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

timer_id = None

# Shutdown function
def shutdown():
    if messagebox.askyesno(
        "Shutdown", "Save your work. Shut down now?"
    ):
        subprocess.run(["shutdown", "/s", "/t", "0"])


# Restart function
def restart():
    if messagebox.askyesno(
        "Restart", "Save your work. Restart now?"
    ):
        subprocess.run(["shutdown", "/r", "/t", "0"])


# Sleep function
def sleep():
    if messagebox.askyesno("Sleep", "Put laptop to sleep?"):
        import ctypes
        ctypes.windll.powrprof.SetSuspendState(0, 0, 0)


# Countdown function
def countdown(seconds):
    global timer_id

    if seconds <= 0:
        timer_id = None
        status.configure(text="Status: Timer completed")
        shutdown()
        return

    mins, secs = divmod(seconds, 60)

    status.configure(
        text=f"Shutdown in {mins:02d}:{secs:02d}"
    )

    timer_id = app.after(
        1000, countdown, seconds - 1
    )


# Schedule shutdown
def schedule():
    global timer_id

    try:
        minutes = int(timer_entry.get())

        if minutes <= 0:
            raise ValueError

        if timer_id is not None:
            app.after_cancel(timer_id)

        countdown(minutes * 60)

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter a positive whole number."
        )


# Cancel shutdown timer
def cancel():
    global timer_id

    if timer_id is not None:
        app.after_cancel(timer_id)
        timer_id = None
        status.configure(text="Status: Timer cancelled")
    else:
        status.configure(text="Status: No active timer")


# Main window
app = ctk.CTk()
app.title("PowerControl")
app.geometry("400x600")
app.resizable(False, False)


# Logo
ctk.CTkLabel(
    app,
    text="⏻",
    font=("Segoe UI Symbol", 60),
    text_color="#FF4444"
).pack(pady=(20, 0))


# Title
ctk.CTkLabel(
    app,
    text="PowerControl",
    font=("Segoe UI", 30, "bold")
).pack()


ctk.CTkLabel(
    app,
    text="Manage your computer's power",
    text_color="gray"
).pack(pady=5)


# Shutdown button
ctk.CTkButton(
    app,
    text="Shutdown",
    command=shutdown,
    width=320,
    height=45,
    fg_color="#DC2626",
    hover_color="#991B1B",
    corner_radius=12
).pack(pady=15)


# Restart and sleep frame
frame = ctk.CTkFrame(app, fg_color="transparent")
frame.pack()


ctk.CTkButton(
    frame,
    text="Restart",
    command=restart,
    width=155,
    height=45,
    fg_color="#2563EB"
).grid(row=0, column=0, padx=5)


ctk.CTkButton(
    frame,
    text="Sleep",
    command=sleep,
    width=155,
    height=45,
    fg_color="#7C3AED"
).grid(row=0, column=1, padx=5)


# Timer section
ctk.CTkLabel(
    app,
    text="Schedule Shutdown",
    font=("Segoe UI", 20, "bold")
).pack(pady=(25, 10))


timer_entry = ctk.CTkEntry(
    app,
    placeholder_text="Enter time in minutes",
    width=320,
    height=40
)
timer_entry.pack(pady=5)


ctk.CTkButton(
    app,
    text="Start Timer",
    command=schedule,
    width=320,
    height=40,
    fg_color="#15803D"
).pack(pady=8)


ctk.CTkButton(
    app,
    text="Cancel Timer",
    command=cancel,
    width=320,
    height=40,
    fg_color="#404040"
).pack(pady=5)


# Status
status = ctk.CTkLabel(
    app,
    text="Status: Ready",
    text_color="#22C55E"
)
status.pack(pady=15)


# Footer
ctk.CTkLabel(
    app,
    text="PowerControl v1.0",
    text_color="gray"
).pack(side="bottom", pady=10)


app.mainloop()
