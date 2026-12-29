package com.jk.explore.problems.leetcode.p2226.v2;

import java.util.*;

public class MaximumCandies {

    public int maximumCandies(int[] candies, long k) {
        int lo = 0, hi = 0;
        for (int c : candies) hi = Math.max(hi, c);
        while (lo < hi) {
            int share = lo + (hi - lo + 1) / 2;
            long children = 0;
            for (int c : candies) children += c / share;
            if (children >= k) lo = share;
            else hi = share - 1;
        }
        return lo;
    }
}
