import logging
logging.basicConfig(level=logging.INFO,format='%(message)s')

class DataCargoBox:
    def __init__(self, client_name: str):
        self.client_name = client_name
        self.stored_records = []
        logging.info(f"Secure cargo box generated for : {self.client_name}")

    def drop_in_data(self, record_text: str):
        self.stored_records.append(record_text)
        logging.info(f"Added data to cargo box for {self.client_name} box: {record_text}")

if __name__ == "__main__":
    print("Starting Tiny Runspace")

    # Create a cargo box for a client
    box_A = DataCargoBox("Client_Alpha")
    box_B = DataCargoBox("Client_Beta")

    print("\nDropping in cargo boxes...\n")

    box_A.drop_in_data("Transcation_ID_9921")c

    print("\nInventory Verification...\n")
    print(f"Box A contents: {box_A.stored_records}")
    print(f"Box B contents: {box_B.stored_records}")