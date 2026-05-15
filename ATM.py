withdraw = input("Enter the amount you want to withdraw: " \
"Enter 0 to exit: ")
if withdraw == "0":
    print("NaN detected")
else:
    withdraw = int(withdraw)
    Rs2000 = withdraw // 2000 # type: ignore
    Rs500 = (withdraw % 2000) // 500 # type: ignore
    Rs200 = ((withdraw % 2000) % 500) // 200 # type: ignore
    Rs100 = (((withdraw % 2000) % 500) % 200) // 100 # type: ignore
    Rs50 = ((((withdraw % 2000) % 500) % 200) % 100) // 50 # type: ignore
    Rs20 = ((((withdraw % 2000) % 500) % 200) % 100) % 5
    Rs10 = ((((((withdraw % 2000) % 500) % 200) % 100) % 50) % 20) // 10 # type: ignore
    print("Notes to withdraw: ") # type: ignore
    print(f"2000: {Rs2000}") # type: ignore
    print(f"500: {Rs500}") # type: ignore
    print(f"200: {Rs200}") # type: ignore
    print(f"100: {Rs100}") # type: ignore
    print(f"50: {Rs50}") # type: ignore
    print(f"20: {Rs20}") # type: ignore
    print(f"10: {Rs10}") # type: ignore

