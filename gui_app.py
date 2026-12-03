"""
GenAI Acknowledgment (Assessment 1 - Assisted Reviewer):
In compliance with Keele University academic integrity policies, I used 
generative AI (Google Gemini) strictly as an assisted code reviewer and debugger. 
I consulted the tool to help diagnose runtime exceptions (such as Tkinter TclError 
and NameError), identify subtle typographical errors that were difficult to spot 
manually (e.g., grid parameter misspellings and geometry string syntax), and check 
function execution flow. All core logic, project architecture, functional decisions, 
and final code implementations were independently written, tested, and verified by me.

— Shatabdi Majumder
"""
import os
import tkinter as tk
from tkinter import ttk, messagebox
import storage
from main import(
calculate_blanket_yarn,
calculate_cardigan_neck,
calculate_gauge,
calculate_muffler_chain,
estimate_crafting_time
)
from models import Project
try:
    from PIL import Image, ImageTk
    HAS_PIL = True
except ImportError:
    HAS_PIL = False
# Setup and data loading
root = tk.Tk()
root.title("StichCraft - Crochet Assistant")
root.geometry("650x550")
# For loding the existing saved projects
project_list = storage.load_projects()
# Tab Navigation Notebook
notebook = ttk.Notebook(root)
notebook.pack(fill= "both", expand = True, padx = 10, pady = 10)
# First Tab for project management
tab_projects= tk.Frame(notebook)
notebook.add(tab_projects, text = " Project Management ")
tab_counter = tk.Frame(notebook)
notebook.add(tab_counter, text = " Row Counter ")
tab_calculator = tk.Frame(notebook)
notebook.add(tab_calculator, text = " Calculators ")
tab_patterns = tk.Frame(notebook)
notebook.add(tab_patterns, text = " Free Pattern Tutorials")


title = tk.Label(tab_projects, text = "Your Saved Projects", font=("Arial", 14, "bold"))
title.pack(pady=5)
# Visual listbox of projects
project_listbox = tk.Listbox(tab_projects, height = 7, width= 70, font= ("Courier", 9))
project_listbox.pack(padx=10, pady= 5)

separator_project = ttk.Separator(tab_projects, orient = "horizontal")
separator_project.pack(fill = "x", padx = 15, pady= 10)
from_title = tk.Label(tab_projects, text = "Create New Project", font= ("Arial", 12,"bold"))
from_title.pack(pady=5)
from_frame = tk.Frame(tab_projects)
from_frame.pack(pady=5)
# Entry Boxes
tk.Label(from_frame, text="Project Name: ").grid(row=0, column=0, sticky="e", padx=5, pady=3)
entry_name = tk.Entry(from_frame, width=30)
entry_name.grid(row=0, column=1, padx=5, pady=3)

tk.Label(from_frame,text="Craft Type:").grid(row=1,column=0,sticky="e",padx=5,pady=3)
entry_type=tk.Entry(from_frame,width=30)
entry_type.grid(row=1,column=1,padx =5,pady=3)

tk.Label(from_frame, text="Target Rows: ").grid(row=2, column=0, sticky="e", padx=5, pady=3)
entry_rows = tk.Entry(from_frame, width=30)
entry_rows.grid(row=2,column=1,padx=5,pady=3)

tk.Label(from_frame, text="Hook size: ").grid(row=3,column=0,sticky = "e", padx = 5, pady=3)
entry_hook=tk.Entry(from_frame, width=30)
entry_hook.insert(0,"4.0 mm")

entry_hook.grid(row=3, column=1, padx=5, pady=3)

tk.Label(from_frame, text="Enter notes: ").grid(row=4, column=0, sticky="e", padx=5, pady=3)
entry_notes = tk.Entry(from_frame, width=30)
entry_notes.grid(row=4, column=1, padx=5, pady=3)
#3.Functions
def refresh_project_listbox():
# Will clear and reload the projects into the visual list.
    project_listbox.delete(0, tk.END)
    for p in project_list:
        progress= p.get_progress_percentage()
        display_text = f"[{p.project_id}] {p.name} ({p.craft_type}) - Row: {p.current_row}/{p.target_rows} ({progress:.1f}%) [{p.status}]"
        project_listbox.insert(tk.END, display_text)

