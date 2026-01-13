import time
import tracemalloc


def measure(nums1, nums2, label):
    print(f"[{label}]")

    # ----------------------
    # 1. set への移行時間
    # ----------------------
    tracemalloc.start()
    t0 = time.perf_counter()

    nums1_set = set(nums1)

    t1 = time.perf_counter()
    _, peak_set = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"  set build time: {t1 - t0:.6f} sec")
    print(f"  set build peak memory: {peak_set / 1024 / 1024:.2f} MB")

    # ----------------------
    # 2. intersection 時間
    # ----------------------
    tracemalloc.start()
    t2 = time.perf_counter()

    result = nums1_set.intersection(nums2)

    t3 = time.perf_counter()
    _, peak_inter = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"  intersection time: {t3 - t2:.6f} sec")
    print(f"  intersection peak memory: {peak_inter / 1024 / 1024:.2f} MB")
    print(f"  result size: {len(result)}\n")


if __name__ == "__main__":
    nums_big = range(10**7)  # 安全なサイズ
    nums_small = range(10)

    measure(nums_big, nums_small, "big set ∩ small")
    measure(nums_small, nums_big, "small set ∩ big")
