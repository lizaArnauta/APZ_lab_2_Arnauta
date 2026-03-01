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
    
    lab_map = client.get_map("lab2-map").blocking()
    for i in range(1000):
        lab_map.put(str(i), f"value_for_the_key_{i}")
    lab_map.put("race_key", 0)
    print("our writing is finished")
    client.shutdown()

if __name__ == "__main__":
    main()