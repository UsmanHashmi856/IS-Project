# Secure Salary Aggregation Using Multi-Party Computation (MPC)

## 1. Project Overview

This project demonstrates **Multi-Party Computation (MPC)** using Shamir Secret Sharing to calculate the combined salary and average of three participants without directly sharing their individual salary values with one another.

The system uses cryptographic techniques to demonstrate how participants can contribute private values to a shared computation.

The project combines a Python cryptographic backend with a Streamlit frontend. Users enter three salaries, execute the protocol, and view the resulting combined salary and average.

### Main Technologies

- **Python** — Main programming language
- **Streamlit** — Interactive frontend
- **Shamir Secret Sharing** — Secret sharing and secure aggregation
- **ECDH** — Shared key exchange
- **ECDSA** — Digital signatures and authentication
- **HKDF-SHA256** — Cryptographic key derivation
- **AES-256-GCM** — Encryption and integrity protection
- **PyCryptodome** — Cryptographic library

---

## 2. Problem Statement

In some situations, multiple participants need to calculate a combined result without revealing their individual private information to one another.

For example, three startup founders may want to calculate their average salary without directly disclosing their individual salaries.

A traditional approach would require collecting all three salaries in one place and calculating the average.

This project demonstrates an alternative approach using Shamir Secret Sharing.

Each participant's salary is divided into cryptographic shares. The protocol processes these shares and reconstructs the combined result rather than directly exchanging the original salary values.

**The objective is to demonstrate secure aggregation while reducing the need to disclose individual inputs during the protocol.**

---

## 3. Project Objectives

The main objectives are:

1. Implement Shamir Secret Sharing.
2. Demonstrate secure aggregation of three private salary values.
3. Implement ECDH key exchange for deriving shared encryption keys.
4. Use ECDSA digital signatures to authenticate exchange keys.
5. Protect exchanged shares using AES-256-GCM.
6. Integrate the cryptographic backend with a Streamlit frontend.
7. Test the cryptographic modules using automated unit tests.

---

## 4. Cryptographic Components

### 4.1 Shamir Secret Sharing

Shamir Secret Sharing is used to divide a secret into multiple shares.

Instead of directly distributing the original salary, the protocol creates shares that can be used to reconstruct the secret when the required threshold is met.

In this project, the shares are used as the basis for secure salary aggregation.

### 4.2 ECDH Key Exchange

Elliptic Curve Diffie-Hellman (ECDH) allows participants to derive a shared secret using their private key and another participant's public key.

The derived secret is passed through HKDF-SHA256 to generate encryption keys.

### 4.3 ECDSA Authentication

Elliptic Curve Digital Signature Algorithm (ECDSA) is used to sign and verify exchange-key information.

This helps detect unauthorized modifications to the signed information.

### 4.4 AES-256-GCM Encryption

AES-256-GCM is used to encrypt and authenticate share packets before they are processed by the receiving participant.

It provides:
- Confidentiality through encryption.
- Integrity protection.
- Authentication of encrypted data.

### 4.5 Session Identification

Each protocol execution uses a session identifier.

The session identifier helps distinguish packets belonging to different executions and is included in the authenticated encryption process.

---

## 5. Complete Project Workflow

The following steps describe the intended protocol execution.

### Step 1: Participant Input

Three participants provide their salary values through the Streamlit interface.

The application validates the inputs.

Requirements:
- Exactly three participants.
- Salaries must be non-negative integers.
- Values must be within the supported numerical range.

### Step 2: Secret Sharing

The backend uses Shamir Secret Sharing to split the salary values into shares.

The original salary values are represented through these shares rather than being directly exchanged as ordinary values.

### Step 3: Key Exchange

The participants generate their ECDH key pairs.

ECDH is used to derive shared encryption keys, while HKDF-SHA256 derives the keys used by the secure communication process.

### Step 4: Authentication

ECDSA signatures are used to verify exchange-key information.

This helps ensure that the exchange information has not been modified.

### Step 5: Encrypted Share Exchange

The generated shares are protected using AES-256-GCM.

The encrypted packets include session information, which is also incorporated into the authenticated data.

### Step 6: Secure Aggregation

The protocol combines the received shares.

The purpose is to calculate the aggregate without first reconstructing every participant's original salary.

### Step 7: Reconstruction

The aggregate shares are reconstructed to obtain the combined salary.

The average is calculated by dividing the combined salary by three.

### Step 8: Display Results

The backend returns:

- Combined salary
- Average salary

The Streamlit frontend displays these results to the user.

---

## 6. Project Structure

The main backend files are:

| File | Description |
|---|---|
| `mpc.py` | Implements Shamir Secret Sharing and secure aggregation |
| `key_exchange.py` | Implements ECDH key exchange and shared-key derivation |
| `authentication.py` | Implements ECDSA signatures and exchange-key verification |
| `secure_channel.py` | Implements AES-256-GCM encryption and decryption of shares |
| `protocol.py` | Integrates the cryptographic modules into the complete protocol |
| `app.py` | Streamlit frontend |
| `requirements.txt` | Python dependencies |

Automated test files:

