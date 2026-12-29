package com.jk.explore.problems.leetcode.p2086.v2;

import java.util.*;

public class HamsterFoodBuckets {

    public int minimumBuckets(String hamsters) {
        int buckets = 0, n = hamsters.length();
        for (int i = 0; i < n; i++) {
            if (hamsters.charAt(i) == '.') continue;
            if (i + 1 < n && hamsters.charAt(i + 1) == '.') i += 2; // also feeds a hamster at i + 2
            else if (i == 0 || hamsters.charAt(i - 1) == 'H') return -1;
            buckets++;
        }
        return buckets;
    }
}
