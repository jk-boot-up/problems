package com.jk.explore.problems.leetcode.p0090.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class SubsetsII {

    public List<List<Integer>> subsetsWithDup(int[] nums) {
        int[] a = nums.clone();
        Arrays.sort(a);
        MyHashSet<List<Integer>> seen = new MyHashSet<>();
        List<List<Integer>> out = new ArrayList<>();
        for (int mask = 0; mask < 1 << a.length; mask++) {
            List<Integer> subset = new ArrayList<>();
            for (int i = 0; i < a.length; i++) if ((mask >> i & 1) == 1) subset.add(a[i]);
            if (seen.add(subset)) out.add(subset);
        }
        out.sort((x, y) -> {
            for (int i = 0; i < Math.min(x.size(), y.size()); i++)
                if (!x.get(i).equals(y.get(i))) return x.get(i) - y.get(i);
            return x.size() - y.size();
        });
        return out;
    }
}
