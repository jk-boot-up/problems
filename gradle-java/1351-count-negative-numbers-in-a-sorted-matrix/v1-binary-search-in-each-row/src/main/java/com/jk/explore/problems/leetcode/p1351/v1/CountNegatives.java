package com.jk.explore.problems.leetcode.p1351.v1;

import java.util.*;

public class CountNegatives {

    public int countNegatives(int[][] grid) {
        int count = 0;
        for (int[] row : grid) {
            int low = 0, high = row.length;
            while (low < high) {
                int mid = (low + high) / 2;
                if (row[mid] < 0) high = mid;
                else low = mid + 1;
            }
            count += row.length - low;
        }
        return count;
    }
}
