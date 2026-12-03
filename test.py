import json
from datetime import datetime,timedelta


def table_booking():
        try:
            with open("Restaurant_system/database/table.json", 'r') as table_file:
                table_data = json.load(table_file)
            print("=============================================================================================================")
            print("*                                                Table Book                                                 *")
            print("=============================================================================================================\n")
            table_count = 0
            print("Table ID                       Table Type                         Table Capacity                       Status")
            print("-------------------------------------------------------------------------------------------------------------")
            for category in table_data:
                for table in table_data[category]:
                    if table["status"] == "Available":
                        table_count += 1
                        print(str(table_count).ljust(3),table["table_id"].ljust(28),table["table_type"].ljust(39) +str(table["table_capacity"]).ljust(27),str(table["status"]))
            while True:            
                table_id=input("Enter Table ID: ")
                if len(table_id)>2:
                    if table_id.isalnum():
                        break
                    else:
                        with open("logs/war.log",'a') as table_id_error:
                            table_id_error.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Table ID - Alpha Number Value Only\n")
                        print("Alpha Number Value Only")
                else:
                    with open("logs/war.log",'a') as table_error:
                        table_error.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Table ID - Maximum 3 Character or Number Allow\n")
                    print("Maximum 3 Character or Number Allow")
            table_count = 0
            for category in table_data:
                if category == "Booking_Table":
                    continue
                for table in table_data[category]:
                    if table["table_id"] == table_id:
                        if table["status"] == "Booked":
                            with open("logs/war.log",'a') as booked:
                                booked.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Table is Already Booked\n")
                            print("Table is Already Booked")
                            return
                        if table["status"] == "Available":
                            table_count += 1
                            while True:
                                table_type=input("Enter Booking Table Type: ").strip()
                                if len(table_type)>2:
                                    if table_type.replace("_","").isalnum():
                                        break
                                    else:
                                        with open("logs/war.log",'a') as type_error:
                                            type_error.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Table Type - Alpha Value Only\n")
                                        print("Alpha Value Only")
                                else:
                                    with open("logs/war.log",'a') as table_type_erro:
                                        table_type_erro.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Table Type - Maximum 3 Character Allow\n")
                                    print("Maximum 3 Character Allow")
                            customer_id = "C" + str(uuid.uuid4())[:9]
                            table["table_type"]==table_type
                            while True:
                                customer_name=input("Enter Customer Name: ").strip()
                                if len(customer_name)>2:
                                    if customer_name.replace(" ","").isalpha():
                                        break
                                    else:
                                        with open("logs/war.log",'a') as name_error:
                                            name_error.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Customer Name - Alpha Value Only\n")
                                        print("Alpha Value Only")
                                else:
                                    with open("logs/war.log",'a') as customer_name_error:
                                        customer_name_error.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Customer Name - Maximum 3 Character Allow\n")
                                    print("Maximum 3 Character Allow")
                            while True:
                                date=input("Enter Table Booking Date: ")
                                try:
                                    booking_date=datetime.strptime(date,"%d-%m-%Y")
                                    if booking_date.date()<datetime.now().date():
                                        with open("logs/war.log",'a') as back_time:
                                            back_time.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Booking Date - Back Date is Not Allow\n")
                                        print("Back Date is Not Allow")
                                    else:
                                        break
                                except ValueError:
                                    with open("logs/war.log",'a') as invalid_date:
                                        invalid_date.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Date - Invalid Date\n")
                                    print("Invalid Date")
                            while True:
                                time=input("Enter Table Booking Time: ")
                                try:
                                    booking_time=datetime.strptime(time,"%I:%M %p")
                                    if booking_time.time()<datetime.now().time():
                                        with open("logs/war.log",'a') as back_time_error:
                                            back_time_error.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Booking Time - Back Time is Not Allow\n")
                                        print("Back Time is Not Allow")
                                    else:
                                        break
                                except ValueError:
                                    with open("logs/war.log",'a') as invalid_time:
                                        invalid_time.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Invalid Time\n")
                                    print("Invalid Time")
                            while True:
                                try:
                                    duration=int(input("Enter Duration Time: "))
                                    if duration>0:
                                        break
                                    else:
                                        with open("logs/war.log",'a') as duration_error:
                                            duration_error.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Duration - 0 is Not Allow\n")
                                        print("0 is Not Allow")
                                except ValueError:
                                    with open("logs/war.log",'a') as duration_integer:
                                        duration_integer.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - Duration - Integer Value Only\n")
                                    print("Integer Value Only")
                            booking_datetime = datetime.combine(booking_date.date(),booking_time.time())
                            end_time=booking_datetime+timedelta(hours=duration)
                            table["status"] = "Booked"
                            data={
                                "table_id": table_id,
                                "table_type":table["table_type"],
                                "table_capacity":table["table_capacity"],
                                "customer_id":customer_id,
                                "customer_name":customer_name,
                                "date":date,
                                "start_time":time,
                                "duration":duration,
                                "end_time": end_time.strftime("%d-%m-%Y %I:%M %p"),
                                "status":table["status"]
                            }
                            try: 
                                table_data["Booking_Table"].append(data)
                            except KeyError:
                                with open("logs/war.log",'a') as invalid_type:
                                    invalid_type.write(f"[{str(datetime.now())}] Table Booking - Invalid Table Type\n")
                                print("Invalid Table Type")
                                return
                            with open("database/table.json", 'w') as table_file:
                                json.dump(table_data, table_file, indent=4)
                            with open("logs/table.log",'a') as table_book:
                                table_book.write(f"[{str(datetime.now())}] [INFO] - Table Booking - Table Booked Successful\n")
                            print("Table Booked Successfully")
            if table_count==0:
                with open("logs/war.log",'a') as booking_error:
                    booking_error.write(f"[{str(datetime.now())}] [WARNING] - Table Booking - table.json: Table Dat is not found\n")
                print("Table Data is not found")
        except FileNotFoundError:
            with open("logs/error.log",'a') as file_error:
                file_error.write(f"[{str(datetime.now())}] [ERROR] - Table Booking - table.json: File is not found\n")
            print("Data is not found")
# table_booking()



def available_inventory():

    try:
        with open("Restaurant_system/database/inventory.json", "r") as file:
            data = json.load(file)

        print("=" * 110)
        print("                  AVAILABLE INVENTORY STOCK")
        print("=" * 110)

        print(
            "S.No".ljust(8),
            "Inventory Name".ljust(20),
            "Opening".ljust(12),
            "Purchase".ljust(12),
            "Used".ljust(12),
            "Available".ljust(12),
            "Status"
        )

        print("-" * 110)

        for index, inventory in enumerate(data, start=1):

            available = (
                inventory.get("opening_stock", 0)
                + inventory.get("purchase_stock", 0)
                - inventory.get("used_stock", 0)
            )

            inventory["available_stock"] = available

            if available <= inventory.get("minimum_stock", 5):
                status = "LOW STOCK"
            else:
                status = "AVAILABLE"

            print(
                str(index).ljust(8),
                inventory["inventory_name"].ljust(20),
                str(inventory["opening_stock"]).ljust(12),
                str(inventory["purchase_stock"]).ljust(12),
                str(inventory["used_stock"]).ljust(12),
                str(available).ljust(12),
                status
            )

        print("=" * 110)

        with open("Restaurant_system/database/inventory.json", "w") as file:
            json.dump(data, file, indent=4)

    except FileNotFoundError:
        print("Inventory File Not Found")

    except json.JSONDecodeError:
        print("Invalid JSON Format")
available_inventory()        
        