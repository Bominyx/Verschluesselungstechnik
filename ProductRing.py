from Ring import Ring, RingElement


class ProductRing(Ring):
    def __init__(self, R, S):
        self.R = R
        self.S = S

    def zero(self):
        return ProductRingElement(self.R.zero(), self.S.zero())

    def one(self):
        return ProductRingElement(self.R.one(), self.S.one())

    def enum(self):
        return [ProductRingElement(a, b) for a in self.R.enum() for b in self.S.enum()]


class ProductRingElement(RingElement):
    def __init__(self, a, b):  # a in R, b in S
        self.a = a
        self.b = b

    def add(self, other):  # komponentenweise
        return ProductRingElement(self.a.add(other.a), self.b.add(other.b))

    def multiply(self, other):  # komponentenweise
        return ProductRingElement(self.a.multiply(other.a), self.b.multiply(other.b))

    def additive_inverse(self):
        return ProductRingElement(self.a.additive_inverse(), self.b.additive_inverse())

    def zero(self):
        return ProductRingElement(self.a.zero(), self.b.zero())

    def one(self):
        return ProductRingElement(self.a.one(), self.b.one())

    def ring(self):
        return ProductRing(self.a.ring(), self.b.ring())

    def __eq__(self, other):
        return self.a == other.a and self.b == other.b

    def __repr__(self):
        return f"({self.a},{self.b})"
