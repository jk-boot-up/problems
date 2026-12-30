package com.jk.explore.problems.leetcode.p1732.v1;

import java.util.Arrays;

public class HighestAltitude {

    public int largestAltitude(int[] gain) {
        int[] altitude = new int[gain.length + 1];
        for (int i = 0; i < gain.length; i++) altitude[i + 1] = altitude[i] + gain[i];
        return Arrays.stream(altitude).max().getAsInt();
    }
}
