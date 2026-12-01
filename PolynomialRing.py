import itertools

from Ring import Ring, RingElement


class PolynomialRing(Ring):
    def __init__(self, R):
        self.R = R  # der Koeffizientenring

    def zero(self):
        return Polynomial([], self.R)

    def one(self):
        return Polynomial([self.R.one()], self.R)

    def x(self):
        return Polynomial([self.R.zero(), self.R.one()], self.R)

    def enum(self):
        raise ValueError("’R[x] ist unendlich und kann nicht aufgezaehlt werden.’")

    def enum_below_degree(self, n):
        # Alle Polynome vom Grad < n: n freie Koeffizienten (a_0, ..., a_{n-1}) aus R.
        return [Polynomial(list(reversed(coeffs)), self.R)
                for coeffs in itertools.product(self.R.enum(), repeat=n)]


class Polynomial(RingElement):
    def __init__(self, coeffs, R):
        # coeffs = [a_0, a_1, ..., a_n]: Koeffizienten aus dem Ring R, a_0 konstanter Term
        self.R = R
        while coeffs and coeffs[-1] == R.zero():
            coeffs = coeffs[:-1]  # fuehrende Nullen entfernen
            self.coeffs = coeffs

    def degree(self):
        return len(self.coeffs) - 1  # das Nullpolynom bekommt den Grad-1

    def coefficient(self, i):
        return self.coeffs[i] if i <= self.degree() else self.R.zero()

    def leading_coefficient(self):
        return self.coeffs[-1]

    def __eq__(self, other):  # Gleichheit = gleiche Koeffizienten
        return self.coeffs == other.coeffs

    def add(self, other):
        n = max(self.degree(), other.degree()) + 1
        return Polynomial([self.coefficient(i).add(other.coefficient(i))
                           for i in range(n)], self.R)

    def multiply(self, other):
        if self.degree() < 0 or other.degree() < 0:
            return self.zero()
        prod = [self.R.zero()] * (self.degree() + other.degree() + 1)
        for i, a in enumerate(self.coeffs):
            for j, b in enumerate(other.coeffs):
                prod[i + j] = prod[i + j].add(a.multiply(b))  # Cauchy-Produkt
        return Polynomial(prod, self.R)

    def additive_inverse(self):
        return Polynomial([a.additive_inverse() for a in self.coeffs], self.R)

    def zero(self):
        return Polynomial([], self.R)

    def one(self):
        return Polynomial([self.R.one()], self.R)

    def ring(self):
        return PolynomialRing(self.R)
