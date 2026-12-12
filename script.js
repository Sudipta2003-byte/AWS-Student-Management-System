
const API_URL = "http://127.0.0.1:8000";

const form = document.getElementById("studentForm");
const message = document.getElementById("message");
const table = document.getElementById("studentTable");

// ADD NEW STUDENT
form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const student = {
        student_id: document.getElementById("student_id").value.trim(),
        name: document.getElementById("name").value.trim(),
        course: document.getElementById("course").value.trim()
    };

    try {
        message.textContent = "Adding student...";
        
        const response = await fetch(`${API_URL}/students`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(student)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                typeof result.detail === "string"
                    ? result.detail
                    : "Unable to add student"
            );
        }

        message.textContent = "Student added successfully!";
        message.style.color = "green";

        form.reset();

        await loadStudents();

    } catch (error) {
        message.textContent = error.message;
        message.style.color = "red";
    }
});


// LOAD STUDENT RECORDS
async function loadStudents() {
    try {
        const response = await fetch(`${API_URL}/students`);

        if (!response.ok) {
            throw new Error("Unable to load students");
        }

        const data = await response.json();
        const students = data.students;

        table.innerHTML = "";

        if (!students || students.length === 0) {
            table.innerHTML = `
                <tr>
                    <td colspan="3">No student records found.</td>
                </tr>
            `;
            return;
        }

        students.forEach(student => {
            const row = document.createElement("tr");

            [student[0], student[1], student[2]].forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            });

            table.appendChild(row);
        });

    } catch (error) {
        message.textContent = error.message;
        message.style.color = "red";
    }
}


// LOAD RECORDS WHEN WEBSITE OPENS
loadStudents();
