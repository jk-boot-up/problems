package com.jk.explore.problems.leetcode.p2269.v2;

import java.util.*;

public class KBeauty {

    public int divisorSubstrings(int num, int k) {
        long size = 1;
        while (k-- > 0) size *= 10;
        int beauty = 0;
        for (long rest = num; ; rest /= 10) {
            long part = rest % size;
            if (part > 0 && num % part == 0) beauty++;
            if (rest < size) return beauty;
        }
    }
}