def add_p_click():
# Will read the input box ,create new projects, saves and refreash screen.
    name= entry_name.get().strip()
    craft_type = entry_type.get().strip()
    target_str= entry_rows.get().strip()
    hook = entry_hook.get().strip()
    notes= entry_notes.get().strip()

    if name =="":
        messagebox.showerror("Input Error", "PLease enter a Project name!")
        return
    try:
        target_rows = int(target_str)
        if target_rows<=0:
            messagebox.showerror("input Error", "PLease enter a valid whole number for rows!")
            return
    except ValueError:
        messagebox.showerror("Input Error", "PLease enter a valid whole number for rows!")
        return
    if hook == "":
        hook = "4.0 mm"
    new_id = str(len(project_list) +1)
    new_project= Project(
        project_id =new_id,
        name= name,
        craft_type = craft_type,
        target_rows= target_rows,
        hook_size= hook,
        notes = notes)
    project_list.append(new_project)
    storage.save_projects(project_list)
    refresh_project_listbox()
    dropdown_refresh()

    entry_name.delete(0,tk.END)
    entry_hook.delete(0,tk.END)
    entry_rows.delete(0,tk.END)
    entry_type.delete(0,tk.END)
    entry_notes.delete(0,tk.END)
    messagebox.showinfo("Success", f"Project '{name}' created and saved!")

def delete_p_click():
    #Deletes the project currently highlighted in listbox
    selected_index = project_listbox.curselection()
    if not selected_index:
        messagebox.showwarning("Selection Error", "Please click on a project in the list to select it first!")
        return
    index = selected_index[0]
    target_project = project_list[index]

    confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete '{target_project.name}'?")
    if confirm:
        # Remove from the python list
        del project_list[index]
        storage.save_projects(project_list)
        refresh_project_listbox()
        dropdown_refresh()
        messagebox.showinfo("Deleted", f"Project '{target_project.name}' has been deleted.")

#4. For attaching button comand and run
button = tk.Button(tab_projects, text="Add Project", font=("Arial", 10, "bold"), bg="#d1e7dd", command=add_p_click)
button.pack(pady=10)
delete_button = tk.Button(tab_projects, text = "Delete Selected Project", font = ("Arial",9, "bold"), bg="#f8d7da", fg = "#842029", command= delete_p_click)
delete_button.pack(pady=4)

#Active row counter and logic
counter_title = tk.Label(tab_counter, text = "Active Row Counter", font =("Arial", 14, "bold"))
counter_title.pack(pady=10)
# Slection of project from the dropdown
select_frame = tk.Frame(tab_counter)
select_frame.pack(pady=5)
tk.Label(select_frame, text = "Select Project : ", font=("Arial", 10)).grid(row=0, column=0, padx=5)

project_drop= ttk.Combobox(select_frame, width = 35, state = "readonly" )
project_drop.grid(row=0, column= 1, padx=5)

row_display = tk.Label(tab_counter, text = "Row : 0 / 0", font=("Arial", 28, "bold"), fg= "#0d6efd")
row_display.pack(pady=15)

stastus_display = tk.Label(tab_counter, text="Select a Project to start", font=("Arial", 11, "italic"))
stastus_display.pack(pady=5)



def selected_counter_project():
    selection_name = project_drop.get()
    for p in project_list:
        if p.name == selection_name:
            return p
    return None
def update_screen():
    p = selected_counter_project()
    if p:
        progress = p.get_progress_percentage()
        row_display.config(text = f"Row : {p.current_row} / {p.target_rows}")
        stastus_display.config(text=f"Progress : {progress: .1f}% | Status: {p.status}")
    else:
        row_display.config(text = "Row: 0 / 0 ")
        stastus_display.config(text = "Please select a project")

def selected_project(event = None):
    update_screen()

def add_counter():
    p = selected_counter_project()
    if p :
        p.increase_row()
        storage.save_projects(project_list)
        update_screen()
        refresh_project_listbox()
def minus_counter():
    p = selected_counter_project()
    if p:
        p.decrease_row()
        storage.save_projects(project_list)
        update_screen()
        refresh_project_listbox()
def undo_counter():
    p = selected_counter_project()
    if p:
        p.undo_row()
        storage.save_projects(project_list)
        update_screen()
        refresh_project_listbox()
def redo_counter():
    p = selected_counter_project()
    if p:
        p.new_row()
        storage.save_projects(project_list)
        update_screen()
        refresh_project_listbox()
def dropdown_refresh():
    names = [p.name for p in project_list]
    project_drop["values"] = names
    if len(names)> 0 and project_drop.get() == "":
        project_drop.current(0)
        update_screen()
project_drop.bind("<<ComboboxSelected>>", selected_project)

# Button for + , -, undo and redo
button_frame = tk.Frame(tab_counter)
button_frame.pack(pady = 15)
tk.Button(button_frame, text = " -1 Row ", font=("Arial", 11, "bold"), bg = "#f8d7da", command = minus_counter, width = 10).grid(row=0, column = 0, padx = 8)
tk.Button(button_frame, text = " +1 Row ", font= ("Arial", 12, "bold"), bg = "#d1e7dd", command= add_counter, width = 12).grid(row=0, column = 1, padx = 8)
tk.Button(button_frame, text =" ⤺ Undo ", font=("Arial", 11), command=undo_counter, width=10).grid(row=1, column=0, padx=8, pady=10)
tk.Button(button_frame, text=" ⤻ Redo ", font=("Arial", 11), command=redo_counter, width=10).grid(row=1, column=1, padx=8, pady=10)

