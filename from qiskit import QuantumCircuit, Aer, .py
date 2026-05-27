from qiskit import QuantumCircuit, Aer, execute

# Create circuit with 4 qubits and 2 classical bits
qc = QuantumCircuit(4, 2)

# Initialize inputs (set to 1 if needed)
# qc.x(0)  # Set A = 1
# qc.x(1)  # Set B = 1

# XOR logic for SUM
qc.cx(0, 2)
qc.cx(1, 2)

# AND logic for CARRY
qc.ccx(0, 1, 3)

# Measure outputs
qc.measure(2, 0)  # SUM
qc.measure(3, 1)  # CARRY

# Simulate
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1024)
result = job.result()
counts = result.get_counts()

print("Output:", counts)
qc.draw('mpl')