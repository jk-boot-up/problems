package com.jk.explore.problems.leetcode.p2086.v1;

import java.util.*;

public class HamsterFoodBuckets {

    public int minimumBuckets(String hamsters) {
        String s = "H" + hamsters + "H"; // a border is like a hamster
        if (s.contains("HHH")) return -1;
        String shared = hamsters.replace("H.H", "B");
        int buckets = 0;
        for (char c : shared.toCharArray()) if (c != '.') buckets++;
        return buckets;
    }
}
