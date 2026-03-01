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
    lab_map.put_if_absent("race_key", 0)
    
    for _ in range(10000):
        value = lab_map.get("race_key")
        value += 1
        lab_map.put("race_key", value)
    print("done")
    client.shutdown()

if __name__ == "__main__":
    main()
