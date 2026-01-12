import subprocess
from tkinter import *
from tkinter import messagebox, filedialog, scrolledtext
from datetime import datetime

# === Warning ===
messagebox.showwarning(
    "Read before use",
    """
This software is designed for developers and Android enthusiasts as a Fastboot wrapper called FastFlash.

Any incorrect action will render your smartphone bricked, and we assume no liability.

Click OK to confirm.

Sincerely, user14923929 from Github
"""
)

# === Logging ===
LOG_FILE = "fastflash.log"

def log(text):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now()}] {text}\n")

# === Main window ===
root = Tk()
root.title("FastFlash")
root.geometry("2000x800")
root.resizable(False, False)

# === Variables ===
selected_img = StringVar(value="No image selected")
selected_partition = StringVar(value="boot")
selected_slot = StringVar(value="current")
current_slot = StringVar(value="unknown")

# === Fastboot core ===
def run_fastboot(cmd):
    output_box.insert(END, f"> fastboot {cmd}\n")
    output_box.see(END)
    log(f"fastboot {cmd}")
    try:
        result = subprocess.check_output(
            ["fastboot"] + cmd.split(),
            stderr=subprocess.STDOUT,
            text=True
        )
        output_box.insert(END, result + "\n")
        log(result)
        return result
    except subprocess.CalledProcessError as e:
        output_box.insert(END, e.output + "\n")
        log(e.output)
        return ""

def get_current_slot():
    result = run_fastboot("getvar current-slot")
    if "a" in result:
        current_slot.set("a")
    elif "b" in result:
        current_slot.set("b")
    else:
        current_slot.set("unknown")

# === Unlock / Lock ===
def unlock_bootloader():
    if not messagebox.askyesno(
        "UNLOCK BOOTLOADER",
        "This will ERASE ALL USER DATA.\n\nContinue?"
    ):
        return

    if not messagebox.askyesno(
        "FINAL CONFIRMATION",
        "Are you absolutely sure?\n\nThis action is irreversible on some devices."
    ):
        return

    log("BOOTLOADER UNLOCK REQUESTED")
    out = run_fastboot("flashing unlock")

    if "unknown command" in out.lower():
        run_fastboot("oem unlock")

def lock_bootloader():
    if not messagebox.askyesno(
        "LOCK BOOTLOADER",
        "Bootloader locking requires STOCK firmware.\n\nContinue?"
    ):
        return

    log("BOOTLOADER LOCK REQUESTED")
    out = run_fastboot("flashing lock")

    if "unknown command" in out.lower():
        run_fastboot("oem lock")

# === Actions ===
def choose_img():
    path = filedialog.askopenfilename(
        title="Select .img file",
        filetypes=[("Android image", "*.img")]
    )
    if path:
        selected_img.set(path)

def set_partition(name):
    selected_partition.set(name)

def flash_image():
    if selected_img.get() == "No image selected":
        messagebox.showerror("Error", "No .img file selected")
        return

    partition = selected_partition.get()
    slot = selected_slot.get()

    if slot == "current":
        cmd = f"flash {partition} {selected_img.get()}"
    else:
        cmd = f"flash {partition}_{slot} {selected_img.get()}"

    run_fastboot(cmd)

def set_active_slot():
    slot = selected_slot.get()

    if slot == "current":
        messagebox.showinfo("Info", "Select slot A or B to boot.")
        return

    if not messagebox.askyesno(
        "Switch slot",
        f"Set active slot to '{slot}' and reboot?"
    ):
        return

    run_fastboot(f"set_active {slot}")
    run_fastboot("reboot")

def devices():
    run_fastboot("devices")

def reboot():
    run_fastboot("reboot")

# === UI ===
top = Frame(root)
top.pack(pady=8)

Button(top, text="📱 Devices", width=15, command=devices).grid(row=0, column=0, padx=5)
Button(top, text="🔄 Reboot", width=15, command=reboot).grid(row=0, column=1, padx=5)
Button(top, text="🧪 Detect slot", width=15, command=get_current_slot).grid(row=0, column=2, padx=5)

Label(top, text="Active slot:").grid(row=0, column=3, padx=5)
Label(top, textvariable=current_slot, fg="blue").grid(row=0, column=4)

# --- Unlock / Lock ---
sec_frame = LabelFrame(root, text="Bootloader")
sec_frame.pack(fill="x", padx=10, pady=5)

Button(
    sec_frame,
    text="🔓 UNLOCK",
    fg="white",
    bg="#d9534f",
    width=20,
    command=unlock_bootloader
).pack(side=LEFT, padx=10, pady=5)

Button(
    sec_frame,
    text="🔒 LOCK",
    fg="white",
    bg="#5cb85c",
    width=20,
    command=lock_bootloader
).pack(side=LEFT, padx=10, pady=5)

# --- Image ---
img_frame = LabelFrame(root, text="Image")
img_frame.pack(fill="x", padx=10, pady=5)

Label(img_frame, textvariable=selected_img).pack(side=LEFT, padx=5)
Button(img_frame, text="📂 Select .img", command=choose_img).pack(side=RIGHT, padx=5)

# --- Partition ---
part_frame = LabelFrame(root, text="Partition")
part_frame.pack(fill="x", padx=10, pady=5)

for i, part in enumerate(["boot", "vendor_boot", "dtbo", "recovery"]):
    Button(
        part_frame,
        text=part,
        width=14,
        command=lambda p=part: set_partition(p)
    ).grid(row=0, column=i, padx=5)

# --- Flash / Slot ---
opt_frame = LabelFrame(root, text="Flash & Slot")
opt_frame.pack(fill="x", padx=10, pady=5)

Label(opt_frame, text="Slot:").grid(row=0, column=0, padx=5)
OptionMenu(opt_frame, selected_slot, "current", "a", "b").grid(row=0, column=1)

Button(
    opt_frame,
    text="⚡ FLASH",
    width=18,
    bg="#ff5555",
    fg="white",
    command=flash_image
).grid(row=0, column=2, padx=10)

Button(
    opt_frame,
    text="🚀 Boot from slot",
    width=18,
    command=set_active_slot
).grid(row=0, column=3, padx=5)

# --- Output ---
output_box = scrolledtext.ScrolledText(
    root,
    width=110,
    height=16,
    bg="#111",
    fg="#00ff9c",
    insertbackground="white"
)
output_box.pack(padx=10, pady=10)

output_box.insert(END, "FastFlash v1.0 ready.\n")
log("FastFlash started")

root.mainloop()
