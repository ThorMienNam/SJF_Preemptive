"""
Example usage of the SRTF scheduler without GUI.

This script demonstrates how to use the scheduler programmatically.
"""

import sys
import os


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from scheduler.sjf_preemptive import Process, SJFPreemptive


def example_1():
    """Example 1: Basic example from requirements."""
    print("=" * 70)
    print("EXAMPLE 1: Basic Example")
    print("=" * 70)

    processes = [
        Process("P1", 0, 8), 
        Process("P2", 1, 4),
        Process("P3", 2, 2)
    ]

    scheduler = SJFPreemptive(processes)
    results, gantt_text, timeline = scheduler.run()
    

    print("\nInput Processes:")
    for p in processes:
        print(f"  {p.process_id}: Arrival Time={p.arrival_time}, Burst Time={p.burst_time}")
    
    print("\n" + gantt_text)
    print(scheduler.get_results_table())


def example_2():
    """Example 2: All processes arrive at the same time."""
    print("=" * 70)
    print("EXAMPLE 2: All Processes Arrive Simultaneously")
    print("=" * 70)

    processes = [
        Process("P1", 0, 5),
        Process("P2", 0, 3),
        Process("P3", 0, 2)
    ]
    

    scheduler = SJFPreemptive(processes)
    results, gantt_text, timeline = scheduler.run()
    

    print("\nInput Processes:")
    for p in processes:
        print(f"  {p.process_id}: Arrival Time={p.arrival_time}, Burst Time={p.burst_time}")
    
    print("\nExpected Behavior:")
    print("  Since all arrive at t=0, first execute P3 (BT=2)")
    print("  Then P2 (BT=3), then P1 (BT=5)")
    
    print("\n" + gantt_text)
    print(scheduler.get_results_table())


def example_3():
    """Example 3: Complex example with multiple processes."""
    print("=" * 70)
    print("EXAMPLE 3: Complex Example with Multiple Processes")
    print("=" * 70)
    

    processes = [
        Process("P1", 0, 3),
        Process("P2", 1, 6),
        Process("P3", 2, 4),
        Process("P4", 3, 2),
        Process("P5", 4, 5)
    ]
    

    scheduler = SJFPreemptive(processes)
    results, gantt_text, timeline = scheduler.run()
    

    print("\nInput Processes:")
    for p in processes:
        print(f"  {p.process_id}: Arrival Time={p.arrival_time}, Burst Time={p.burst_time}")
    
    print("\n" + gantt_text)
    print(scheduler.get_results_table())


def example_4():
    """Example 4: Demonstrating preemption."""
    print("=" * 70)
    print("EXAMPLE 4: Demonstrating Preemption")
    print("=" * 70)
    

    processes = [
        Process("P1", 0, 10),   # Starts but will be preempted
        Process("P2", 2, 2),    # Arrives and preempts P1
        Process("P3", 4, 4)     # Arrives during P2
    ]
    

    scheduler = SJFPreemptive(processes)
    results, gantt_text, timeline = scheduler.run()
    

    print("\nInput Processes:")
    for p in processes:
        print(f"  {p.process_id}: Arrival Time={p.arrival_time}, Burst Time={p.burst_time}")
    
    print("\nExpected Behavior:")
    print("  t=0-2: P1 executes (10 units remaining)")
    print("  t=2-4: P2 arrives with BT=2, preempts P1")
    print("  t=4-8: P3 arrives with BT=4, P1 resumes (8 units left)")
    print("  t=8-12: P1 continues")
    
    print("\n" + gantt_text)
    print(scheduler.get_results_table())


def main():
    """Run all examples."""
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 68 + "║")
    print("║" + "  SRTF (Shortest Remaining Time First) CPU Scheduler Examples".center(68) + "║")
    print("║" + " " * 68 + "║")
    print("╚" + "=" * 68 + "╝")
    print()
    

    example_1()
    print("\n")
    
    example_2()
    print("\n")
    
    example_3()
    print("\n")
    
    example_4()
    print("\n")
    
    print("=" * 70)
    print("All examples completed!")
    print("=" * 70)
    print("\nTo run the interactive GUI application, execute:")
    print("  python main.py")
    print()


if __name__ == "__main__":
    main()
