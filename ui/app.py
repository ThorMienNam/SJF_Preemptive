import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import Canvas
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scheduler.sjf_preemptive import Process, SJFPreemptive


class SchedulerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SJF Preemptive (SRTF) CPU Scheduler")
        self.root.geometry("1200x800")
        self.root.resizable(True, True)
        
        self.processes = []
        self.scheduled_results = None
        
        self.setup_styles()
        self.create_widgets()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Header.TLabel', font=('Arial', 12, 'bold'))
        style.configure('Title.TLabel', font=('Arial', 14, 'bold'))
    
    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=0)
        main_frame.rowconfigure(2, weight=1)
        main_frame.rowconfigure(3, weight=0)
        main_frame.rowconfigure(4, weight=2)
        
        title_label = ttk.Label(main_frame, text="SJF Preemptive (SRTF) CPU Scheduler", style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=3, pady=10)
        
        self.create_input_section(main_frame)
        self.create_process_list_section(main_frame)
        
        run_button = ttk.Button(main_frame, text="▶ Run Algorithm", command=self.run_algorithm)
        run_button.grid(row=3, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        
        self.create_results_section(main_frame)
    
    def create_input_section(self, parent):
        input_frame = ttk.LabelFrame(parent, text="Add New Process", padding="10")
        input_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(input_frame, text="Process ID:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.pid_entry = ttk.Entry(input_frame, width=15)
        self.pid_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Arrival Time:").grid(row=0, column=2, sticky=tk.W, padx=5)
        self.at_entry = ttk.Entry(input_frame, width=15)
        self.at_entry.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Burst Time:").grid(row=0, column=4, sticky=tk.W, padx=5)
        self.bt_entry = ttk.Entry(input_frame, width=15)
        self.bt_entry.grid(row=0, column=5, padx=5, pady=5)
        
        add_button = ttk.Button(input_frame, text="+ Add Process", command=self.add_process)
        add_button.grid(row=0, column=6, padx=5, pady=5)
        
        clear_button = ttk.Button(input_frame, text="Clear All", command=self.clear_all)
        clear_button.grid(row=0, column=7, padx=5, pady=5)
    
    def create_process_list_section(self, parent):
        list_frame = ttk.LabelFrame(parent, text="Process List", padding="10")
        list_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        columns = ('PID', 'Arrival Time', 'Burst Time')
        self.tree = ttk.Treeview(list_frame, columns=columns, height=8, show='headings')
        
        self.tree.column('PID', width=100, anchor=tk.CENTER)
        self.tree.column('Arrival Time', width=120, anchor=tk.CENTER)
        self.tree.column('Burst Time', width=120, anchor=tk.CENTER)
        
        self.tree.heading('PID', text='Process ID')
        self.tree.heading('Arrival Time', text='Arrival Time')
        self.tree.heading('Burst Time', text='Burst Time')
        
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        delete_button = ttk.Button(list_frame, text="🗑 Delete Selected", command=self.delete_process)
        delete_button.grid(row=1, column=0, pady=5, sticky=tk.W)
    
    def create_results_section(self, parent):
        results_frame = ttk.LabelFrame(parent, text="Results", padding="10")
        results_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        notebook = ttk.Notebook(results_frame)
        notebook.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        gantt_frame = ttk.Frame(notebook)
        notebook.add(gantt_frame, text="Gantt Chart")
        gantt_frame.columnconfigure(0, weight=1)
        gantt_frame.rowconfigure(0, weight=1)
        
        self.gantt_text = tk.Text(gantt_frame, height=12, wrap=tk.WORD, font=('Courier', 10))
        gantt_scrollbar = ttk.Scrollbar(gantt_frame, orient=tk.VERTICAL, command=self.gantt_text.yview)
        self.gantt_text.configure(yscroll=gantt_scrollbar.set)
        
        self.gantt_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        gantt_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        table_frame = ttk.Frame(notebook)
        notebook.add(table_frame, text="Results Table")
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)
        
        self.results_text = tk.Text(table_frame, height=12, wrap=tk.WORD, font=('Courier', 10))
        results_scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.results_text.yview)
        self.results_text.configure(yscroll=results_scrollbar.set)
        
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        results_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        visual_frame = ttk.Frame(notebook)
        notebook.add(visual_frame, text="Visual Gantt Chart")
        visual_frame.columnconfigure(0, weight=1)
        visual_frame.rowconfigure(0, weight=1)
        
        self.gantt_canvas = Canvas(visual_frame, bg='white', height=400)
        h_scrollbar = ttk.Scrollbar(visual_frame, orient=tk.HORIZONTAL, command=self.gantt_canvas.xview)
        v_scrollbar = ttk.Scrollbar(visual_frame, orient=tk.VERTICAL, command=self.gantt_canvas.yview)
        self.gantt_canvas.configure(xscrollcommand=h_scrollbar.set, yscrollcommand=v_scrollbar.set)
        
        self.gantt_canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        h_scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))
        v_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
    
    def add_process(self):
        pid = self.pid_entry.get().strip()
        at_str = self.at_entry.get().strip()
        bt_str = self.bt_entry.get().strip()
        
        if not pid or not at_str or not bt_str:
            messagebox.showerror("Input Error", "All fields must be filled!")
            return
        
        try:
            arrival_time = int(at_str)
            burst_time = int(bt_str)
            
            if arrival_time < 0 or burst_time <= 0:
                messagebox.showerror("Input Error", "Arrival Time must be >= 0 and Burst Time must be > 0!")
                return
            
            for process in self.processes:
                if process.process_id == pid:
                    messagebox.showerror("Input Error", f"Process ID '{pid}' already exists!")
                    return
            
            process = Process(pid, arrival_time, burst_time)
            self.processes.append(process)
            
            self.tree.insert('', tk.END, values=(pid, arrival_time, burst_time))
            
            self.pid_entry.delete(0, tk.END)
            self.at_entry.delete(0, tk.END)
            self.bt_entry.delete(0, tk.END)
            self.pid_entry.focus()
            
        except ValueError:
            messagebox.showerror("Input Error", "Arrival Time and Burst Time must be integers!")
    
    def delete_process(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Error", "Please select a process to delete!")
            return
        
        item = selected[0]
        values = self.tree.item(item)['values']
        pid = values[0]
        
        self.processes = [p for p in self.processes if p.process_id != pid]
        self.tree.delete(item)
    
    def clear_all(self):
        if not self.processes:
            messagebox.showinfo("Info", "No processes to clear!")
            return
        
        if messagebox.askyesno("Confirm", "Clear all processes?"):
            self.processes = []
            self.tree.delete(*self.tree.get_children())
            self.gantt_text.delete(1.0, tk.END)
            self.results_text.delete(1.0, tk.END)
            self.gantt_canvas.delete("all")
    
    def run_algorithm(self):
        if not self.processes:
            messagebox.showerror("Error", "Please add at least one process!")
            return
        
        try:
            scheduler = SJFPreemptive(self.processes)
            results, gantt_chart_text, timeline = scheduler.run()
            
            self.gantt_text.delete(1.0, tk.END)
            self.gantt_text.insert(tk.END, gantt_chart_text)
            
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, scheduler.get_results_table())
            
            self.draw_gantt_chart(timeline, scheduler.current_time)
            
            messagebox.showinfo("Success", "Algorithm executed successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def draw_gantt_chart(self, timeline, total_time):
        self.gantt_canvas.delete("all")
        
        if not timeline:
            return
        

        colors = {
            'P1': '#FF6B6B', 'P2': '#4ECDC4', 'P3': '#45B7D1', 'P4': '#FFA07A',
            'P5': '#98D8C8', 'P6': '#F7DC6F', 'P7': '#BB8FCE', 'P8': '#85C1E2',
            'P9': '#F8B195', 'P10': '#A7E7A5', 'P11': '#F68E5C', 'P12': '#53E9A6'
        }
        
        default_color = '#A0A0A0'
        

        left_margin = 80
        top_margin = 5
        block_width = 30
        block_height = 40
        spacing = 10
        

        unique_processes = []
        seen = set()
        for _, pid in timeline:
            if pid not in seen:
                unique_processes.append(pid)
                seen.add(pid)
        

        gantt_data = []
        current_process = None
        start_time = 0
        
        for time_unit, pid in timeline:
            if pid != current_process:
                if current_process is not None:
                    gantt_data.append((current_process, start_time, time_unit))
                current_process = pid
                start_time = time_unit
        
        if current_process is not None:
            gantt_data.append((current_process, start_time, timeline[-1][0] + 1))
        

        max_time = int(total_time) + 1
        

        for t in range(max_time):
            x = left_margin + t * block_width

            self.gantt_canvas.create_line(
                x, top_margin - 10, x, top_margin + len(unique_processes) * (block_height + spacing) + 20,
                fill='#DDDDDD', width=1
            )

            self.gantt_canvas.create_text(
                x + block_width // 2, top_margin - 30,
                text=str(t),
                font=('Arial', 9, 'bold'),
                fill='#333333'
            )
        

        for idx, process_id in enumerate(unique_processes):
            y = top_margin + idx * (block_height + spacing)
            

            self.gantt_canvas.create_text(
                left_margin - 40, y + block_height // 2,
                text=process_id,
                font=('Arial', 10, 'bold'),
                fill='#333333',
                anchor=tk.E
            )
            

            if idx % 2 == 0:
                self.gantt_canvas.create_rectangle(
                    left_margin - 5, y - 5,
                    left_margin + max_time * block_width + 10, y + block_height + 5,
                    fill='#F9F9F9',
                    outline=''
                )
        

        for process_id, start, end in gantt_data:
            idx = unique_processes.index(process_id)
            y = top_margin + idx * (block_height + spacing)
            x = left_margin + start * block_width
            width = (end - start) * block_width
            
            color = colors.get(process_id, default_color)
            

            self.gantt_canvas.create_rectangle(
                x, y, x + width, y + block_height,
                fill=color,
                outline='#333333',
                width=2
            )
            

            self.gantt_canvas.create_text(
                x + width // 2, y + block_height // 2,
                text=f"{start}-{end}",
                font=('Arial', 8, 'bold'),
                fill='white'
            )
        

        self.gantt_canvas.create_rectangle(
            left_margin - 5, top_margin - 5,
            left_margin + max_time * block_width + 10,
            top_margin + len(unique_processes) * (block_height + spacing) + 10,
            outline='#333333',
            width=2
        )
        

        bbox = self.gantt_canvas.bbox("all")
        if bbox:
            self.gantt_canvas.configure(scrollregion=bbox)


def main():
    root = tk.Tk()
    app = SchedulerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
