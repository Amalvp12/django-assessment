# Django Assessment Project

## Overview
This Django project implements the following features as per the assessment requirements:

1. **User Registration** (`/register/`)  
   - Users can register with `username`, `email`, and `password`.
   - Validations:
     - `username`: at least 5 characters, unique
     - `email`: valid format
     - `password`: at least 8 characters and must contain a number
   - Returns success message and user details (password excluded)  

2. **Get All Users** (`/users/`)  
   - Returns a list of all registered users (excluding passwords).

3. **Expense Summary** (`/expenses/summary/`)  
   - Returns total expenses grouped by category using Django ORM aggregation (`Sum`).

---

## Setup Instructions

1. **Clone the repository:**

```bash
git clone <your-github-repo-url>
