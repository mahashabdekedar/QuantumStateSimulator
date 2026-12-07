import random

import numpy as np


class statevector:

    def __init__(self, numQubits: int = 1):
        if numQubits > 5:
            raise ValueError('Too many qubits!')
        self.numQubits = numQubits
        self.state = np.full((2,) * numQubits, 1 / (2**(numQubits / 2)), dtype=np.cdouble)
        self.rng = np.random.default_rng(42)

    def is_valid(self) -> bool:
        return np.isclose(np.linalg.norm(self.state), 1)

    def make_superposition(self) -> None:
        self.state = np.full((2,) * self.numQubits, 1 / (2**(self.numQubits / 2)), dtype=np.cdouble)

    def is_pure(self) -> bool:
        return np.isclose(np.linalg.trace(np.linalg.matrix_power(self.density_matrix(), 2)), 1)

    def density_matrix(self):
        flat = self.state.flatten()
        return np.outer(flat, flat.conj())

    def measure(self, qubit: int = 0) -> int:
        # Pick a cutoff
        r = self.rng.random()

        # Get probability of each outcome
        prob_zero = np.sum(np.abs(self.state[(slice(None),) * qubit + (0,)]) ** 2)


        if r < prob_zero:
            # We measure zero

            # Renormalize

            # Zero out all states which have a 1 in this qubit
            self.state[(slice(None),) * qubit  + (1,)] = 0

            # Renormalize remaining amplitudes: divide by sqrt(p_zero)
            self.state[(slice(None),) * qubit + (0,)] /= np.sqrt(prob_zero)

            # Return the measurement
            return 0
        else:
            # We measure one
            # Renormalize

            # Zero out all states which have a 0 in this qubit
            self.state[(slice(None),) * qubit  + (0,)] = 0

            # Renormalize remaining amplitudes: divide by sqrt(p_one)
            prob_one = np.sum(np.abs(self.state[(slice(None),) * qubit + (1,)]) ** 2)

            self.state[(slice(None),) * qubit + (1,)] /= np.sqrt(prob_one)

            return 1



    def singleQubitGate(self, gate_mat:np.ndarray, target_qubit = 0):
        if not gate_mat.shape == (2, 2):
            raise ValueError("Single Qubit Gate must be 2x2")

        if not np.allclose(gate_mat.T.conj() @ gate_mat, np.identity(2)):
            raise ValueError("Nonunitary gate passed")

        #This gate is now valid, next we actually compute its effect
        s0 = self.state[(slice(None),)*target_qubit + (0,) + (slice(None),)*(self.numQubits - target_qubit - 1)]
        s1 = self.state[(slice(None),)*target_qubit + (1,) + (slice(None),)*(self.numQubits - target_qubit - 1)]

        self.state[(slice(None),)*target_qubit + (0,) + (slice(None),)*(self.numQubits - target_qubit - 1)] = gate_mat[(0,0)] * s0 + gate_mat[(0,1)] * s1
        self.state[(slice(None),)*target_qubit + (1,) + (slice(None),)*(self.numQubits - target_qubit - 1)] = gate_mat[(1,0)] * s0 + gate_mat[(1,1)] * s1

        #done?

    def __eq__(self, other):
        if(not isinstance(other, statevector)):
            raise ValueError

        if(self.numQubits != other.numQubits):
            return False

        return np.array_equal(self.state, other.state)
