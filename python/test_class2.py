import sys
import os

# Add the build directory to the Python path
build_dir = os.path.join(os.path.dirname(__file__), '..', 'build')
sys.path.insert(0, os.path.abspath(build_dir))

try:
    import _example2

    # 創建一個 Pet 物件
    my_pet = _example2.Pet("Buddy", 5)
    print(f"Initial pet name: {my_pet.get_name()}, age: {my_pet.get_age()}")
    print(my_pet.say_hello())

    # 使用屬性訪問和修改名稱
    my_pet.name = "Lucy"
    print(f"New pet name (via property): {my_pet.name}")
    print(my_pet.say_hello())

    # 嘗試訪問只讀屬性
    print(f"Pet age (read-only property): {my_pet.age_readonly}")

    # 嘗試修改只讀屬性 (這會導致 AttributeError)
    try:
        my_pet.age_readonly = 6
    except AttributeError as e:
        print(f"Caught expected error when trying to set read-only property: {e}")

    print("Test passed for _example2!")

except ImportError as e:
    print(f"Error importing _example2 module: {e}")
    print("Please ensure the C++ module is built and the build directory is in PYTHONPATH.")
    print(f"Current sys.path: {sys.path}")
except Exception as e:
    print(f"An error occurred: {e}")