dropdown_refresh()
# Tab for Crochet calculators and logic
calculator_title =tk.Label(tab_calculator, text = "Crochet Calculators", font = ("Arial", 14, "bold"))
calculator_title.pack(pady=5)

# First section : Blanket and Yarn balls Calculator
blanket_frame= tk.LabelFrame(tab_calculator, text = "Granny Square Blanket Calculator", font = ("Arial", 10,"bold"), padx= 10, pady=5)
blanket_frame.pack(fill="x",padx =15, pady=5)
tk.Label(blanket_frame, text = "Width (in): ").grid(row=0, column = 0, padx=3, pady=2)
calculator_blanket_w = tk.Entry (blanket_frame, width = 8)
calculator_blanket_w.grid(row=0,column = 1, padx= 3, pady = 2)

tk.Label(blanket_frame, text = "Length (in): ").grid(row=0, column = 2, padx = 3, pady = 2)
calculator_blanket_l = tk.Entry(blanket_frame, width=8)
calculator_blanket_l.grid(row=0,column=3,padx=3, pady=2)

blanket_result_lbl = tk.Label(blanket_frame, text = "Squares : - | Balls: - ", font=("Arial", 9 , "bold"), fg = "#198754")
blanket_result_lbl.grid(row=0, column =5, padx = 10, pady=2)

def calculator_blanket():
    try:
        width = float(calculator_blanket_w.get().strip())
        length= float(calculator_blanket_l.get().strip())
        result = calculate_blanket_yarn(width,length)
        blanket_result_lbl.config(text=f"Squares: {result['total_squares']} | 50g balls: {result['balls_needed']}")
    except ValueError as e:
        messagebox.showerror("Calculation Error", str(e))
tk.Button(blanket_frame, text="Calculate", command =calculator_blanket, bg ="#e2e3e5").grid(row=0,column=4,padx=5,pady=2)


# Cardigan neck split calculator
cardigan_frame = tk.LabelFrame(tab_calculator,text="Cardigan Neck Split (Preserving the base chain)", font=("Arial", 10, "bold"), padx=10, pady=5)
cardigan_frame.pack(fill="x", padx= 15, pady= 5) 
tk.Label(cardigan_frame,text="Base chains (min 30): ").grid(row=0,column=0,padx=3,pady=2)
calculate_cardigan_chain = tk.Entry(cardigan_frame, width= 8)
calculate_cardigan_chain.grid(row=0, column= 1, padx=3, pady=2)

cardigan_result_lbl = tk.Label(cardigan_frame, text = "Back : - | Front : - | Each Shoulder : - ", font=("Arial",9, "bold"), fg="#0678fd")
cardigan_result_lbl.grid(row=1,column=0,columnspan=4, sticky="w", padx=5, pady=3)
def calculator_cardigan():
    try:
        chains= int(calculate_cardigan_chain.get().strip())
        result = calculate_cardigan_neck(chains)
        cardigan_result_lbl.config(
            text=f"Back: {result['back']} st | Front : {result['left_front']} & {result['right_front']} st | Shoulders: {result['left_shoulder']}| Total: {result['total']}"
        )
    except ValueError as e:
        messagebox.showerror("Calculation Error:" , str(e))

tk.Button(cardigan_frame, text = "Calculate", command = calculator_cardigan, bg = "#e2e3e5").grid(row=0,column = 2, padx=5, pady =2)

# Crafting time estimation
time_frame = tk.LabelFrame(tab_calculator, text = " Crafting Time Estimator ", font = ("Arial", 10, "bold"), padx=10, pady = 5)
time_frame.pack(fill="x", padx=15, pady=5)
tk.Label(time_frame, text = "Total Stiches: ").grid(row=0, column = 0, padx = 3, pady = 2)
calculator_time_sts= tk.Entry(time_frame, width =8)
calculator_time_sts.grid(row=0, column=1, padx=3, pady=2)

tk.Label(time_frame, text = "Speed (stiche / min):").grid(row=0, column = 2, padx=3, pady = 2)
calculator_time_speed= tk.Entry(time_frame, width=8)
calculator_time_speed.insert(0, "20")
calculator_time_speed.grid(row=0, column = 3, padx = 3, pady = 2)

time_result_lbl= tk.Label(time_frame, text = "Estimated Time: ", font=("Arial", 9, "bold"), fg = "#6f42c1")
time_result_lbl.grid(row=0, column = 5, padx=10, pady=2)


def calculation_time():
    try:
        total_stich= int(calculator_time_sts.get().strip())
        speed = int(calculator_time_speed.get().strip())
        result = estimate_crafting_time(total_stich,speed)
        time_result_lbl.config(text=f"Time: {result['formatted']} ({result['total_minutes']} mins)")
    except ValueError as e:
        messagebox.showerror("Calculate Error", str(e))

