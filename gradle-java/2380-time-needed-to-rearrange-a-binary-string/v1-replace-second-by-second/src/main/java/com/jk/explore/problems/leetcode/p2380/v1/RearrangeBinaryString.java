package com.jk.explore.problems.leetcode.p2380.v1;

import java.util.*;

public class RearrangeBinaryString {

    public int secondsToRemoveOccurrences(String s) {
        int time = 0;
        for (; s.contains("01"); time++) s = s.replace("01", "10");
        return time;
    }
}
