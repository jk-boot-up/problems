package com.jk.explore.problems.leetcode.p1481.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class LeastUniqueIntegers {

    public int findLeastNumOfUniqueInts(int[] arr, int k) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        for (int x : arr) count.merge(x, 1, Integer::sum);
        List<Integer> counts = new ArrayList<>();
        for (int f : count.values()) counts.add(f);
        Collections.sort(counts);
        int gone = 0;
        while (gone < counts.size() && counts.get(gone) <= k) k -= counts.get(gone++);
        return counts.size() - gone;
    }
}
