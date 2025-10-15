

# 📚 My Learnings: Docker, FastAPI, Pydantic & API Development

## **Overview**

This repository captures my hands-on journey in **Python API development, containerization with Docker, and local development**. It consolidates my understanding of FastAPI, Pydantic, Docker, ports, networking, and API concepts.

---

## **1. API (Application Programming Interface)**

* An API is a **set of rules that allows software applications to communicate**.
* It exposes functionality of an application to other applications or clients, enabling requests and responses.
* APIs define endpoints, perform validation and business logic, and return structured responses like JSON.

---

## **2. FastAPI**

* FastAPI is a **modern Python web framework for building APIs**.
* Key features:

  * Automatic request validation and type checking.
  * Asynchronous programming support for high performance.
  * Auto-generated interactive API documentation.
* In FastAPI, the web server instance is created in Python, which listens for incoming requests and triggers the API logic.

---

## **3. Pydantic**

* Pydantic is a **Python library for data parsing and validation**.
* It ensures that request and response data match expected formats.
* Concepts in Pydantic models:

  * **Model:** Defines the shape of data (request/response).
  * **Field:** Attributes in a model with type validation and default values.
  * **Computed Field:** Properties calculated from other fields internally.

---

## **4. Request Handling in FastAPI**

* **Request Body:** JSON or structured data sent by clients.
* **Path Parameters:** Data embedded directly in the URL path.
* **Query Parameters:** Data sent after `?` in the URL.
* **HTTP Status Codes:** Communicate success or error of an operation (e.g., 200 OK, 201 Created, 404 Not Found).
* **HTTP Exceptions:** Raised to return proper status codes and error messages when requests fail validation or logic conditions.

---

## **5. Local Development and Ports**

* Web applications run on **ports**, which allow multiple services to coexist on the same machine.
* Common local development ports: `5000`, `8000`.
* `0.0.0.0` host in web servers allows listening on **all network interfaces**, enabling access from outside the container or local machine.
* Different ports prevent conflicts when running multiple applications simultaneously.

---

## **6. Docker**

* **Docker** is a platform to **containerize applications**, isolating them from the host system while sharing the kernel.
* Key concepts:

  * **Docker Image:** Blueprint containing the application and all dependencies.
  * **Docker Container:** Running instance of an image.
  * **Dockerfile:** Instructions for building an image.
  * **Docker Engine:** Runs containers on the host machine.
  * **Docker Registry:** Stores and distributes Docker images.
* Containers include their dependencies and environment, which allows applications to run consistently across different systems.
* Port mapping (`-p hostPort:containerPort`) is required to expose containerized applications to the host network.

---

## **7. Combined Understanding**

* A FastAPI app is an API that defines endpoints, handles requests, validates data with Pydantic, and returns structured responses.
* Docker allows running this API in an **isolated container** that contains all dependencies and can be deployed consistently.
* Ports and network settings ensure communication between clients, the container, and other services (like databases).
* By using containers and mapping ports, we can run multiple applications on a single server without conflicts.

---

✅ **Summary:**

* APIs enable communication between software components.
* FastAPI is a Python framework to build high-performance APIs.
* Pydantic validates and structures request/response data.
* Ports define entry points for different services.
* Docker isolates applications with all dependencies, ensuring portability and consistent execution.

 want me to do that?
