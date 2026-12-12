const navbar = document.querySelector(".navbar");

window.addEventListener("scroll", () => {

    if (window.scrollY > 40) {
        navbar.classList.add("scrolled");
    } else {
        navbar.classList.remove("scrolled");
    }

});


const authModal = document.getElementById("authModal");

const loginBtn = document.getElementById("openLoginModal");
const registerBtn = document.getElementById("openRegisterModal");

const overlay = document.querySelector(".auth-overlay");

const loginSection = document.querySelector(".auth-login");
const registerSection = document.querySelector(".auth-register");

const showRegister = document.getElementById("showRegister");
const showLogin = document.getElementById("showLogin");


// ===== Open Login =====

if (loginBtn) {

    loginBtn.addEventListener("click", () => {

        authModal.classList.add("active");

        loginSection.style.display = "block";
        registerSection.style.display = "none";

    });

}


// ===== Open Register =====

if (registerBtn) {

    registerBtn.addEventListener("click", () => {

        authModal.classList.add("active");

        loginSection.style.display = "none";
        registerSection.style.display = "block";

    });

}


// ===== Close Modal =====

if (overlay) {

    overlay.addEventListener("click", () => {

        authModal.classList.remove("active");

        // يرجع يبدأ من Login
        loginSection.style.display = "block";
        registerSection.style.display = "none";

    });

}


// ===== Switch To Register =====

if (showRegister) {

    showRegister.addEventListener("click", function (e) {

        e.preventDefault();

        loginSection.style.display = "none";
        registerSection.style.display = "block";

    });

}


// ===== Switch To Login =====

if (showLogin) {

    showLogin.addEventListener("click", function (e) {

        e.preventDefault();

        registerSection.style.display = "none";
        loginSection.style.display = "block";

    });

}