package com.jk.explore.problems.leetcode.p0461.v1;

import java.util.*;

public class HammingDistance {

    public int hammingDistance(int x, int y) {
        int distance = 0;
        for (; x > 0 || y > 0; x /= 2, y /= 2) if (x % 2 != y % 2) distance++;
        return distance;
    }
}
