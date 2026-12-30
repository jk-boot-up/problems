package com.jk.explore.problems.leetcode.p0658.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

public class FindKClosestElements {

    public List<Integer> findClosestElements(int[] arr, int k, int x) {
        List<Integer> list = new ArrayList<>();
        for (int value : arr) list.add(value);
        list.sort(Comparator.comparingInt(value -> Math.abs(value - x)));
        List<Integer> closest = new ArrayList<>(list.subList(0, k));
        Collections.sort(closest);
        return closest;
    }
}
