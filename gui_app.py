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

from main import (
    calculate_blanket_yarn,
    calculate_cardigan_neck,
    estimate_crafting_time
)
from models import Project, search_projects, bubble_sort_name, bubble_sort_project_row
try:
    from PIL import Image, ImageTk
    HAS_PIL = True
except ImportError:
    HAS_PIL = False
# Setup and data loading
root = tk.Tk()
root.title("StichCraft - Crochet Assistant")
root.geometry("720x650")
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
project_search_frame =tk.Frame(tab_projects)
project_search_frame.pack(pady=5)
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
    for index, p in enumerate(project_list, start=1):
        p.project_id =str(index)
        progress= p.get_progress_percentage()
        display_text = f"[{p.project_id}] {p.name} ({p.craft_type}) - Row: {p.current_row}/{p.target_rows} ({progress:.1f}%) [{p.status}]"
        project_listbox.insert(tk.END, display_text)

    storage.save_projects(project_list)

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

def search_gui():
    term = entry_search.get().strip()
    results = search_projects(project_list, term)
    project_listbox.delete(0,tk.END)
    # Refresh listbox with search results
    
    for p in results:
        progress = p.get_progress_percentage()
        display_text = f"[{p.project_id}] {p.name} ({p.craft_type}) - Row: {p.current_row}/{p.target_rows} ({progress:.1f}%) [{p.status}]"
        project_listbox.insert(tk.END, display_text)
def show_all_gui():
    entry_search.delete(0,tk.END)
    refresh_project_listbox()


def sort_name():
    global project_list
    project_list = bubble_sort_name(project_list)
    refresh_project_listbox()
def sort_row():
    global project_list
    project_list = bubble_sort_project_row(project_list)
    refresh_project_listbox()

entry_search = tk.Entry(project_search_frame, width=20)
entry_search.grid(row=0, column=0, padx=5)

