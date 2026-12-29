package com.jk.explore.problems.leetcode.p1523.v1;

import java.util.*;

public class CountOddsInRange {

    public int countOdds(int low, int high) {
        int count = 0;
        for (int x = low | 1; x <= high; x += 2) count++;
        return count;
    }
}
