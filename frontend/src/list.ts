export {};

const backendUrl = "http://localhost:8000";
const token = localStorage.getItem("token");

const logoutBtn = document.getElementById("logoutBtn") as HTMLAnchorElement;
const loginLink = document.getElementById("loginLink") as HTMLAnchorElement;
const signupLink = document.getElementById("signupLink") as HTMLAnchorElement;
const createLink = document.getElementById("createLink") as HTMLAnchorElement;

if (token) {
    logoutBtn.style.display = "inline";
    loginLink.style.display = "none";
    signupLink.style.display = "none";
} else {
    logoutBtn.style.display = "none";
    createLink.style.display = "none";
}

logoutBtn.addEventListener("click", () => {
    localStorage.removeItem("token");
    window.location.reload();
});

window.addEventListener("load", async () => {
    const response = await fetch(backendUrl + "/destinations");

    if (!response.ok) {
        document.getElementById("destinationContainer")!.textContent = "Could not load destinations.";
        return;
    }

    const data = await response.json();
    const destinations = data.destinations;
    const container = document.getElementById("destinationContainer")!;

    if (destinations.length === 0) {
        container.textContent = "No destinations yet. Add one!";
        return;
    }

    destinations.forEach((dest: any) => {
        const template = document.getElementById("destinationTemplate") as HTMLTemplateElement;
        const clone = template.content.cloneNode(true) as DocumentFragment;

        (clone.querySelector(".dest-title") as HTMLElement).textContent = dest.title;
        (clone.querySelector(".dest-country") as HTMLElement).textContent = dest.country || "—";
        (clone.querySelector(".dest-location") as HTMLElement).textContent = dest.location || "—";
        (clone.querySelector(".dest-dates") as HTMLElement).textContent = dest.date_from + " - " + dest.date_to;
        (clone.querySelector(".dest-description") as HTMLElement).textContent = dest.description || "";

        const editBtn = clone.querySelector(".dest-edit") as HTMLAnchorElement;
        editBtn.href = "edit.html?id=" + dest.destination_pk;

        const deleteBtn = clone.querySelector(".dest-delete") as HTMLButtonElement;

        if (token) {
            deleteBtn.style.display = "inline";
            deleteBtn.addEventListener("click", async () => {
                if (!confirm("Are you sure you want to delete \"" + dest.title + "\"?")) return;

                const res = await fetch(backendUrl + "/destinations/" + dest.destination_pk, {
                    method: "DELETE",
                    headers: { "Authorization": "Bearer " + token }
                });

                if (res.ok) {
                    deleteBtn.closest(".destination-card")?.remove();
                } else {
                    alert("Could not delete destination.");
                }
            });
        } else {
            deleteBtn.style.display = "none";
        }

        container.appendChild(clone);
    });
});
