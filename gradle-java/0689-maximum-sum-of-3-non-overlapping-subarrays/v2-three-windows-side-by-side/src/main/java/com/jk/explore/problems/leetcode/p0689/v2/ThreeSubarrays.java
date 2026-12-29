package com.jk.explore.problems.leetcode.p0689.v2;

import java.util.*;

public class ThreeSubarrays {

    public int[] maxSumOfThreeSubarrays(int[] nums, int k) {
        int a = 0, b = 0, c = 0, one = 0, two = 0, three = 0;
        int[] first = {0}, pair = {0, k}, all = {0, k, 2 * k};
        for (int i = 0; i + 2 * k < nums.length; i++) {
            a += nums[i];
            b += nums[i + k];
            c += nums[i + 2 * k];
            if (i < k - 1) continue;
            int s = i - k + 1;
            if (a > one) {
                one = a;
                first = new int[]{s};
            }
            if (one + b > two) {
                two = one + b;
                pair = new int[]{first[0], s + k};
            }
            if (two + c > three) {
                three = two + c;
                all = new int[]{pair[0], pair[1], s + 2 * k};
            }
            a -= nums[s];
            b -= nums[s + k];
            c -= nums[s + 2 * k];
        }
        return all;
    }
}
