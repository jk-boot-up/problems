package com.jk.explore.problems.leetcode.p1716.v2;

import java.util.*;

public class LeetcodeBank {

    public int totalMoney(int n) {
        int w = n / 7, d = n % 7;
        return 28 * w + 7 * w * (w - 1) / 2 + d * (w + 1) + d * (d - 1) / 2;
    }
}
