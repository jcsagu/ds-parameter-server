import random
import time

from worker import WorkerNode
from generated import parameter_server_pb2 as ps_pb2

class WorkerEmulator:
    pass

def worker_loop(
    server_addr: str,
    worker_id: int,
    T: int,
    width: int,
    key_range: range,
    seed: int,
    keys_per_iter: int = 3,
    compute_ms: int = 2500
):
    random_generator = random.Random(seed * worker_id)
    sample_size = min(keys_per_iter, len(key_range))

    worker_node = WorkerNode(server_addr, worker_id)

    try:
        for t in range(1, T+1):
            start = time.monotonic_ns()

            sample_keys = sorted(random_generator.sample(key_range, sample_size))
            pull_task = worker_node.pull(sample_keys)
            pull_wait = pull_task.wait()

            time.sleep(compute_ms / 1000) # ML Emulation

            push_opts = ps_pb2.CallOptions(dependencies=[pull_task.task_id])
            push_task = worker_node.push(
                sample_keys,
                [random_generator.uniform(0, 10) for _ in range(sample_size * width)],
                push_opts
            )
            push_wait = push_task.wait()

            end = time.monotonic_ns()

            print(f"\nTime (ns) elapsed for t#{t}: {end-start}")
    except Exception as e:
        print(str(e))
        raise
    finally:
        worker_node.close()
