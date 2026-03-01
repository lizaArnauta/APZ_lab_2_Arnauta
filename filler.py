import hazelcast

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
    for i in range(1, 101):
        queue.put(i)
        print(f"written in queue: {i}")
    print("done")
    client.shutdown()

if __name__ == "__main__":
    main()