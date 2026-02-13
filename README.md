# Pybind11 範例專案
官方Github：https://github.com/pybind/pybind11

這個專案展示了如何使用 `pybind11` 將 C++ 程式碼與 Python 進行整合的基本設定。它包含：
- 位於 `src/` 目錄的 C++ 原始碼。
- 位於 `python/` 目錄的 Python 腳本。
- 用於建置 `pybind11` 模組的 `CMakeLists.txt`。
- 提供設定說明的 `README.md`。

## 專案結構

```
pyblind11_example/
├── CMakeLists.txt
├── README.md
├── python/
│   ├── test_class1.py
│   └── test_class2.py
└── src/
    ├── example1.cpp
    └── example2.cpp
```

## 概念概覽

### 什麼是 pybind11？
**pybind11** 是一個輕量化、僅需標頭檔（Header-only）的 C++ 函式庫，其核心目標是建立 C++11（或更高版本）與 Python 之間的無縫互操作性。它深受 **Boost.Python** 啟發，但透過現代 C++ 特性（如編譯時內省）大幅簡化了程式碼量。它負責處理 C++ 型別與 Python 物件之間的複雜轉換（例如 `std::string` 轉為 Python 的 `str`）。你的 C++ 程式碼經過 `pybind11` 包裝並編譯後，會變成一個 `.so` (Linux) 或 `.pyd` (Windows) 檔案，讓 Python 可以直接 `import`。

### 為什麼要使用 pybind11？
- **效能提升**：當 Python 程式碼的某些部分是效能瓶頸時，可以將這些部分用 C++ 實現，然後通過 `pybind11` 綁定回 Python。
- **利用現有 C++ 函式庫**：許多高效能的函式庫都是用 C++ 編寫的。`pybind11` 允許你在 Python 專案中輕鬆地使用這些函式庫，而無需重新實現它們。
- **易於使用**：`pybind11` 提供了簡潔的 API，使得綁定 C++ 程式碼變得相對容易。

## 比較：Boost.Python 與 pybind11

### 血緣關係
- pybind11 的 API 設計幾乎完全模仿了 Boost.Python。

### 依賴性
- **Boost.Python** 需要安裝龐大的 Boost 函式庫，且通常需要**預編譯**二進位文件。
- **pybind11** 是 **Header-only**，不需要 Boost，更輕量。

### 現代化
- Boost.Python 支援較舊的 C++ 標準（甚至包括 C++98）。
- pybind11 則專為 **C++11/14/17/20** 優化，編譯速度通常較快。

**小結**：除非你的專案原本就深度依賴 Boost 框架，或者需要支援極其古老的 C++ 環境，否則在現代開發中，通常建議優先使用 **pybind11**。

## 設定與建置說明

1.  **複製儲存庫** (如果你尚未)：
    ```bash
    git clone [你的儲存庫網址]
    cd pyblind11_example
    ```

