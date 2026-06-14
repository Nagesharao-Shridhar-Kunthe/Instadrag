# InstaDrag

InstaDrag is a full-stack application that combines a machine learning backend with a modern frontend to provide an interactive and efficient drag-and-drop experience.

## Project Structure

The project is divided into two main components:

1. **Backend**: Located in the `backend_instadrag/` directory, it contains the machine learning models, database management, and API server.
2. **Frontend**: Located in the `instadrag-frontend/` directory, it contains the user interface built with modern web technologies.

### Backend

The backend is implemented in Python and includes the following key files:

- `api_server.py`: Handles API requests and responses.
- `app.py`: Main entry point for the backend application.
- `create_model.py`: Contains logic for creating and training machine learning models.
- `db.py`: Manages database connections and queries.
- `init_db.py`: Initializes the database schema.
- `ml_pipeline.py`: Implements the machine learning pipeline.
- `models.py`: Defines the data models used in the application.

### Frontend

The frontend is implemented using modern JavaScript frameworks and includes:

- `index.html`: The main HTML file for the application.
- `src/`: Contains the source code for the frontend application.
- `vite.config.js`: Configuration file for the Vite build tool.
- `package.json`: Lists dependencies and scripts for the frontend.

## Installation

### Backend

1. Navigate to the `backend_instadrag/` directory:
   ```bash
   cd backend_instadrag
   ```
2. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Initialize the database:
   ```bash
   python init_db.py
   ```
4. Start the backend server:
   ```bash
   python app.py
   ```

### Frontend

1. Navigate to the `instadrag-frontend/` directory:
   ```bash
   cd instadrag-frontend
   ```
2. Install the required Node.js dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```

## Usage

1. Start both the backend and frontend servers as described above.
2. Open your browser and navigate to the frontend development server URL (usually `http://localhost:3000`).
3. Interact with the application.

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Commit your changes and push them to your fork.
4. Submit a pull request.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Acknowledgments

- The backend leverages Python for machine learning and database management.
- The frontend is built with modern JavaScript frameworks for a seamless user experience.