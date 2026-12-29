package com.jk.explore.problems.leetcode.p2591.v1;

import java.util.*;

public class DistributeMoney {

    public int distMoney(int money, int children) {
        for (int eights = children; eights >= 0; eights--) {
            int rest = money - 8 * eights, others = children - eights;
            if (rest < others || others == 0 && rest > 0 || others == 1 && rest == 4) continue;
            return eights;
        }
        return -1;
    }
}
