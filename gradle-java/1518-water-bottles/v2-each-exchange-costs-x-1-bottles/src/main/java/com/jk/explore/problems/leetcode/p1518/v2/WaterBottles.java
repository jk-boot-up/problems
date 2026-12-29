package com.jk.explore.problems.leetcode.p1518.v2;

import java.util.*;

public class WaterBottles {

    public int numWaterBottles(int numBottles, int numExchange) {
        return numBottles + (numBottles - 1) / (numExchange - 1);
    }
}
