import urllib.request
import urllib.parse

BASE_URL = "http://localhost:5000"

def consume(endpoint):
    url = f"{BASE_URL}{endpoint}"
    try:
        with urllib.request.urlopen(url) as response:
            return response.read().decode()
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    operations = [
        "/calculadora/suma/3/5",
        "/calculadora/resta/10/4",
        "/calculadora/multiplicacion/6/7",
        "/calculadora/division/20/4",
        "/calculadora/division/20/0",
        "/calculadora/potencia/2/8",
    ]

    for op in operations:
        print(f"GET {op}")
        print(consume(op))
        print()

