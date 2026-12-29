package com.jk.explore.problems.leetcode.p0898.v1;

import java.util.*;

public class SubarrayBitwiseOrs {

    public int subarrayBitwiseORs(int[] arr) {
        MyHashSet<Integer> all = new MyHashSet<>();
        for (int i = 0; i < arr.length; i++) {
            int or = 0;
            for (int j = i; j < arr.length; j++) all.add(or |= arr[j]);
        }
        return all.size();
    }
}
