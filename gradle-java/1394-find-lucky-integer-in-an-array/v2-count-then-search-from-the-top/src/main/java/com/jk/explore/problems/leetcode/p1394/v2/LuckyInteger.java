package com.jk.explore.problems.leetcode.p1394.v2;

import java.util.*;

public class LuckyInteger {

    public int findLucky(int[] arr) {
        int[] count = new int[arr.length + 1];
        for (int x : arr) if (x <= arr.length) count[x]++;
        for (int v = arr.length; v > 0; v--) if (count[v] == v) return v;
        return -1;
    }
}