tk.Button(project_search_frame, text="Search", command=search_gui, bg="#e2e3e5").grid(row=0, column=1, padx=2)
tk.Button(project_search_frame, text="Show All", command=show_all_gui, bg="#e2e3e5").grid(row=0, column=2, padx=2)
tk.Button(project_search_frame, text="Sort by Name", command=sort_name, bg="#e2e3e5").grid(row=0, column=3, padx=2)
tk.Button(project_search_frame, text="Sort by Row", command=sort_row, bg="#e2e3e5").grid(row=0, column=4, padx=2)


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
tk.Label(cardigan_frame,text="Base chains: ").grid(row=0,column=0,padx=3,pady=2)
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
# Free pattern data
pattern_tutorial=[
    {"name": "Mellow Brushed Beanie",
    "type": "Hat",
    "hook": "5.5 mm",
    "gauge": "13 stiches x 16 rows = 10 x 10 cm",
    "guide":(
        "SIZE: Small (49 cm), Medium (55 cm), Large (61 cm)\n"
        "MATERIALS: Brushed Alpaca (50g = 110 m), 5.5 mm hook\n\n"
        "INSTRUCTIONS:\n"
        "1. Cast-on: Chain 64 / 72 / 80 in color . JOin in round with slip stich.\n"
        "2. Work single crochet in spiral for 7 horizontal stripes (approx 13 cm).\n"
        "3. Decrease round: Decrease 2 stiches evenly = 62 / 68 / 78 stiches \n"
        "4. Crown: Work *2 single crochet together* in marked stripes until 6 stices remain.\n"
        "5. Cut yarn, thread through 6 stiches and pull tight and weave in ends."

    )},

    {"name": "Retro Circles Granny Blanket",
     "type": "Blanket",
     "hook": "5.0 mm",
     "gauge": "one unblocked square = 14 x 14 cm (5.5 in)",
     "guide":(
         "SIZE: 100 cm x 132 cm ( 19 x 52 inches )\n"
         "GRID: Requires 80 squares (8 across x 10 down ).\n\n"
         "SQUARE INSTRUCTIONS:\n"
         "1. Circle: Magic Ring, 12 double crochet. Work 3 rounds contrasting colors.\n"
         "2. Squaring Off: In round 4, work [3 tripple crochet, chain 2, 3 tripple crochet] in 4 corners.\n"
         "3. Join: Assemble using Continuous Join As you Go (CJAYG) method.\n"
         "4. Border: 1 round single crochet, 1 round double crochet and finish with slip stich"
     )},

     {"name": "Beehive Alpine Scarf",
      "type": "Scarf",
      "hook": "5.0 mm",
      "gauge": "14 single crochet x 16 rows = 10 x 10 cm",
      "guide":(
          "SIZE: 22 cm width x 220 cm length\n"
          "MATERIALS: 5-6 balls of 50 gram milk cotton yarn, 5.0mm hook\n\n"
          "INSTRUCTIONS:\n"
          "1. Ribbed Edge: Chain 11. Wrok 10 slip stich in BLO for 53 rows.\n"
          "2. Body: Work 31 double crochet evenly along long edge of ribbing.\n"
          "3. Alpine Pattern: Alternate 1 row single crochet with 1 row fpdc.\n"
          "4. Repeat until scarf measures 210 cm.\n"
          "5. ENd with 53 rows of 10 slip stich in BLO to mirror start."
      )},
      {"name": "Snuggle Bunny Amigurumi",
       "type": "Toy",
        "hook": "6.0 mm",
         "gauge": "Tight tension to prevent stuffing from showing",
          "guide": (
              "SIZE: Approx 36 cm soft plush toy\n"
              "MATERIALS: Snuggle yarn 130 gram, 16 mm safety eyes, stuffing.\n\n"
              "HEAD INSTRUCTIONS:\n"
              "1. Round 1: Magic Ring, 6 single crochet 6 stiches, \n"
              "2. Round 2: 2 single crochet im each stich around 12 stiches.\n"
              "3. Round 3-7: Increase by 6 stiches each round up to 42 stich count.\n"
              "4. Round 8-12: Single crochet even 42 stiches. Insert 166 mm eyes between rows 7-8.\n"
              "5. Round 13-18: Decrease by 6 stiches each round (*5 single crochet, single crochet 2 together, etc.)\n"
              "Stuff firmly, close openingand sew ears and body."
          ) },
          {
              "name": "Classic Baby Raglan Frock",
              "type": "Dress",
              "hook": "3.5 mm",
              "gauge": "20 double crochet = 10 cm",
            "guide": (
                "SIZE: 3 to 6 months (Chest: 44 cm)\n"
                "MATERIALS: Soft baby yarn ( 150 gram ). 3 small buttons\n\n"
                "INSTRUCTIONS:\n"
                "1. Chain 74. Divide: Back 22 stiches, Sleeves 12 stiches each , front 24 stiches.\n"
                "2. Yoke: Increase [1 double crochet, chain 2, 1 double crochet ] at 4 raglan corners each row.\n"
                "3. Underarm: Split sleeves, chain 4 under armhole, work body.\n"
                "4. Skirt: Work V-stiches ([1 double crochet, chain 1, 1 double crochet]) for 25 cm.\n"
                "5. Border: Finish hem with shell stiches."
            )          }
]
# Tab 4 for the widgets layout
tutorial_title = tk.Label(tab_patterns, text = " Free Pattern Tutorials & Guides ", font=("Arial", 14, "bold"))
tutorial_title.pack(pady=4)

# Search bar frame to search pattern
search_frame = tk.Frame(tab_patterns)
search_frame.pack(pady=3)
tk.Label(search_frame, text="Search Pattern:").grid(row=0, column=0, padx=4)
tutorial_search =tk.Entry(search_frame, width = 20)
tutorial_search.grid(row=0, column=1, padx=4)

