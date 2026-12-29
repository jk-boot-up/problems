package com.jk.explore.problems.leetcode.p2226.v1;

import java.util.*;

public class MaximumCandies {

    public int maximumCandies(int[] candies, long k) {
        int share = 0;
        for (int c : candies) share = Math.max(share, c);
        for (; share > 0; share--) {
            long children = 0;
            for (int c : candies) children += c / share;
            if (children >= k) break;
        }
        return share;
    }
}
