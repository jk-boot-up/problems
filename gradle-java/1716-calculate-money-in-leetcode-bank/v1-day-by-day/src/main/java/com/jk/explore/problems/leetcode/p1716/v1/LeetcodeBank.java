package com.jk.explore.problems.leetcode.p1716.v1;

public class LeetcodeBank {

    public int totalMoney(int n) {
        int total = 0;
        for (int day = 0; day < n; day++) total += day / 7 + day % 7 + 1;
        return total;
    }
}
