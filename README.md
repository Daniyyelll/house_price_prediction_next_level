# End-to-End House Price Prediction System

The project is focused on building an end-to-end machine learning pipeline for a house price prediction system.

The pipeline is developed using ZenML, a MLOps framework that helps in managing machine learning workflows, and MLflow, which is used for experiment tracking and model deployment.

The primary goal is to predict house prices based on various features of the properties, such as the size, location, and condition.

## Walkthrough

## Step 1 - Creating data ingestors

Before diving into the data, the first end in the pipeline is reading the data through a robust, maintainable, and scalable mechanism.

In the `data_ingestors.py`, I implemented the following for a seamless data reading:

- **Strategy Pattern**: Utilizes an Abstract Base Class `DataIngestor` to define a consistent interface. This ensures that any new file format implementation follows a predictable structure.

- **Factory Pattern (Registry-Based)**: Implements `DataIngestorFactory` using a class-level dictionary. This design adheres to the Open/Closed Principle, allowing developers to register new ingestors without altering the internal logic of the factory method.

- **In-Memory Stream Processing**: The ZipIngestor uses zip_ref.open() to stream data directly into Pandas. This eliminates the need for temporary folders, reduces disk I/O overhead, and prevents file system clutter.

- **Concurrency Ready**: By avoiding hardcoded extraction directories, the code is thread-safe and prevents race conditions in environments where multiple files are processed simultaneously.

- **Structured Logging**

After preparing the ingestors, we are now ready to move on to the next step.
