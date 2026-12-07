import numpy as np

from src.statevector import statevector
import pytest

def test_collapse():
    sv = statevector(2)
    a = sv.measure()
    for i in range(100):
        assert a == sv.measure()

def test_statecreation():
    sv = statevector(2)
    assert sv.is_valid()
    assert sv.is_pure()

def test_randomness():
    sv = statevector()
    count_one = 0
    for i in range(1000):
        sv.make_superposition()
        if(sv.measure() == 1):
            count_one += 1

    assert count_one > 400 and count_one < 600

def test_eq():
    sv1 = statevector()
    sv2 = statevector()
    assert sv1 == sv2
    sv2.make_superposition()
    assert sv1 == sv2
    sv1.measure()
    assert sv1 != sv2

def test_single_qubit_gate():
    sv1 = statevector()
    sv2 = statevector()
    # Applying an X gate should do nothing
    sv2.singleQubitGate(np.array([[0, 1], [1, 0]]))
    assert sv1 == sv2

    # Applying an Identity should do nothing
    sv2.singleQubitGate(np.array([[1, 0], [0, 1]]))
    assert sv1 == sv2

    # Applying a Z gate should do something
    sv2.singleQubitGate(np.array([[1, 0], [0, -1]]))
    assert sv1 != sv2

    # Another Z gate should bring us back
    sv2.singleQubitGate(np.array([[1, 0], [0, -1]]))
    assert sv1 == sv2