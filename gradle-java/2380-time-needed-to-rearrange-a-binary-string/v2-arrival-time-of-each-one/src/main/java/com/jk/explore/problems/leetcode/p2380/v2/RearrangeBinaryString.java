package com.jk.explore.problems.leetcode.p2380.v2;

public class RearrangeBinaryString {

    public int secondsToRemoveOccurrences(String s) {
        int zeros = 0, time = 0;
        for (char c : s.toCharArray()) {
            if (c == '0') zeros++;
            else if (zeros > 0) time = Math.max(time + 1, zeros);
        }
        return time;
    }
}
