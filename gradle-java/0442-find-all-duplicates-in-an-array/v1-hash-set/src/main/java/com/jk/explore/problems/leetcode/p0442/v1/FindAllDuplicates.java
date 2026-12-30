package com.jk.explore.problems.leetcode.p0442.v1;

import java.util.ArrayList;
import java.util.List;

public class FindAllDuplicates {

    public List<Integer> findDuplicates(int[] nums) {
        MyHashSet<Integer> seen = new MyHashSet<>();
        List<Integer> out = new ArrayList<>();
        for (int x : nums) if (!seen.add(x)) out.add(x);
        return out;
    }
}