2.  **建立並啟用 Python 虛擬環境**：
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate  # macOS/Linux
    # .venv\Scripts\Activate.ps1  # Windows PowerShell
    # .venv\Scripts\activate.bat   # Windows Command Prompt
    ```

3.  **在虛擬環境中安裝 `pybind11`**：
    ```bash
    pip install pybind11
    ```

4.  **安裝 CMake**：
    請確保你的系統已安裝 CMake。
    - 在 macOS 上：
        ```bash
        brew install cmake
        ```
    - 在 Debian/Ubuntu 上：
        ```bash
        sudo apt install cmake
        ```
    - 在 Windows 上：
        ```bash
        # 從 [cmake.org](https://cmake.org/download/) 下載或使用 Chocolatey
        choco install cmake
        ```

5.  **使用 CMake 建置 C++ 模組**：
    ```bash
    # 清理並重建建置目錄
    rm -rf build && mkdir build
    cd build
    # 配置 CMake，明確指定 pybind11 的路徑，並確保使用虛擬環境中的 Python
    cmake .. \
        -DPYBIND11_FINDPYTHON=ON \
        -Dpybind11_DIR=../.venv/lib/python3.10/site-packages/pybind11/share/cmake/pybind11 \
        -DPython_EXECUTABLE=/Users/linchenghao/.pyenv/versions/3.10.13/bin/python3 \
        -DPython_INCLUDE_DIR=/Users/linchenghao/.pyenv/versions/3.10.13/include/python3.10
    # 編譯模組
    cmake --build . --config Release
    cd ..
    ```
    *注意: `-DPYBIND11_FINDPYTHON=ON` 選項有助於 CMake 找到你的 Python 安裝，這對於 `pybind11` 在虛擬環境中正確運行至關重要。我們明確指定了 `pybind11_DIR` 為相對於專案根目錄的路徑。對於 `Python_EXECUTABLE` 和 `Python_INCLUDE_DIR`，我們使用絕對路徑，因為它們指向的是 `pyenv` 管理的 Python 安裝。你可能需要根據你的 `pyenv` 設定或是否使用 `pyenv` 來調整這些路徑。*

### C++ 檔案編譯流程說明
- **預處理與編譯 (Compilation)**：編譯器讀取 C++ 原始碼，根據 `{pybind11_includes}` 和 `{python_include_dir}` 尋找標頭檔，並檢查 C++ 語法。`-fPIC` 確保代碼可被記憶體隨機存取。
- **優化 (Optimization)**：`-O3` 介入，編譯器會優化程式碼以提高執行速度。
- **連結 (Linking)**：`-shared` 告訴編譯器生成一個 **Shared Object (共享物件)**。`$(python3-config --ldflags)` 加入 Python 的函式庫資訊，將 C++ 與 Python 核心引擎連結。`-o classes_example.so` (或 `_example.cpython-310-darwin.so`) 指定最終產出檔案名稱。

## 詳細範例：C++ 物件綁定 (Pet Class)

這裡提供一個 `Pet` 類別的 C++ 實作範例，以及如何使用 `pybind11` 將其綁定到 Python。此範例對應到 `src/example2.cpp` 內容。

### C++ `Pet` 類別定義
```cpp
#include <pybind11/pybind11.h>
#include <string>

namespace py = pybind11;

class Pet {
public:
    Pet(const std::string &name, int age) : name(name), age(age) { }

    void set_name(const std::string &name_) { name = name_; }
    const std::string &get_name() const { return name; }

    void set_age(int age_) { age = age_; }
    int get_age() const { return age; }

    std::string say_hello() const {
        return "Woof! My name is " + name + " and I am " + std::to_string(age) + " years old.";
    }

private:
    std::string name;
    int age;
};
```

### `pybind11` 綁定程式碼
這段程式碼將 C++ 的 `Pet` 類別公開給 Python，包含建構子、方法和屬性。

```cpp
PYBIND11_MODULE(_example2, m) { // 這裡的 `_example2` 是在 Python 中導入時的模組名稱
    m.doc() = "pybind11 類別綁定範例插件";

    py::class_<Pet>(m, "Pet")
        // 綁定建構子，讓 Python 可以用 Pet("name", age) 的方式建立物件
        .def(py::init<const std::string &, int>(), "A Pet class constructor")
        // 綁定一般方法
        .def("set_name", &Pet::set_name, "設定寵物的名字")
        .def("get_name", &Pet::get_name, "取得寵物的名字")
        .def("set_age", &Pet::set_age, "設定寵物的年齡")
        .def("get_age", &Pet::get_age, "取得寵物的年齡")
        .def("say_hello", &Pet::say_hello, "讓寵物打招呼")
        // 綁定讀寫屬性
        .def_property("name", &Pet::get_name, &Pet::set_name, "寵物的名字 (讀寫屬性)")
        // 綁定只讀屬性
        .def_property_readonly("age_readonly", &Pet::get_age, "寵物的年齡 (只讀屬性)");
}
```
- **綁定建構子 (`.def(py::init<...>())`)**：讓 Python 能夠用 `Pet("name", age)` 的方式建立物件。 `<...>` 裡面需填入 C++ 建構子的參數型別。
- **綁定一般方法 (`.def()`)**：語法為 `.def("Python方法名", &類別::C++方法名)`，對應 Python 的 `dog.say_hello()`。
- **綁定屬性 (`.def_property()`)**：語法為 `.def_property("屬性名", &Getter, &Setter)`。讀取時自動執行 Getter，寫入時自動執行 Setter（可在 Setter 中進行 C++ 的邏輯檢查）。

## Python 呼叫範例

這是一個 Python 腳本範例，展示了如何導入並使用上面綁定的 `_example2` 模組中的 `Pet` 類別。

```python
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
```

## 參考資料
- https://bayareanotes.com/pybind-tutorial/
- https://mikethreeacer.medium.com/pybind11-4f538dbbc946