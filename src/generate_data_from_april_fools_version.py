import json


def main() -> dict:
    result: dict = {
        "april_fools": [
            {"id": "15w14a", "year": 2015},
            {"id": "1.RV-Pre1", "year": 2016},
            {"id": "3D Shareware v1.34", "year": 2019},
            {"id": "20w14infinite", "year": 2020},
            {"id": "22w13oneblockatatime", "year": 2022},
            {"id": "23w13a_or_b", "year": 2023},
            {"id": "24w14potato", "year": 2024},
            {"id": "25w14craftmine", "year": 2025},
            {"id": "26w14a", "year": 2026},
        ]
    }
    return result


if __name__ == "__main__":
    with open("result_of_april_fools_version.json", "wt") as f:
        f.write(json.dumps(main(), indent=2))
