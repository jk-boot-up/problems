package com.jk.explore.problems.leetcode.p2385.v1;

import java.util.ArrayList;
import java.util.List;

public class TreeInfectionTime {

    public int amountOfTime(TreeNode root, int start) {
        MyHashMap<Integer, List<Integer>> next = new MyHashMap<>();
        build(root, null, next);
        MyHashSet<Integer> sick = new MyHashSet<>();
        List<Integer> layer = List.of(start);
        sick.add(start);
        int minutes = -1;
        while (!layer.isEmpty()) {
            minutes++;
            List<Integer> spread = new ArrayList<>();
            for (int x : layer) for (int y : next.get(x)) if (sick.add(y)) spread.add(y);
            layer = spread;
        }
        return minutes;
    }

    private void build(TreeNode n, TreeNode parent, MyHashMap<Integer, List<Integer>> next) {
        if (n == null) return;
        next.put(n.val, new ArrayList<>());
        if (parent != null) {
            next.get(n.val).add(parent.val);
            next.get(parent.val).add(n.val);
        }
        build(n.left, n, next);
        build(n.right, n, next);
    }
}
