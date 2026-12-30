package com.jk.explore.problems.leetcode.p0129.v1;

import java.util.ArrayList;
import java.util.List;

public class SumRootToLeaf {

    public int sumNumbers(TreeNode root) {
        List<String> numbers = new ArrayList<>();
        collect(root, "", numbers);
        int sum = 0;
        for (String number : numbers) sum += Integer.parseInt(number);
        return sum;
    }

    private void collect(TreeNode node, String before, List<String> numbers) {
        if (node == null) return;
        String text = before + node.val;
        if (node.left == null && node.right == null) numbers.add(text);
        collect(node.left, text, numbers);
        collect(node.right, text, numbers);
    }
}
