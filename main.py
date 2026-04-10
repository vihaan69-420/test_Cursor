import datetime
import platform
import sys


def get_system_info():
    return {
        "python_version": sys.version,
        "platform": platform.system(),
        "platform_version": platform.version(),
        "machine": platform.machine(),
        "timestamp": datetime.datetime.now().isoformat(),
    }


def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to the test_Cursor repo."


def calculate_stats(numbers: list[float]) -> dict:
    if not numbers:
        return {"error": "Empty list provided"}
    return {
        "count": len(numbers),
        "sum": sum(numbers),
        "mean": sum(numbers) / len(numbers),
        "min": min(numbers),
        "max": max(numbers),
    }


def main():
    print("=" * 50)
    print("  test_Cursor - Built by Cursor AI Agent")
    print("=" * 50)

    print("\n--- Greeting ---")
    print(greet("Vihaan"))

    print("\n--- System Info ---")
    info = get_system_info()
    for key, value in info.items():
        print(f"  {key}: {value}")

    print("\n--- Stats Calculator ---")
    sample_data = [23, 45, 12, 67, 34, 89, 56, 11, 78, 43]
    stats = calculate_stats(sample_data)
    print(f"  Data: {sample_data}")
    for key, value in stats.items():
        print(f"  {key}: {value}")

    print("\n" + "=" * 50)
    print("  Program completed successfully!")
    print("=" * 50)


if __name__ == "__main__":
    main()
