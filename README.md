# Reality Gap Simulator

A Python-based decision intelligence system that simulates the gap between human expectations and realistic outcomes using heuristic risk modeling and explainable reasoning.

---

## 📌 Project Overview

People often underestimate time, effort, and risk while planning goals such as learning new skills, completing projects, preparing for exams, or building habits.  
The **Reality Gap Simulator** addresses this real-world problem by modeling **best-case, realistic, and worst-case outcomes**, highlighting the gap between expectation and reality.

Instead of prediction or machine learning, the system uses **rule-based, explainable logic** to help users make more realistic and informed decisions.

---

## 🎯 Key Objectives

- Simulate expectation vs reality gaps  
- Identify planning risks early  
- Provide explainable reasoning behind delays  
- Encourage realistic and achievable goal planning  

---

## ⚙️ Features

- Best, realistic, and worst-case time simulations  
- Reality Gap classification (Low / Medium / High)  
- Risk scoring system (0–100)  
- Human-readable explanations  
- Actionable suggestions to reduce risk  
- Clean command-line interface (CLI)  

---

## 🧠 How It Works

1. User enters goal details and expectations  
2. The system evaluates behavioral factors such as difficulty, effort, consistency, and distractions  
3. Heuristic risk modeling is applied  
4. Multiple outcome scenarios are simulated  
5. Explanations and improvement suggestions are generated  

---

## 🧪 Sample Test Case

**Input Scenario:**
- Goal: Learning
- Expected Duration: 14 days
- Difficulty: High
- Effort: Medium
- Consistency: Low
- Distractions: High

**Output Summary:**
- Best Case: 18 days  
- Realistic Case: 35 days  
- Worst Case: 60 days  
- Reality Gap: High  
- Risk Level: High  

---

## 🧩 Project Structure
reality-gap-simulator/
│
├── main.py # CLI interface
├── simulator.py # Core simulation logic
├── risk_model.py # Risk scoring system
├── explanations.py # Explainable reasoning engine

---

## 🛠️ Technologies Used

- Python (standard library only)

---

## 🚀 How to Run

Make sure Python is installed, then run:

```bash
python main.py
Note: This is a Python CLI application, not a web or Live Server project.

⚠️ Limitations

Rule-based logic (no machine learning)

Simplified assumptions

Not a predictive or advisory system

🔮 Future Enhancements

Counterfactual “What-if” analysis mode

Scenario presets

Report export (JSON / text)

Visualization support

🎓 Disclaimer

This project is intended for educational and demonstration purposes only.
It does not provide professional advice or guaranteed outcomes.

📄 License

Open-source and free to use for learning and academic purposes.
