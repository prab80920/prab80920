import tkinter as tk
from tkinter import ttk, messagebox
import json, os

DATA_FILE = "pathlab_data.json"

# Initialize storage
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump({"patients": [], "tests": []}, f)


def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


class PathlabApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("life cell pathology")
        self.geometry("1920x1080")

        # Notebook = Tab control
        notebook = ttk.Notebook(self)
        notebook.pack(expand=True, fill="both")

        # Pages
        self.patient_page = PatientPage(notebook)
        self.test_page = TestPage(notebook)
        self.assign_page = AssignPage(notebook)
        self.bill_page = BillPage(notebook)

        notebook.add(self.patient_page, text="Patients")
        notebook.add(self.test_page, text="Tests")
        notebook.add(self.assign_page, text="Assign Test")
        notebook.add(self.bill_page, text="Billing")


# ---------------- Patients Page ----------------
class PatientPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        tk.Label(self, text="Patient Name:").grid(row=0, column=0, padx=5, pady=5)
        self.name = tk.Entry(self)
        self.name.grid(row=0, column=1)

        tk.Label(self, text="Age:").grid(row=1, column=0, padx=5, pady=5)
        self.age = tk.Entry(self)
        self.age.grid(row=1, column=1)

        tk.Label(self, text="Gender:").grid(row=2, column=0, padx=5, pady=5)
        self.gender = tk.Entry(self)
        self.gender.grid(row=2, column=1)

        tk.Label(self, text="Contact:").grid(row=3, column=0, padx=5, pady=5)
        self.contact = tk.Entry(self)
        self.contact.grid(row=3, column=1)

        tk.Button(self, text="Add Patient", command=self.add_patient).grid(row=4, column=0, pady=10)
        tk.Button(self, text="Delete Selected", command=self.delete_patient).grid(row=4, column=1, pady=10)

        # Patient List
        self.tree = ttk.Treeview(self, columns=("ID", "Name", "Age", "Gender", "Contact"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.grid(row=5, column=0, columnspan=2, pady=10, sticky="nsew")

        self.refresh()

    def add_patient(self):
        data = load_data()
        patient_id = len(data["patients"]) + 1
        patient = {
            "id": patient_id,
            "name": self.name.get(),
            "age": self.age.get(),
            "gender": self.gender.get(),
            "contact": self.contact.get(),
            "tests": []
        }
        data["patients"].append(patient)
        save_data(data)
        messagebox.showinfo("Success", "Patient Added Successfully!")
        self.refresh()

    def delete_patient(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "No patient selected")
            return

        patient_id = self.tree.item(selected[0])["values"][0]

        data = load_data()
        data["patients"] = [p for p in data["patients"] if p["id"] != patient_id]

        # reassign IDs
        for i, p in enumerate(data["patients"], start=1):
            p["id"] = i

        save_data(data)
        messagebox.showinfo("Success", "Patient Deleted Successfully!")
        self.refresh()

    def refresh(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        data = load_data()
        for p in data["patients"]:
            self.tree.insert("", "end", values=(p["id"], p["name"], p["age"], p["gender"], p["contact"]))


# ---------------- Tests Page ----------------
class TestPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        tk.Label(self, text="Test Name:").grid(row=0, column=0, padx=5, pady=5)
        self.name = tk.Entry(self)
        self.name.grid(row=0, column=1)

        tk.Label(self, text="Price:").grid(row=1, column=0, padx=5, pady=5)
        self.price = tk.Entry(self)
        self.price.grid(row=1, column=1)

        tk.Button(self, text="Add Test", command=self.add_test).grid(row=2, column=0, pady=10)
        tk.Button(self, text="Delete Selected", command=self.delete_test).grid(row=2, column=1, pady=10)

        # Test List
        self.tree = ttk.Treeview(self, columns=("ID", "Name", "Price"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.grid(row=3, column=0, columnspan=2, pady=10, sticky="nsew")

        self.refresh()

    def add_test(self):
        data = load_data()
        test_id = len(data["tests"]) + 1
        test = {"id": test_id, "name": self.name.get(), "price": float(self.price.get())}
        data["tests"].append(test)
        save_data(data)
        messagebox.showinfo("Success", "Test Added Successfully!")
        self.refresh()

    def delete_test(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "No test selected")
            return

        test_id = self.tree.item(selected[0])["values"][0]

        data = load_data()
        data["tests"] = [t for t in data["tests"] if t["id"] != test_id]

        # reassign IDs
        for i, t in enumerate(data["tests"], start=1):
            t["id"] = i

        save_data(data)
        messagebox.showinfo("Success", "Test Deleted Successfully!")
        self.refresh()

    def refresh(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        data = load_data()
        for t in data["tests"]:
            self.tree.insert("", "end", values=(t["id"], t["name"], t["price"]))

# ---------------- Assign Test Page ----------------
class AssignPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        tk.Label(self, text="Select Patient ID:").grid(row=0, column=0, padx=5, pady=5)
        self.patient_id = tk.Entry(self)
        self.patient_id.grid(row=0, column=1)

        tk.Label(self, text="Select Test ID:").grid(row=1, column=0, padx=5, pady=5)
        self.test_id = tk.Entry(self)
        self.test_id.grid(row=1, column=1)

        tk.Button(self, text="Assign Test", command=self.assign_test).grid(row=2, column=0, columnspan=2, pady=10)

    def assign_test(self):
        data = load_data()
        pid = int(self.patient_id.get())
        tid = int(self.test_id.get())

        patient = next((p for p in data["patients"] if p["id"] == pid), None)
        test = next((t for t in data["tests"] if t["id"] == tid), None)

        if patient and test:
            patient["tests"].append(test)
            save_data(data)
            messagebox.showinfo("Success", f"Test '{test['name']}' assigned to {patient['name']}")
        else:
            messagebox.showerror("Error", "Invalid Patient ID or Test ID")


# ---------------- Billing Page ----------------
class BillPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        tk.Label(self, text="Enter Patient ID:").grid(row=0, column=0, padx=5, pady=5)
        self.patient_id = tk.Entry(self)
        self.patient_id.grid(row=0, column=1)

        tk.Button(self, text="Generate Bill", command=self.generate_bill).grid(row=1, column=0, columnspan=2, pady=10)

        self.text = tk.Text(self, width=60, height=20)
        self.text.grid(row=2, column=0, columnspan=2, pady=10)

    def generate_bill(self):
        data = load_data()
        pid = int(self.patient_id.get())
        patient = next((p for p in data["patients"] if p["id"] == pid), None)

        if not patient:
            messagebox.showerror("Error", "Patient not found")
            return

        self.text.delete("1.0", tk.END)
        self.text.insert(tk.END, f"--- Bill for {patient['name']} ---\n")
        total = 0
        for test in patient["tests"]:
            self.text.insert(tk.END, f"{test['name']} - ₹{test['price']}\n")
            total += test["price"]
        self.text.insert(tk.END, f"\nTotal Amount: ₹{total}\n")
# ---------------- Run App ----------------
if __name__ == "__main__":
    app = PathlabApp()
    app.mainloop()