| File | Tests |
|---|---|
| `test_mpc.py` | Secret sharing and aggregation |
| `test_key_exchange.py` | Key exchange and key derivation |
| `test_authentication.py` | Signature creation and verification |
| `test_secure_channel.py` | Encryption, decryption, and packet validation |
| `test_protocol.py` | Complete protocol execution and validation |

The `.streamlit/config.toml` file contains the Streamlit theme configuration.

---

## 7. Installation and Setup

### Requirements

- Python 3.11 or newer
- pip
- Streamlit
- PyCryptodome

### Step 1: Open the Project Directory

Open Command Prompt or a terminal and navigate to the project directory.

```bash
cd "C:\codes\IS Project"
```

### Step 2: Install Dependencies

Run:

```bash
python -m pip install -r requirements.txt
```

### Step 3: Verify the Cryptographic Backend

Run the following command:

```bash
python -c "from protocol import run_local_demo; print(run_local_demo([100000, 150000, 200000]))"
```

Expected output:

```text
(450000, 150000.0)
```

This verifies that the backend can execute a complete example calculation.

---

## 8. Running the Application

Start the Streamlit frontend using:

```bash
python -m streamlit run app.py
```

Streamlit will start the local application and provide a browser address.

Open the address displayed in the terminal to use the application.

### Using the Application

1. Enter a salary for each of the three participants.
2. Ensure all values are non-negative whole numbers.
3. Submit the calculation.
4. The frontend calls the cryptographic backend.
5. The protocol executes.
6. The combined salary and average are displayed.

The frontend does not implement the cryptographic operations itself. It imports and calls the backend function.

---

## 9. Frontend and Backend Integration

The Streamlit frontend uses one main backend function:

```python
from protocol import run_local_demo
```

The three salary values are passed to the function:

```python
salaries = [
    salary1,
    salary2,
    salary3
]

total, average = run_local_demo(salaries)
```

The returned values are displayed using Streamlit:

```python
st.success("Calculation completed successfully!")

st.metric("Combined Salary", f"{total:,}")
st.metric("Average Salary", f"{average:,.2f}")
```

The backend handles the cryptographic workflow internally.

The frontend is responsible for collecting inputs, validating them, calling the backend, and displaying the results.

### Input Requirements

- Exactly three salary values must be supplied.
- Values must be non-negative integers.
- Floating-point values and strings are not accepted.
- Values must remain within the numerical limits supported by the backend.
- Invalid input should be rejected before calculation.

---

## 10. Automated Testing

The project includes automated unit tests for the individual cryptographic components and the complete protocol.

To run all tests, execute:

```bash
python -m unittest discover -v
```

The current implementation has successfully passed **25 automated tests**.

The tests cover:
- Shamir Secret Sharing.
- Key exchange.
- Key derivation.
- Digital signature verification.
- Encrypted share exchange.
- Invalid or modified packets.
- Protocol execution.
- Invalid participant and input handling.

### Example Backend Test

Run:

```bash
python -c "from protocol import run_local_demo; print(run_local_demo([100000, 150000, 200000]))"
```

Expected output:

```text
(450000, 150000.0)
```

---

## 11. Security Features

The project demonstrates several security mechanisms:

| Mechanism | Purpose |
|---|---|
| Shamir Secret Sharing | Represents private values using shares |
| ECDH | Derives shared secrets |
| HKDF-SHA256 | Derives cryptographic keys |
| ECDSA | Verifies signed exchange information |
| AES-256-GCM | Encrypts and authenticates share packets |
| Session ID | Helps distinguish protocol executions |

Together, these components demonstrate how cryptographic techniques can be combined in an MPC-based aggregation workflow.

---

## 12. Limitations

The current implementation is a **local simulation**.

All three participants are simulated within a single Python process through the `run_local_demo()` function.

This means:

- The project does not currently use three independently operated machines.
- Actual network communication between participants is not implemented.
- The local process has access to all three salary inputs.
- Participant identity and key trust are not established through an independent real-world identity infrastructure.
- Session tracking is part of the local execution and is not a persistent distributed replay-prevention system.

Therefore, this implementation demonstrates the cryptographic workflow but should not be considered a complete production-ready distributed MPC deployment.

A real distributed implementation would require independent participant processes, network communication, trusted identity management, and additional operational security controls.

---

## 13. Future Improvements

Possible future improvements include:

1. Implement communication between independently operated participants.
2. Deploy participants on separate machines or servers.
3. Introduce a stronger participant identity and key-management system.
4. Implement persistent session and replay protection.
5. Add further security evaluation and attack demonstrations.
6. Improve the frontend with additional protocol monitoring and reporting.

---

## 14. Conclusion

This project demonstrates how Multi-Party Computation can be used to perform secure aggregation of private salary values.

By combining Shamir Secret Sharing, ECDH, ECDSA, HKDF-SHA256, and AES-256-GCM, the system illustrates how private inputs can be processed through a cryptographic protocol to obtain a combined result.

The Streamlit interface provides an interactive way to demonstrate the process, while the Python backend handles the cryptographic operations.

The current implementation provides a local demonstration of the protocol and establishes a foundation for a future distributed implementation.
