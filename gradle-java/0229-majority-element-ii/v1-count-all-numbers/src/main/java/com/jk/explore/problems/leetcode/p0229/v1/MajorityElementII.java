package com.jk.explore.problems.leetcode.p0229.v1;

import java.util.ArrayList;
import java.util.List;

public class MajorityElementII {

    public List<Integer> majorityElement(int[] nums) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        List<Integer> out = new ArrayList<>();
        for (int x : nums) if (count.merge(x, 1, Integer::sum) == nums.length / 3 + 1) out.add(x);
        return out;
    }
}
