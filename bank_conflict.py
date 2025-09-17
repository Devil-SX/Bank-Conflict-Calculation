import numpy as np

# buffer information
width = 8
bank = 32
depth =256

# f: buffer <-> address
S = np.array([bank*width, width, 1], dtype=np.float64)


# tensor information
row = 64
col = 64

# g: data layout <-> address
K = np.array([col, 1], dtype=np.float64) # row major
base = 0

# compute unit, accesss sequence
i = np.arange(20)[:, None]
c = 13
e_row = np.array([1, 0], dtype=np.float64)
e_col = np.array([0, 1], dtype=np.float64)

I1 = i*e_row + c*e_col
I2 = c*e_row + i*e_col


def get_p(I):
    M = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=np.float64)
    return np.floor(np.mod((I@K + base)[:, None] , M@S)/S)

def get_conflict(I):
    p = get_p(I)[:, 1:] @ S[:-1] 
    unquie_eles, counts = np.unique(p, return_counts=True)
    bank_conflict = counts.max()
    return bank_conflict



print(f"bank conflict:{get_conflict(I1)}")
print(f"bank conflict:{get_conflict(I2)}")

