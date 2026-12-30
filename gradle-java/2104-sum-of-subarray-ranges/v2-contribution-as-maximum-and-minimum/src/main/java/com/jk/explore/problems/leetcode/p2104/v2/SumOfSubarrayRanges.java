package com.jk.explore.problems.leetcode.p2104.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class SumOfSubarrayRanges {

    public long subArrayRanges(int[] nums) {
        return sumOfMaxima(nums, 1) + sumOfMaxima(nums, -1);
    }

    private long sumOfMaxima(int[] nums, int sign) {
        long sum = 0;
        Deque<Integer> stack = new ArrayDeque<>();
        for (int r = 0; r <= nums.length; r++) {
            while (!stack.isEmpty() && (r == nums.length || (long) sign * nums[r] > (long) sign * nums[stack.peek()])) {
                int i = stack.pop(), l = stack.isEmpty() ? -1 : stack.peek();
                sum += (long) sign * nums[i] * (i - l) * (r - i);
            }
            stack.push(r);
        }
        return sum;
    }
}
