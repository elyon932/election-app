import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from domain import Resident, Candidate, Apartment

# Main class of the Graphical Interface 
class ElectionApp:
    def __init__(self, root, ballot_box):
        self.root = root
        self.ballot_box = ballot_box
        self.root.title("Condominium Election System")
        self.root.geometry("900x650")
        
        # Style configuration
        style = ttk.Style()
        style.theme_use('clam')

        self.setup_ui()

    # Sets up the tabs and interface components 
    def setup_ui(self):
        tab_control = ttk.Notebook(self.root)

        self.tab_registration = ttk.Frame(tab_control)
        self.tab_voting = ttk.Frame(tab_control)
        self.tab_results = ttk.Frame(tab_control)

        tab_control.add(self.tab_registration, text='Registration & Config')
        tab_control.add(self.tab_voting, text='Electronic Ballot')
        tab_control.add(self.tab_results, text='Results')
        
        tab_control.pack(expand=1, fill="both")

        self.build_registration_tab()
        self.build_voting_tab()
        self.build_results_tab()

    # Builds the registration screen for apartments and residents/candidates 
    def build_registration_tab(self):
        frame = ttk.LabelFrame(self.tab_registration, text="Manage Condominium", padding=20)
        frame.pack(padx=20, pady=20, fill="both", expand=True)

        # Configure column 1 to expand and occupy extra space
        frame.columnconfigure(1, weight=1)
        # Configure row 4 (listbox) to expand vertically
        frame.rowconfigure(4, weight=1)

        # Inputs
        ttk.Label(frame, text="Apartment Number:").grid(row=0, column=0, sticky="w", pady=5)
        self.entry_apt = ttk.Entry(frame)
        self.entry_apt.grid(row=0, column=1, sticky="ew", pady=5)

        ttk.Label(frame, text="Resident Name:").grid(row=1, column=0, sticky="w", pady=5)
        self.entry_name = ttk.Entry(frame)
        self.entry_name.grid(row=1, column=1, sticky="ew", pady=5)

        self.var_candidate = tk.BooleanVar()
        ttk.Checkbutton(frame, text="Running for Manager?", variable=self.var_candidate).grid(row=2, column=0, columnspan=2, pady=10, sticky="w")

        # Save Button
        btn_save = ttk.Button(frame, text="Register Person/Apartment", command=self.action_register)
        btn_save.grid(row=3, column=0, columnspan=2, sticky="ew", pady=10)

        # List of logs/status
        self.listbox_status = tk.Listbox(frame, height=15)
        self.listbox_status.grid(row=4, column=0, columnspan=2, sticky="nsew", pady=10)

    # Builds the voting screen 
    def build_voting_tab(self):
        frame = ttk.LabelFrame(self.tab_voting, text="Voting Area", padding=20)
        frame.pack(padx=20, pady=20, fill="both", expand=True)

        ttk.Label(frame, text="Select your Apartment:").pack(pady=5)
        self.combo_apt_vote = ttk.Combobox(frame, state="readonly")
        self.combo_apt_vote.pack(pady=5, fill="x")

        ttk.Label(frame, text="Enter Candidate Number:").pack(pady=5)
        self.entry_vote_candidate = ttk.Entry(frame)
        self.entry_vote_candidate.pack(pady=5, fill="x")

        btn_vote = ttk.Button(frame, text="CONFIRM VOTE", command=self.action_vote)
        btn_vote.pack(pady=20, ipady=10, fill="x")

        # Info of available candidates
        self.lbl_info_candidates = ttk.Label(frame, text="Available candidates will appear here.", background="#f0f0f0", relief="sunken")
        self.lbl_info_candidates.pack(pady=10, fill="both", expand=True)

        # Button to update lists
        ttk.Button(frame, text="Update Ballot Data", command=self.update_voting_data).pack(pady=5)

    # Builds the results viewing screen 
    def build_results_tab(self):
        self.frame_results = ttk.Frame(self.tab_results)
        self.frame_results.pack(fill="both", expand=True, padx=10, pady=10)

        self.btn_generate_chart = ttk.Button(self.frame_results, text="End Election and Generate Chart", command=self.action_generate_chart)
        self.btn_generate_chart.pack(pady=10)

        self.container_chart = ttk.Frame(self.frame_results)
        self.container_chart.pack(fill="both", expand=True)

    # Logic to register resident/candidate and instantiate apartment if necessary 
    def action_register(self):
        apt_num = self.entry_apt.get().strip()
        name = self.entry_name.get().strip()

        if not apt_num or not name:
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        try:
            apt_num = int(apt_num)
        except ValueError:
            messagebox.showerror("Error", "Apartment number must be an integer.")
            return

        # Check if apartment already exists in the ballot box, otherwise create
        if apt_num in self.ballot_box.apartments:
            apartment = self.ballot_box.apartments[apt_num]
        else:
            apartment = Apartment(apt_num)
            self.ballot_box.register_apartment(apartment)

        # Create Resident or Candidate
        if self.var_candidate.get():
            new_person = Candidate(name, apartment)
            self.ballot_box.register_candidate(new_person)
            msg = f"Candidate {name} (No. {new_person.number}) added to Apt {apt_num}."
        else:
            new_person = Resident(name, apartment)
            msg = f"Resident {name} added to Apt {apt_num}."

        apartment.add_resident(new_person)
        
        self.listbox_status.insert(0, msg)
        self.clear_registration_fields()
        self.update_voting_data()

    # Clear text fields after registration 
    def clear_registration_fields(self):
        self.entry_name.delete(0, tk.END)
        self.entry_apt.delete(0, tk.END)
        self.var_candidate.set(False)

    # Update comboboxes and lists on the voting tab 
    def update_voting_data(self):
        # Update Apartment Combo (checks for 'has_voted')
        pending_apts = [apt.number for apt in self.ballot_box.apartments.values() if not apt.has_voted]
        self.combo_apt_vote['values'] = sorted(pending_apts)
        
        # Update visual list of candidates
        text_candidates = "REGISTERED CANDIDATES:\n\n"
        for num, cand in self.ballot_box.candidates.items():
            text_candidates += f"NUMBER {num}: {cand.name} (Apt {cand.apartment.number})\n"
        
        self.lbl_info_candidates.config(text=text_candidates)

    # Execute the vote connecting the GUI with the Ballot Box logic 
    def action_vote(self):
        selected_apt = self.combo_apt_vote.get()
        candidate_num = self.entry_vote_candidate.get()

        if not selected_apt or not candidate_num:
            messagebox.showwarning("Attention", "Select the apartment and enter the candidate number.")
            return

        try:
            msg = self.ballot_box.compute_vote(int(selected_apt), int(candidate_num))
            messagebox.showinfo("Success", msg)
            
            self.combo_apt_vote.set('')
            self.entry_vote_candidate.delete(0, tk.END)
            self.update_voting_data()

            # Automatic check for end of election
            if self.ballot_box.voting_closed():
                messagebox.showinfo("Election Ended", "All apartments have voted! See results.")
                self.action_generate_chart()

        except Exception as e:
            messagebox.showerror("Vote Error", str(e))

    # Generate the bar chart using Matplotlib inside Tkinter 
    def action_generate_chart(self):
        # Clear previous chart if any
        for widget in self.container_chart.winfo_children():
            widget.destroy()

        candidates, votes = self.ballot_box.get_result_data()

        if not candidates:
            messagebox.showinfo("Warning", "No candidates registered.")
            return

        # Create the Figure
        fig, ax = plt.subplots(figsize=(8, 5))
        bars = ax.bar(candidates, votes, color='#4a90e2')
        
        ax.set_title('Building Manager Election Results', fontsize=14)
        ax.set_xlabel('Candidates', fontsize=12)
        ax.set_ylabel('Total Votes', fontsize=12)
        ax.set_ylim(0, max(votes) + 1 if votes else 1)

        # Add labels to the bars
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'{height}',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 3), 
                        textcoords="offset points",
                        ha='center', va='bottom')

        # Embed into Tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.container_chart)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
        
        # Focus on the results tab
        self.root.nametowidget(self.tab_results.winfo_parent()).select(self.tab_results)