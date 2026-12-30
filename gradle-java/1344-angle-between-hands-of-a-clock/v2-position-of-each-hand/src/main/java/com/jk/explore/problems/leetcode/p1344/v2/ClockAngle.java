package com.jk.explore.problems.leetcode.p1344.v2;

public class ClockAngle {

    public double angleClock(int hour, int minutes) {
        double minuteHand = minutes * 6, hourHand = hour % 12 * 30 + minutes * 0.5;
        double diff = Math.abs(hourHand - minuteHand);
        return Math.min(diff, 360 - diff);
    }
}
