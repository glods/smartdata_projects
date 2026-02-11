# List of potential arms
# ===========================

import numpy as np
from numpy.random import random, normal
from math import exp, log


class Bernoulli:
    """
    returns 1 with probability p and 0 otherwise
    """
    def __init__(self, p):
        self.p = p

    def draw(self):
        return int(random() < self.p)

    def mean(self):
        return self.p

    def stddev(self):
        return np.sqrt(self.p*(1-self.p))

    def __str__(self):
        return str(self.p)

class Gaussian:
    """
    """
    def __init__(self, mu, sigma):
        self.mu = mu
        self.sigma = sigma

    def draw(self):
        return normal(self.mu, self.sigma)

    def mean(self):
        return self.mu

    def stddev(self):
        return self.sigma

    def __str__(self):
        return str(self.mu)

class TruncatedExponential:
    """
    """
    def __init__(self, p, trunc):
        self.p = p
        self.trunc = trunc
        self.__mean = (1.-exp(-p * trunc)) / p
        
    def draw(self):
        return min(-(1/self.p)*log(random()), self.trunc)

    def mean(self):
        return self.__mean

    def __str__(self):
        return str(self.p)


