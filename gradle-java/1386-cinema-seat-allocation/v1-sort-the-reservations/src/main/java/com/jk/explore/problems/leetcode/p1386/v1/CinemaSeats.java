package com.jk.explore.problems.leetcode.p1386.v1;

import java.util.Arrays;
import java.util.Comparator;

public class CinemaSeats {

    public int maxNumberOfFamilies(int n, int[][] reservedSeats) {
        int[][] seats = reservedSeats.clone();
        Arrays.sort(seats, Comparator.comparingInt(s -> s[0]));
        int groups = 2 * n;
        for (int i = 0; i < seats.length; ) {
            boolean left = true, middle = true, right = true;
            for (int row = seats[i][0]; i < seats.length && seats[i][0] == row; i++) {
                int s = seats[i][1];
                if (s >= 2 && s <= 5) left = false;
                if (s >= 4 && s <= 7) middle = false;
                if (s >= 6 && s <= 9) right = false;
            }
            if (left && right) continue;
            groups -= left || right || middle ? 1 : 2;
        }
        return groups;
    }
}
