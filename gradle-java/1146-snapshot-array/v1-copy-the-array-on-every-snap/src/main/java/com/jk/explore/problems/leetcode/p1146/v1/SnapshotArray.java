package com.jk.explore.problems.leetcode.p1146.v1;

import java.util.ArrayList;
import java.util.List;

public class SnapshotArray {

    private final int[] current;
    private final List<int[]> copies = new ArrayList<>();

    public SnapshotArray(int length) {
        current = new int[length];
    }

    public void set(int index, int val) {
        current[index] = val;
    }

    public int snap() {
        copies.add(current.clone());
        return copies.size() - 1;
    }

    public int get(int index, int snap_id) {
        return copies.get(snap_id)[index];
    }
}
