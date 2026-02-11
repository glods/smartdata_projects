# List potential players
# ===========================

from random import randint, random
import numpy as np
from numpy.random import beta
from random import random

class Random:
    """
    Player which plays arms at random
    """
    def __init__(self, nb_arms):
        self.nb_arms = nb_arms

    def restart(self):
        pass

    def choose_next_arm(self):
        return randint(0, self.nb_arms-1)

    def update(self, arm, reward):
        pass

    def label(self):
        return "Random"
    

class Oracle:
    """
    Player which plays the best arm
    """
    def __init__(self, best_arm):
        self.best_arm = best_arm

    def restart(self):
        pass

    def choose_next_arm(self):
        return self.best_arm

    def update(self, arm, reward):
        pass

    def label(self):
        return "Oracle"


class ExploreThenCommit:
    """
    Player which plays arms at random for m trials, and then plays the best arm at time-stamp $m$
    """
    def __init__(self, nb_arms, m):
        self.cum_reward = np.zeros(nb_arms)
        self.nb_trials = np.zeros(nb_arms, dtype=np.uint)
        if m < nb_arms:
            raise ValueError("has to try each arm at least one time")
        self.m = m
        self.winner = -1

    def restart(self):
        nb_arms = self.cum_reward.shape[0]
        self.cum_reward = np.zeros(nb_arms)
        self.nb_trials = np.zeros(nb_arms, dtype=np.uint)
        self.winner = -1

    def choose_next_arm(self):
        t = np.sum(self.nb_trials)
        if t < self.m:
            # explore
            return(np.uint(t%self.cum_reward.shape[0]))
        else:
            # exploit
            mu = self.cum_reward/self.nb_trials
            return np.random.choice(np.where(mu == mu.max())[0])

    def update(self, arm, reward):
        t = np.sum(self.nb_trials)
        if t < self.m:
            self.cum_reward[arm] += reward
            self.nb_trials[arm] += 1

    def label(self):
        return "EtC, m=%d" % (self.m)

    def kinda_theoretical_best_Gaussian(arms, nb_trials):
        sigma = max([arm.stddev() for arm in arms])
        delta = (arms[0].mean() - arms[1].mean()) / sigma
        return 4/delta**2*np.log(nb_trials*delta**2/4)


