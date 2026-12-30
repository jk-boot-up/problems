package com.jk.explore.problems.leetcode.p0652.v2;

import java.util.ArrayList;
import java.util.List;

public class DuplicateSubtrees {

    private MyHashMap<String, Integer> numbers;
    private MyHashMap<Integer, Integer> count;
    private List<TreeNode> out;

    public List<TreeNode> findDuplicateSubtrees(TreeNode root) {
        numbers = new MyHashMap<>();
        count = new MyHashMap<>();
        out = new ArrayList<>();
        number(root);
        return out;
    }

    private int number(TreeNode node) {
        if (node == null) return 0;
        String key = number(node.left) + "," + node.val + "," + number(node.right);
        numbers.putIfAbsent(key, numbers.size() + 1);
        int id = numbers.get(key);
        if (count.merge(id, 1, Integer::sum) == 2) out.add(node);
        return id;
    }
}
