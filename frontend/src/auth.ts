export {};

const backendUrl = "http://localhost:8000";

function addError(msg: string): void {
    const li = document.createElement("li");
    li.textContent = msg;
    document.getElementById("errors")?.appendChild(li);
}

const loginForm = document.getElementById("loginForm");
if (loginForm) {
    loginForm.addEventListener("submit", async (e: Event) => {
        e.preventDefault();
        document.getElementById("errors")!.innerHTML = "";

        const username = (document.getElementById("username") as HTMLInputElement).value.trim();
        const password = (document.getElementById("password") as HTMLInputElement).value.trim();

        if (!username) { addError("Username is required"); return; }
        if (!password) { addError("Password is required"); return; }

        const formData = new URLSearchParams();
        formData.append("username", username);
        formData.append("password", password);

        const response = await fetch(backendUrl + "/login", { method: "POST", body: formData });

        if (response.ok) {
            const data = await response.json();
            localStorage.setItem("token", data.token);
            window.location.href = "index.html";
        } else {
            const msg = await response.text();
            addError(msg);
        }
    });
}

const signupForm = document.getElementById("signupForm");
if (signupForm) {
    signupForm.addEventListener("submit", async (e: Event) => {
        e.preventDefault();
        document.getElementById("errors")!.innerHTML = "";

        const username = (document.getElementById("username") as HTMLInputElement).value.trim();
        const password = (document.getElementById("password") as HTMLInputElement).value.trim();

        if (username.length < 3) { addError("Username must be at least 3 characters"); return; }
        if (password.length < 6) { addError("Password must be at least 6 characters"); return; }

        const formData = new URLSearchParams();
        formData.append("username", username);
        formData.append("password", password);

        const response = await fetch(backendUrl + "/signup", { method: "POST", body: formData });

        if (response.ok) {
            window.location.href = "login.html";
        } else {
            const msg = await response.text();
            addError(msg);
        }
    });
}
