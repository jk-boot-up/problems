package com.jk.explore.problems.leetcode.p1482.v1;

import java.util.Arrays;

public class DaysForBouquets {

    public int minDays(int[] bloomDay, int m, int k) {
        int[] days = bloomDay.clone();
        Arrays.sort(days);
        for (int day : days) {
            int made = 0, row = 0;
            for (int d : bloomDay) {
                row = d <= day ? row + 1 : 0;
                if (row == k) {
                    made++;
                    row = 0;
                }
            }
            if (made >= m) return day;
        }
        return -1;
    }
}
