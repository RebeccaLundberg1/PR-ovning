from config import APP_NAME, VERSION

def main():
    name = input("Vad heter du? ")
    print(f"Välkommen till {APP_NAME} v{VERSION}, {name}")

if __name__ == "__main__":
    main()
