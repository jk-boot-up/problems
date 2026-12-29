package com.jk.explore.problems.leetcode.p0365.v2;

import java.util.*;

public class WaterAndJug {

    public boolean canMeasureWater(int x, int y, int target) {
        if (target > x + y) return false;
        int a = x, b = y;
        while (b != 0) {
            int t = a % b;
            a = b;
            b = t;
        }
        return target % a == 0;
    }
}
