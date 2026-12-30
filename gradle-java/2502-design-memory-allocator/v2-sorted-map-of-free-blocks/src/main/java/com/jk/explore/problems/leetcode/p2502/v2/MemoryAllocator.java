package com.jk.explore.problems.leetcode.p2502.v2;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class MemoryAllocator {

    private final TreeMap<Integer, Integer> free = new TreeMap<>(); // start -> length
    private final MyHashMap<Integer, List<int[]>> owned = new MyHashMap<>();

    public MemoryAllocator(int n) {
        free.put(0, n);
    }

    public int allocate(int size, int mID) {
        for (Map.Entry<Integer, Integer> block : free.entrySet()) {
            int start = block.getKey(), length = block.getValue();
            if (length < size) continue;
            free.remove(start);
            if (length > size) free.put(start + size, length - size);
            owned.computeIfAbsent(mID, k -> new ArrayList<>()).add(new int[]{start, size});
            return start;
        }
        return -1;
    }

    public int freeMemory(int mID) {
        List<int[]> blocks = owned.remove(mID);
        if (blocks == null) return 0;
        int freed = 0;
        for (int[] b : blocks) {
            freed += b[1];
            int start = b[0], length = b[1];
            Map.Entry<Integer, Integer> left = free.floorEntry(start);
            if (left != null && left.getKey() + left.getValue() == start) {
                start = left.getKey();
                length += left.getValue();
            }
            Integer right = free.remove(b[0] + b[1]);
            if (right != null) length += right;
            free.put(start, length);
        }
        return freed;
    }
}
