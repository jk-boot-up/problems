package com.jk.explore.problems.leetcode.p1331.v1;

import java.util.*;

public class RankTransform {

    public int[] arrayRankTransform(int[] arr) {
        int[] out = new int[arr.length];
        for (int i = 0; i < arr.length; i++) {
            MyHashSet<Integer> smaller = new MyHashSet<>();
            for (int x : arr) if (x < arr[i]) smaller.add(x);
            out[i] = smaller.size() + 1;
        }
        return out;
    }
}
