package com.jk.explore.problems.leetcode.p1386.v2;

import java.util.*;

public class CinemaSeats {

    public int maxNumberOfFamilies(int n, int[][] reservedSeats) {
        MyHashMap<Integer, Integer> reserved = new MyHashMap<>();
        for (int[] s : reservedSeats) reserved.merge(s[0], 1 << s[1], (a, b) -> a | b);
        int left = 0b0000111100, right = 0b1111000000, middle = 0b0011110000;
        int groups = 2 * (n - reserved.size());
        for (int row : reserved.values()) {
            boolean l = (row & left) == 0, r = (row & right) == 0;
            if (l && r) groups += 2;
            else if (l || r || (row & middle) == 0) groups++;
        }
        return groups;
    }
}
