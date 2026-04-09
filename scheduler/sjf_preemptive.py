class Process:
    def __init__(self, process_id, arrival_time, burst_time):
        self.process_id = process_id
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.remaining_time = burst_time
        self.completion_time = 0
        self.turnaround_time = 0
        self.waiting_time = 0
    
    def __repr__(self):
        return f"Process({self.process_id}, AT={self.arrival_time}, BT={self.burst_time})"


class SJFPreemptive:
    def __init__(self, processes):
        self.processes = sorted(processes, key=lambda p: p.arrival_time)
        self.gantt_chart = []
        self.timeline = []
        self.current_time = 0
    
    def run(self):
        ready_queue = []
        completed_processes = []
        current_process = None
        process_index = 0
        
        self.timeline = []
        self.gantt_chart = []
        
        while process_index < len(self.processes) or current_process is not None or ready_queue:
            while process_index < len(self.processes) and self.processes[process_index].arrival_time <= self.current_time:
                ready_queue.append(self.processes[process_index])
                process_index += 1
            
            if current_process is None:
                if ready_queue:
                    current_process = min(ready_queue, key=lambda p: p.remaining_time)
                    ready_queue.remove(current_process)
                    self.gantt_chart.append((current_process.process_id, self.current_time))
                elif process_index < len(self.processes):
                    self.current_time = self.processes[process_index].arrival_time
                    continue
                else:
                    break
            
            current_process.remaining_time -= 1
            self.timeline.append((self.current_time, current_process.process_id))
            self.current_time += 1
            
            if current_process.remaining_time == 0:
                current_process.completion_time = self.current_time
                completed_processes.append(current_process)
                current_process = None
                
                while process_index < len(self.processes) and self.processes[process_index].arrival_time <= self.current_time:
                    ready_queue.append(self.processes[process_index])
                    process_index += 1
            else:
                while process_index < len(self.processes) and self.processes[process_index].arrival_time <= self.current_time:
                    new_process = self.processes[process_index]
                    ready_queue.append(new_process)
                    process_index += 1
                    
                    if new_process.remaining_time < current_process.remaining_time:
                        ready_queue.remove(new_process)
                        ready_queue.append(current_process)
                        current_process = new_process
                        self.gantt_chart.append((current_process.process_id, self.current_time))
        
        for process in self.processes:
            process.turnaround_time = process.completion_time - process.arrival_time
            process.waiting_time = process.turnaround_time - process.burst_time
        
        return self.processes, self.generate_gantt_chart_text(), self.timeline
    
    def generate_gantt_chart_text(self):
        if not self.timeline:
            return "No processes to schedule"
        
        gantt_text = "Gantt Chart Timeline:\n"
        gantt_text += "=" * 80 + "\n"
        
        max_time = max(t[0] for t in self.timeline) + 1
        

        time_to_process = {}
        for time_unit, pid in self.timeline:
            time_to_process[time_unit] = pid
        

        gantt_text += "Time: "
        for t in range(int(max_time)):
            gantt_text += f"{t:>3} "
        gantt_text += "\n"
        

        gantt_text += "Proc: "
        for t in range(int(max_time)):
            proc = time_to_process.get(t, "-")
            gantt_text += f"{proc:>3} "
        gantt_text += "\n"
        
        gantt_text += "=" * 80 + "\n"
        

        gantt_text += "Order: "
        prev_process = None
        for time_unit, pid in self.timeline:
            if pid != prev_process:
                gantt_text += f" → {pid}"
                prev_process = pid
        gantt_text += "\n"
        
        return gantt_text
    
    def get_results_table(self):
        results = "Process | Arrival | Burst | Completion | TAT | WT\n"
        results += "-" * 70 + "\n"
        
        for process in self.processes:
            results += f"{process.process_id:<8} | {process.arrival_time:<7} | {process.burst_time:<5} | {process.completion_time:<10} | {process.turnaround_time:<3} | {process.waiting_time:<3}\n"
        
        avg_tat = sum(p.turnaround_time for p in self.processes) / len(self.processes)
        avg_wt = sum(p.waiting_time for p in self.processes) / len(self.processes)
        
        results += "-" * 70 + "\n"
        results += f"Average Turnaround Time: {avg_tat:.2f}\n"
        results += f"Average Waiting Time: {avg_wt:.2f}\n"
        
        return results
