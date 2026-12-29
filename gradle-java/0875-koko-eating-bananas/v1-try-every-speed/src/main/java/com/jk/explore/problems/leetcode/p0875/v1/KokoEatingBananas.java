package com.jk.explore.problems.leetcode.p0875.v1;

import java.util.*;

public class KokoEatingBananas {

    public int minEatingSpeed(int[] piles, int h) {
        int speed = 1;
        while (hours(piles, speed) > h) speed++;
        return speed;
    }

    private long hours(int[] piles, int speed) {
        long hours = 0;
        for (int pile : piles) hours += (pile - 1) / speed + 1;
        return hours;
    }
}
