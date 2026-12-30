package com.jk.explore.problems.leetcode.p0033.v1;

public class SearchRotatedArray {

    public int search(int[] nums, int target) {
        int n = nums.length, lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else hi = mid;
        }
        int start = lo;
        lo = 0;
        hi = n - 1;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1, index = (start + mid) % n;
            if (nums[index] == target) return index;
            if (nums[index] < target) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }
}
