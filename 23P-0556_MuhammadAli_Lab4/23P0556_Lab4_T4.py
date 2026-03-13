

class MiniNumPy:
    def __init__(self, data):
        self.data = data 
        self.rows = len(data)
        self.cols = len(data[0]) if self.rows > 0 else 0

    @staticmethod
    def zeros(r, c):
        return MiniNumPy([[0 for _ in range(c)] for _ in range(r)])

    def __add__(self, other):
        res = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append(self.data[i][j] + other.data[i][j])
            res.append(row)
        return MiniNumPy(res)

    def __matmul__(self, other):
        # Matrix Multiplication (A @ B)
        if self.cols != other.rows:
            raise ValueError("Dimensions mismatch for @")
        
        res_data = []
        for i in range(self.rows):
            new_row = []
            for j in range(other.cols):
                sum_val = 0
                for k in range(self.cols):
                    sum_val += self.data[i][k] * other.data[k][j]
                new_row.append(sum_val)
            res_data.append(new_row)
        return MiniNumPy(res_data)

    def transpose(self):
        res = []
        for j in range(self.cols):
            row = []
            for i in range(self.rows):
                row.append(self.data[i][j])
            res.append(row)
        return MiniNumPy(res)

    def __str__(self):
        
        out = ""
        for row in self.data:
            out += "\t".join(map(str, row)) + "\n"
        return out

# sampel testing
m1 = MiniNumPy([[1, 2], [3, 4]])
m2 = MiniNumPy([[5, 6], [7, 8]])

print("Matrix 1:\n", m1)
print("Matrix 2:\n", m2)
print("Addition (m1 + m2):\n", m1 + m2)
print("Multiplication (m1 @ m2):\n", m1 @ m2)
