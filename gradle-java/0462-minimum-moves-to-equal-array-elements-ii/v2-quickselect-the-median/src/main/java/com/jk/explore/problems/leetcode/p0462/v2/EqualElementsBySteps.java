package com.jk.explore.problems.leetcode.p0462.v2;

import java.util.Random;

public class EqualElementsBySteps {

    public int minMoves2(int[] nums) {
        int middle = nums.length / 2, lo = 0, hi = nums.length - 1;
        Random random = new Random(1);
        while (lo < hi) {
            int pivot = nums[lo + random.nextInt(hi - lo + 1)], less = lo, more = hi;
            for (int i = lo; i <= more; ) {
                if (nums[i] < pivot) swap(nums, i++, less++);
                else if (nums[i] > pivot) swap(nums, i, more--);
                else i++;
            }
            if (middle < less) hi = less - 1;
            else if (middle > more) lo = more + 1;
            else break;
        }
        int median = nums[middle];
        long moves = 0;
        for (int x : nums) moves += Math.abs((long) x - median);
        return (int) moves;
    }

    private void swap(int[] a, int i, int j) {
        int t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
