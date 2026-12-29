package com.jk.explore.problems.leetcode.p2239.v1;

import java.util.*;

public class ClosestToZero {

    public int findClosestNumber(int[] nums) {
        List<Integer> list = new ArrayList<>();
        for (int x : nums) list.add(x);
        list.sort((a, b) -> Math.abs(a) != Math.abs(b) ? Math.abs(a) - Math.abs(b) : b - a);
        return list.getFirst();
    }
}
