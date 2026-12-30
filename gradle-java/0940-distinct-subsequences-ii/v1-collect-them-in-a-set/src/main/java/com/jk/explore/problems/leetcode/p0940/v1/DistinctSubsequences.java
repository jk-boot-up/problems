package com.jk.explore.problems.leetcode.p0940.v1;

import java.util.ArrayList;
import java.util.List;

public class DistinctSubsequences {

    public int distinctSubseqII(String s) {
        MyHashSet<String> all = new MyHashSet<>();
        all.add("");
        for (char c : s.toCharArray()) {
            List<String> longer = new ArrayList<>();
            for (String t : all) longer.add(t + c);
            for (String t : longer) all.add(t);
        }
        return (all.size() - 1) % 1_000_000_007;
    }
}
