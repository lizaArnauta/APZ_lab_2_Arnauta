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
    lab_map.put_if_absent("pessimistic_key", 0)
    start_time = time.time()
    
    for _ in range(10000):
        lab_map.lock("pessimistic_key")
        try:
            value = lab_map.get("pessimistic_key")
            value += 1
            lab_map.put("pessimistic_key", value)
        finally:
            lab_map.unlock("pessimistic_key")
            
    end_time = time.time()
    print(f"done, time is: {end_time - start_time:.2f} in sec")
    
    client.shutdown()

if __name__ == "__main__":
    main()