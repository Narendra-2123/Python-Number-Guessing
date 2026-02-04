# Logic-Based Number Guessing Game 🎲

A Python-based command-line interface (CLI) game that tests logical thinking and binary search intuition. The program generates a random target number (1-100), and the user must guess it using real-time feedback hints.

## 🚀 Key Features (Technical Skills)
This project demonstrates core programming concepts essential for backend logic:

* **Exception Handling (`try-except`):**
    * Prevents the program from crashing if the user enters text (e.g., "hello") instead of a number.
    * Ensures a smooth user experience by catching `ValueError`.

* **Input Validation:**
    * Implements boundary checks to reject numbers outside the logic range (e.g., `< 1` or `> 100`).
    * Guarantees data integrity before processing the business logic.

* **Randomization Logic:**
    * Utilizes the `random` module to generate unpredictable scenarios for every session.

* **Control Flow:**
    * Uses infinite `while` loops for continuous gameplay until the success condition is met.
    * Implements `if-elif-else` ladders to provide precise directional hints ("Too High" vs "Too Low").

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Modules:** `random`

## 💻 How to Run
1.  Ensure Python is installed on your system.
2.  Clone this repository:
    ```bash
    git clone [https://github.com/Narendra-2123/Python-Number-Guessing.git](https://github.com/Narendra-2123/Python-Number-Guessing.git)
    ```
3.  Navigate to the directory and run the script:
    ```bash
    python GuessGame.py
    ```

## 📸 Example Output
```text
Guess the number (1-100)!
Your guess: 50
Too high!

Your guess: 25
Too low!

Your guess: hello
Please enter a valid number, not text!  <-- (Exception Handling in action)

Your guess: 30
You won!
