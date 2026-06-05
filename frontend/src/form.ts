export {};

const backendUrl = "http://localhost:8000";
const token = localStorage.getItem("token");

if (!token) {
    window.location.href = "login.html";
}

const params = new URLSearchParams(window.location.search);
const destinationId = params.get("id");
const isEdit = !!destinationId;

function addError(msg: string): void {
    const li = document.createElement("li");
    li.textContent = msg;
    document.getElementById("errors")?.appendChild(li);
}

if (isEdit) {
    window.addEventListener("load", async () => {
        const response = await fetch(backendUrl + "/destinations/" + destinationId);

        if (!response.ok) {
            alert("Could not load destination.");
            window.location.href = "index.html";
            return;
        }

        const dest = await response.json();
        (document.getElementById("title") as HTMLInputElement).value = dest.title;
        (document.getElementById("date_from") as HTMLInputElement).value = dest.date_from;
        (document.getElementById("date_to") as HTMLInputElement).value = dest.date_to;
        (document.getElementById("description") as HTMLTextAreaElement).value = dest.description || "";
        (document.getElementById("location") as HTMLInputElement).value = dest.location || "";
        (document.getElementById("country") as HTMLInputElement).value = dest.country || "";
    });
}

document.getElementById("destinationForm")?.addEventListener("submit", async (e: Event) => {
    e.preventDefault();
    document.getElementById("errors")!.innerHTML = "";

    const title = (document.getElementById("title") as HTMLInputElement).value.trim();
    const date_from = (document.getElementById("date_from") as HTMLInputElement).value;
    const date_to = (document.getElementById("date_to") as HTMLInputElement).value;
    const description = (document.getElementById("description") as HTMLTextAreaElement).value.trim();
    const location = (document.getElementById("location") as HTMLInputElement).value.trim();
    const country = (document.getElementById("country") as HTMLInputElement).value.trim();

    let valid = true;
    if (!title) { addError("Title is required"); valid = false; }
    if (!date_from) { addError("Start date is required"); valid = false; }
    if (!date_to) { addError("End date is required"); valid = false; }
    if (date_from && date_to && date_from > date_to) { addError("End date must be after start date"); valid = false; }
    if (!valid) return;

    const formData = new URLSearchParams();
    formData.append("title", title);
    formData.append("date_from", date_from);
    formData.append("date_to", date_to);
    formData.append("description", description);
    formData.append("location", location);
    formData.append("country", country);

    const url = isEdit ? backendUrl + "/destinations/" + destinationId : backendUrl + "/destinations";
    const method = isEdit ? "PUT" : "POST";

    const response = await fetch(url, {
        method: method,
        headers: { "Authorization": "Bearer " + token },
        body: formData
    });

    if (response.ok) {
        window.location.href = "index.html";
    } else {
        const msg = await response.text();
        addError(msg);
    }
});
