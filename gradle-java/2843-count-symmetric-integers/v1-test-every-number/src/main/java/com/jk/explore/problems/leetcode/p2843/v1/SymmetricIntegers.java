package com.jk.explore.problems.leetcode.p2843.v1;

import java.util.*;

public class SymmetricIntegers {

    public int countSymmetricIntegers(int low, int high) {
        int total = 0;
        for (int x = low; x <= high; x++) {
            if (x >= 10 && x < 100 && x / 10 == x % 10) total++;
            if (x >= 1000 && x < 10000 && x / 1000 + x / 100 % 10 == x / 10 % 10 + x % 10) total++;
        }
        return total;
    }
}
