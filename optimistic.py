import hazelcast
import time

def main():
    client = hazelcast.HazelcastClient(
        cluster_name="lab2-cluster",
        cluster_members=[
            "192.168.56.1:5701", 
            "192.168.56.1:5702", 
            "192.168.56.1:5703"
        ]
    )
    
    lab_map = client.get_map("lab2-map").blocking()
    lab_map.put_if_absent("optimistic_key", 0)
    start_time = time.time()
    for _ in range(10000):
        while True:
            old_value = lab_map.get("optimistic_key")
            new_value = old_value + 1
            if lab_map.replace_if_same("optimistic_key", old_value, new_value):
                break
    end_time = time.time()
    duration = end_time - start_time
    
    print(f"duration time is: {duration:.2f} sec")
    client.shutdown()

if __name__ == "__main__":
    main()