# Cyber Security Base 2026 Project
This repo contains a simple web application made with Django for Cyber Security Base 2026 course. Users can upload, view search ,and delete photos of their cats.

The application contains 5 different security vulnerabilities along with their proposed fixes.

## Installation instructions

### Requirements

- Python 3.13 or later
- UV (You can install UV from [here](https://docs.astral.sh/uv/getting-started/installation/))

## 1. Clone the repository
  
```bash
git clone https://github.com/Roope2003/Cyber-Security-Base-2026.git
cd Cyber-Security-Base-2026
```
### 2. Install dependencies

```bash
uv sync
```

### 3. Set up the database

```bash
uv run python manage.py migrate
```

### 4. Create an admin account

```bash
uv run python manage.py createsuperuser
```

Follow the instructions in the terminal to create the account.

### 5. Start the server

```bash
uv run python manage.py runserver
```

The application should now  be available at http://127.0.0.1:8000/.

### 6. Optional

in
http://127.0.0.1:8000/admin/
you can create additional accounts.
This can be helpful in testing some of the vulnerabilities



## Usage

1. Open http://127.0.0.1:8000/login/ and log in using your account.
2. Upload a cat photo by providing a title, an image and a deletion password.
3. View your uploaded photos on the home page.
4. Use the search bar to search for photos by their title.
5. Delete photos by entering their deletion password.
