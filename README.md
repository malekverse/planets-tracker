# planets-tracker

## Setting Up Your Python Environment for Astronomical Observations

This guide will walk you through setting up a Python virtual environment, installing the required libraries, and running a script to calculate the altitude and azimuth of a planet based on your location.

## 1. Set up a Virtual Environment

A virtual environment isolates your project’s dependencies from the system's global Python environment. Here's how to create and activate one:

### Create a Virtual Environment

1. Open your terminal or command prompt.
2. Navigate to your project directory or create a new directory for your project:

    ```bash
    mkdir my_project
    cd my_project
    ```

3. Run the following command to create a virtual environment in the `myenv` folder:

    ```bash
    python -m venv myenv
    ```

4. Once the virtual environment is created, you will have a `myenv` directory that contains a clean Python environment.

### Activate the Virtual Environment

- **On Windows:**

    ```bash
    myenv\Scripts\activate
    ```

- **On macOS/Linux:**

    ```bash
    source myenv/bin/activate
    ```

Once the virtual environment is active, you should see `(myenv)` at the beginning of your command prompt.

## 2. Install Required Libraries

You will need to install the following Python libraries:

- `skyfield` for astronomy-related calculations.
- `astropy` for handling time, coordinates, and units.

Run the following command to install these libraries:

```bash
pip install skyfield astropy
```

This will install the necessary libraries and their dependencies in your virtual environment.
