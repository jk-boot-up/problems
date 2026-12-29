package com.jk.explore.problems.leetcode.p2591.v2;

import java.util.*;

public class DistributeMoney {

    public int distMoney(int money, int children) {
        int rest = money - children;
        if (rest < 0) return -1;
        int eights = Math.min(rest / 7, children);
        rest -= 7 * eights;
        boolean tooMuch = eights == children && rest > 0, four = eights == children - 1 && rest == 3;
        return tooMuch || four ? eights - 1 : eights;
    }
}
