package com.jk.explore.problems.leetcode.p1382.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class BalanceTreeTest {

    private final BalanceTree solution = new BalanceTree();

    private int height(TreeNode n, List<Integer> order) {
        if (n == null) return 0;
        int l = height(n.left, order);
        order.add(n.val);
        int r = height(n.right, order);
        assertTrue(Math.abs(l - r) <= 1);
        return Math.max(l, r) + 1;
    }

    private void check(int height, TreeNode root, Integer... values) {
        List<Integer> order = new ArrayList<>();
        assertEquals(height, height(solution.balanceBST(root), order));
        assertEquals(List.of(values), order);
    }

    @Test
    void examples() {
        check(3, TreeNode.of(1, null, 2, null, 3, null, 4), 1, 2, 3, 4);
        check(2, TreeNode.of(2, 1, 3), 1, 2, 3);
        check(3, TreeNode.of(6, 5, 7, 4, null, null, null, 3), 3, 4, 5, 6, 7);
        check(1, TreeNode.of(8), 8);
    }
}
