package com.jk.explore.problems.leetcode.p1518.v1;

import java.util.*;

public class WaterBottles {

    public int numWaterBottles(int numBottles, int numExchange) {
        int drunk = numBottles, empty = numBottles;
        while (empty >= numExchange) {
            int full = empty / numExchange;
            drunk += full;
            empty = empty % numExchange + full;
        }
        return drunk;
    }
}
