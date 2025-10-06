import os

# Define only inner structure (without main job_portal folder)
structure = {
    "backend": {
        "app": {
            "utils": {
                "email_service.py": "",
                "jwt_helper.py": "",
                "validators.py": "",
                "notifications.py": ""
            },
            "routes": {
                "auth_routes.py": "",
                "user_routes.py": "",
                "employer_routes.py": "",
                "admin_routes.py": "",
                "job_routes.py": "",
                "notification_routes.py": ""
            },
            "templates": {},
            "static": {},
            "database": {
                "db_init.py": "",
                "seed_data.py": "",
                "migrations": {}
            },
            "__init__.py": "",
            "config.py": "",
            "models.py": ""
        },
        "requirements.txt": "",
        "run.py": ""
    },
    "frontend": {
        "public": {},
        "src": {
            "api": {
                "authAPI.js": "",
                "jobAPI.js": "",
                "employerAPI.js": "",
                "adminAPI.js": ""
            },
            "components": {
                "Navbar.jsx": "",
                "Footer.jsx": "",
                "JobCard.jsx": "",
                "SearchBar.jsx": "",
                "NotificationBell.jsx": ""
            },
            "pages": {
                "Home.jsx": "",
                "Login.jsx": "",
                "Register.jsx": "",
                "Dashboard.jsx": "",
                "JobDetails.jsx": "",
                "EmployerDashboard.jsx": "",
                "PostJob.jsx": "",
                "AdminPanel.jsx": "",
                "Profile.jsx": ""
            },
            "context": {
                "AuthContext.js": "",
                "ThemeContext.js": "",
                "NotificationContext.js": ""
            },
            "hooks": {
                "useAuth.js": "",
                "useTheme.js": "",
                "useNotifications.js": ""
            },
            "styles": {
                "index.css": "",
                "dark-mode.css": "",
                "light-mode.css": ""
            },
            "App.jsx": "",
            "main.jsx": ""
        },
        "package.json": "",
        "tailwind.config.js": ""
    },
    ".env": "",
    "README.md": "",
    "docker-compose.yml": ""
}


def create_structure(base_path, structure):
    """
    Recursively creates folders and files based on the given dictionary structure.
    """
    for name, content in structure.items():
        path = os.path.join(base_path, name)
        if isinstance(content, dict):
            os.makedirs(path, exist_ok=True)
            create_structure(path, content)
        else:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)


if __name__ == "__main__":
    base_dir = os.getcwd()  # current directory (your cloned repo)
    create_structure(base_dir, structure)
    print("\n✅ Project structure created successfully in current repo root!")
