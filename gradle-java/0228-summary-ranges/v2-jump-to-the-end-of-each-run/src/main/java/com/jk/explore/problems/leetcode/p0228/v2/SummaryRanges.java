package com.jk.explore.problems.leetcode.p0228.v2;

import java.util.ArrayList;
import java.util.List;

public class SummaryRanges {

    public List<String> summaryRanges(int[] nums) {
        List<String> out = new ArrayList<>();
        int start = 0;
        while (start < nums.length) {
            int step = 1;
            while (inRun(nums, start, start + step)) step *= 2;
            int end = start + step / 2;
            for (; step > 0; step /= 2) if (inRun(nums, start, end + step)) end += step;
            out.add(start == end ? String.valueOf(nums[start]) : nums[start] + "->" + nums[end]);
            start = end + 1;
        }
        return out;
    }

    private boolean inRun(int[] nums, int start, int i) {
        return i < nums.length && (long) nums[i] - nums[start] == i - start;
    }
}
