package com.jk.explore.problems.leetcode.p1979.v1;

import java.util.Arrays;

public class GcdOfArray {

    public int findGCD(int[] nums) {
        int min = Arrays.stream(nums).min().getAsInt();
        int max = Arrays.stream(nums).max().getAsInt();
        int divisor = min;
        while (min % divisor != 0 || max % divisor != 0) divisor--;
        return divisor;
    }
}
