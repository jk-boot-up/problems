package com.jk.explore.problems.leetcode.p1689.v2;

import java.util.*;

public class DeciBinaryPartition {

    public int minPartitions(String n) {
        int largest = 0;
        for (char c : n.toCharArray()) largest = Math.max(largest, c - '0');
        return largest;
    }
}
