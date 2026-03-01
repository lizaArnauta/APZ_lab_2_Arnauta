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
    
    queue = client.get_queue("bounded-queue").blocking()
    count = 0
    while True:
        item = queue.take()
        count += 1
        print(f"was read from queue {item}. item number overall: {count}")
        time.sleep(0.1) 

if __name__ == "__main__":
    main()