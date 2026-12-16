import json
import argparse
from pathlib import Path

def checkJsonFile() -> bool:
    a = Path("tasks.json")

    if a.exists():
        return True
    else:
        return False
    
def main() -> None:
    a = 1



if __name__ == "__main__":
    if (checkJsonFile() == False):
        f = open("tasks.json", "x")
        print("ass")
    print("balls")


