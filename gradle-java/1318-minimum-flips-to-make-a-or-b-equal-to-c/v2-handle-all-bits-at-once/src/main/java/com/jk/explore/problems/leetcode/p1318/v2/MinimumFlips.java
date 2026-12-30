package com.jk.explore.problems.leetcode.p1318.v2;

public class MinimumFlips {

    public int minFlips(int a, int b, int c) {
        return Integer.bitCount((a | b) ^ c) + Integer.bitCount(a & b & ~c);
    }
}
