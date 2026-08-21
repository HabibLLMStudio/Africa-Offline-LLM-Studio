"""
============================================================
Africa Offline LLM Studio
Hardware & Inference Latency Benchmark
============================================================
"""

import time
import tracemalloc
from backend.core.orchestrator import process_request

def run_benchmark(prompt, label):
    print(f"\n--- Running Benchmark: {label} ---")
    tracemalloc.start()
    start_time = time.time()
    
    response = process_request(prompt)
    
    elapsed = time.time() - start_time
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    print(f"Status: {response.get('status')}")
    print(f"Route: {response.get('route')}")
    print(f"Model Used: {response.get('model')}")
    print(f"Execution Time: {elapsed:.2f} seconds")
    print(f"Peak Memory Allocated: {peak / (1024 * 1024):.2f} MB")

if __name__ == "__main__":
    print("Starting Offline LLM Studio Benchmarks...")
    
    # Test Programming Route
    run_benchmark("Write a Python function to sort a list", "Programming Route (qwen2.5-coder:1.5b)")
    
    # Test Math Route
    run_benchmark("Solve 3x + 12 = 45", "Math Route (qwen2-math:1.5b)")
    
    # Test General Route
    run_benchmark("Explain how solar panels work in simple terms", "General Route (llama3.2:1b)")
