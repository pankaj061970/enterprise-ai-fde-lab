import csv
import os

def create_dummy_data(filename):
    print(f"1. Creating a file named '{filename}' with some dummy data...")
    # Create a CSV file with dummy data
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["timestap","status","message"])
        # Add 5 dummy rows
        writer.writerow(["2024-06-01 10:00:00", "success", "Operation completed successfully."])
        writer.writerow(["2024-06-01 10:05:00", "error", "An error occurred during processing."])
        writer.writerow(["2024-06-01 10:10:00", "success", "Data processed without issues."])
        writer.writerow(["2024-06-01 10:15:00", "warning", "Processing completed with warnings."])
        writer.writerow(["2024-06-01 10:20:00", "success", "All tasks completed successfully."])

        

def run_simple_pipeline(filename):
    print(f"\n 2. Starting the data pipeline on '{filename}'...")
    # Read the CSV file and print its contents

    error_count = 0
    total_count = 0

    # "with open" automatically open and safely close the file with done
    with open(filename, mode='r', encoding='utf-8') as file:

        
        csv_reader = csv.DictReader(file)

        for row in csv_reader:
            total_count += 1
            # Look inside the dictionary to find the status
            if row["status"] == "error":
                error_count += 1
                print(f"\n Found an error at time {row['timestap']} : {row['message']}")
            else:
                print(f"\n Just processing normal row:{row['message']}")

    print(f"\n 3. Pipeline finished! Processed: {total_count}, Errors found: {error_count}")
    

#This runs the program when you click execute
if __name__ == "__main__":
    # Define the filename for the dummy data
    filename = "dummy_data.csv"
    
    # Create dummy data
    create_dummy_data(filename)
    
    # Run the simple pipeline
    run_simple_pipeline(filename)

    # Clean up the dummy data file after processing
    if os.path.exists(filename):
        os.remove(filename)
        print(f"\n 4. Cleaned up by deleting the file '{filename}'.\n")      

    
        