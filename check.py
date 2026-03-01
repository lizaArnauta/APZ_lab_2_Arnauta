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
    final_value = lab_map.get("race_key")
    print(f"final value of the race key: {final_value}")
    
    client.shutdown()

if __name__ == "__main__":
    main()