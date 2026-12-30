package com.jk.explore.problems.leetcode.p1146.v2;

import java.util.ArrayList;
import java.util.List;

public class SnapshotArray {

    private final List<int[]>[] history;
    private int snapId;

    @SuppressWarnings("unchecked")
    public SnapshotArray(int length) {
        history = new List[length];
        for (int i = 0; i < length; i++) history[i] = new ArrayList<>(List.of(new int[]{0, 0}));
    }

    public void set(int index, int val) {
        int[] last = history[index].getLast();
        if (last[0] == snapId) last[1] = val;
        else history[index].add(new int[]{snapId, val});
    }

    public int snap() {
        return snapId++;
    }

    public int get(int index, int snap_id) {
        List<int[]> h = history[index];
        int lo = 0, hi = h.size() - 1;
        while (lo < hi) {
            int mid = (lo + hi + 1) >>> 1;
            if (h.get(mid)[0] <= snap_id) lo = mid;
            else hi = mid - 1;
        }
        return h.get(lo)[1];
    }
}
