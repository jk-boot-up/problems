package com.jk.explore.problems.leetcode.p1344.v1;

import java.util.*;

public class ClockAngle {

    public double angleClock(int hour, int minutes) {
        int minuteHand = 0, hourHand = 0; // in half degrees
        for (int i = 0; i < 60 * hour + minutes; i++) {
            minuteHand = (minuteHand + 12) % 720;
            hourHand = (hourHand + 1) % 720;
        }
        int diff = Math.abs(hourHand - minuteHand);
        return Math.min(diff, 720 - diff) / 2.0;
    }
}