# Split screen in two section
content_frame = tk.Frame(tab_patterns)
content_frame.pack(fill="both", expand= True,padx = 10, pady=10)
# Left side for the list
pattern_listbox = tk.Listbox(content_frame, width= 28, height = 16, font= ("Arial", 9))
pattern_listbox.pack(side="left", fill="y", padx = 5)
# Right side for the picture of the project
display = tk.Frame(content_frame, bd=1, relief="sunken", bg ="#ffffff")
display.pack(side="right", fill="both", expand = True, padx=5)
# Image label for the picture to show
image_label= tk.Label(display,text="[Select a pttern to view the tutorial]", bg = "#ffffff",font=("Arial", 10, "italic"))
image_label.pack(pady=6)

# Text box that will show the instructions
guide = tk.Text(display, wrap="word", width=40, height=12, font=("Arial",9),bd=0, bg="#ffffff")
guide.pack(fill="both",expand=True,padx=8,pady=4)
#Reference for the photo to load
current_photo=None
#Tab 4 function and main loop
def pattern_details(event=None):
# Will load the instructions and to display the image when pattern is clicked
    global current_photo
    selected_indices= pattern_listbox.curselection()
    if not selected_indices:
        return
    
    chosen_title=pattern_listbox.get(selected_indices[0])

    chosen_pattern = None
    for p in pattern_tutorial:
        if p["name"] in chosen_title:
            chosen_pattern = p
            break

    if chosen_pattern:
        guide.delete("1.0",tk.END)
        header = f"{chosen_pattern['name'].upper()}\n"
        header +=f"Type: {chosen_pattern['type']} | Hook: {chosen_pattern['hook']}\n"
        header +=f"Gauge: {chosen_pattern['gauge']}\n"
        header +="-" *60 +"\n\n"
        guide.insert(tk.END,header+ chosen_pattern["guide"])

        # For loading the images form the folder
        base= os.path.dirname(os.path.abspath(__file__))
        image_filename = os.path.join(base,"images",f"{chosen_pattern['name']}.jpg")
        try:
            if HAS_PIL and os.path.exists(image_filename):
                raw_image = Image.open(image_filename)
                
                resize_img = raw_image.resize((200, 200))
                current_photo = ImageTk.PhotoImage(resize_img)
                image_label.config(image=current_photo, text="")
               
                image_label.image = current_photo
            else:
                image_label.config(image="", text=f"[{chosen_pattern['name']}]", font=("Arial", 11, "bold"), fg="#2c3e50")
        except Exception as e:
            print("Image loading error:", e)
            image_label.config(image="", text=f"[{chosen_pattern['name']}]", font=("Arial", 11, "bold"), fg="#2c3e50")

def pattern_list(items):
#Will fill the listbox with pattern Title.
    pattern_listbox.delete(0,tk.END)
    for p in items:
        pattern_listbox.insert(tk.END,f"{p['name']} [{p['type']}]")
    if len(items)>0:
        pattern_listbox.select_set(0)
        pattern_details()

def pattern_search():
# Will filter the pattern searchbox based on search keywords
    query=tutorial_search.get().strip().lower()
    results=[]
    for p in pattern_tutorial:
        if query in p["name"].lower() or query in p["type"].lower() or query in p["guide"].lower():
            results.append(p)
    pattern_list(results)

def show_all():
# Will reset the search box and display all patterns.
    tutorial_search.delete(0,tk.END)
    pattern_list(pattern_tutorial)

# SEarch and show all buttons
tk.Button(search_frame,text="Search", command= pattern_search, bg = "#e2e3ef").grid(row=0,column=2,padx=3)
tk.Button(search_frame, text="Show All", command=show_all,bg="#e2e3e5").grid(row=0,column=3,padx=3)

pattern_listbox.bind("<<ListboxSelect>>", pattern_details)

pattern_list(pattern_tutorial)

refresh_project_listbox()
if __name__ == "__main__":
    root.mainloop()


