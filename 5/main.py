import json

def main():
    with open("sales.json", "r") as f:
        data = json.load(f)

    with open("revenue.txt", "w") as f_out:
        for record in data:
            revenue = record["price"] * record["qty"]
            f_out.write(f"{record['item']} ----> {revenue}\n")

if __name__ == "__main__":
    main()