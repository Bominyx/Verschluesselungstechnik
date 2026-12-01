from PolynomialRing import PolynomialRing
from Ring import Ring, RingElement


class PolynomialModRing(Ring):
    def __init__(self, f):
        # f: normiertes Polynom vom Grad >= 1 ueber einem endlichen Koerper F
        self.f = f
        self.F = f.R

    def zero(self):
        return PolynomialModElement(self.f.zero(), self.f)

    def one(self):
        return PolynomialModElement(self.f.one(), self.f)

    def x(self):
        return PolynomialModElement(PolynomialRing(self.F).x(), self.f)

    def enum(self):
        # Die Vertreter sind genau die Polynome vom Grad < deg f: (#F)^(deg f) Stueck.
        Fx = PolynomialRing(self.F)
        return [PolynomialModElement(g, self.f)
                for g in Fx.enum_below_degree(self.f.degree())]


class PolynomialModElement(RingElement):
    def __init__(self, poly, f):
        # Vertreter: der Rest von poly bei Division durch f (Grad < deg f).
        self.f = f
        self.poly = remainder(poly, f)

    def add(self, other):
        return PolynomialModElement(self.poly.add(other.poly), self.f)

    def multiply(self, other):
        return PolynomialModElement(self.poly.multiply(other.poly), self.f)

    def additive_inverse(self):
        return PolynomialModElement(self.poly.additive_inverse(), self.f)

    def zero(self):
        return PolynomialModElement(self.poly.zero(), self.f)

    def one(self):
        return PolynomialModElement(self.poly.one(), self.f)

    def ring(self):
        return PolynomialModRing(self.f)

    def __eq__(self, other):  # gleiche Reste = gleich modulo f
        return self.poly == other.poly

    def __repr__(self):
        return repr(self.poly)