tk.Button(time_frame, text = "Estimate", command = calculation_time, bg ="#e2e3e5").grid(row=0,column= 4, padx=5, pady=2)

#Free pattern tutorials
Pattern_tutorial= [
    {"name: = "Mellow Brushed Beanie","
    ""type": "Hat",
    "hook_size": "5.5 mm",
    "gauge": "13 sts x 16 rows = 10x 10 cm",
    "guide": (
        "Size: S (49 cm),"
        "M (55cm), L (61 cm),\n"
        "Materials": Brushed Alpaca (50g = 110 m), 5.5 mm hook \n\n"
        "Instructions" : \n
        "1. Cast-on: Chain 64 (72) 80 in color A. Join in Round with a slip stitch, being careful not to twist the chain. Place a stitch marker to mark the beginning of the round.\n"
        "2. Work single crochet in spiral for 7 horizontal stripes (approx 13 cm)\n"
        "3. Decrease roud: @ stiches evenly  = 60 (72) 78 stich.\n"
        "4. Crown: Work *2 single crochet together*in marked stripes until 6 stich remain.\n
        "5. Cut yarn, thread through 6 stich, pull tight and weave in ends.\n"

    )},
    {"name: "Retro Circles Granny Blanket",
     "type": "Blanket",
     "hook": "5.0 mm",
     "gauge": (
         "SIZE: 100 cm X 132 cm (39 x 52 inches)\n"
         "GRID: Requires 80 squares (8 across x 10 down).\n\n"
         "SQUARE INSTRUCTIONS:\n"
         "1. Circle: Magic Ring, 12 double crochet (dc) in ring, join with slip stitch (sl st) to first dc.Work 3 rounds contrasting colors\n"
         "2. Squaring Off": In Round 4, work [3 tripple crochet, chain 2, 3 triple crochet] in four corners.\n
        "3. Join: Assemble using Continuous Join As You Go method, or whip stitch. Weave in ends.\n
        "4. Border: 1 round single crochet around, 1 round double crochet stitch and finish with slip stich.\n,"

     )},
     {"name: "Beehive Apline Scarf","
     "type": "Scarf",
     "hook": "5.0 mm",
     "gauge":(
         "SIZE: 22 cm width x 220 cm length\n"
         "MATERIALS: 5-6 balls of 50g Alpaca / Wool blend, 5.0 mm hook\n\n"
         "INSTRUCTIONS: \n"
         "1. Ribbed Edge: Chain 11. Work 10 slip stich in BLO for 53 rows\n"
         "2. Body: Work 31 Double Crochet evenly along long edge of ribbing.\n"
         "3.Alpine Pattern: Alternate 1 row single crochet with 1 row fpdc.\n"
         "4. Repeat until measeures 210 cm."
         "5. End with 53 rows of 10 slip stich in BLO to mirror start"
     )},
     {"name": "Snuggle Bunny Amigurumi",
      "type": "Toy",
      "hook": "6.0 mm",
      "gauge": "Tight tension to prevent stuffing from showing.",
      "guide": (
          "SIZE: Approx 36 cm soft plus toy\n"
          "MATERIALS: Snuggle yarn (130g), 16 mm eyes, stuffing\n\n"
        "HEAD INSTRUCTIONS:\n"
        "Round 1: Magic Ring  6 single crochet.\n"
        "Round 2: 2 Single crochet in each stich around (12 stich).\n"
        "Round 3-7: Increase by 6 stich each round up to 42 stich.\n"
        "Round 8-12: Single chrochet on 42 stiches. Insert 16mm eyes betrween rows 7-8.\n"
        "Round 13-18: Decrease by 6 stich every round (*5 single crochet, single crochet 2 together)\n"
        "Stuff Firmly, close opening and sew ears and body."
      )},
    {
        "name": "Classic Baby Raglan Frock",
        "type": "Dress",
        "hook": "3.5 mm",
        "gauge": "20 dc = 10 cm",
        "guide": (
            "SIZE: 3 to 6 months (Chest: 44 cm)\n"
            "MATERIALS: DK baby yarn (150g), 3 small buttons\n\n"
            "INSTRUCTIONS:\n"
            "1. Ch 74. Divide: Back (22 sts), Sleeves (12 each), Front (24 sts).\n"
            "2. Yoke: Increase [1 dc, ch 2, 1 dc] at 4 raglan corners each row.\n"
            "3. Underarm: Split sleeves, ch 4 under armhole, work body.\n"
            "4. Skirt: Work V-stitches ([1 dc, ch 1, 1 dc]) for 25 cm.\n"
            "5. Border: Finish hem with shell stitches."
        )
    }
]



