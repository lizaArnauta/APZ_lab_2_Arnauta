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

    map_size = lab_map.size()
    print(f"map size is: {map_size}")

    print("checking 5 first entries:")
    for i in range(5):
        value = lab_map.get(str(i))
        print(f"key {i}: {value}")
    client.shutdown()

if __name__ == "__main__":
    main()