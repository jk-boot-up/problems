package com.jk.explore.problems.leetcode.p1094.v1;

import java.util.*;

public class CarPooling {

    public boolean carPooling(int[][] trips, int capacity) {
        for (int[] now : trips) {
            int passengers = 0;
            for (int[] trip : trips) if (trip[1] <= now[1] && now[1] < trip[2]) passengers += trip[0];
            if (passengers > capacity) return false;
        }
        return true;
    }
}
