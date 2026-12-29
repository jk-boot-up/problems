package com.jk.explore.problems.leetcode.p0814.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PruneTreeTest {

    private final PruneTree solution = new PruneTree();

    @Test
    void examples() {
        assertEquals(TreeNode.toList(TreeNode.of(1, null, 0, null, 1)), TreeNode.toList(solution.pruneTree(TreeNode.of(1, null, 0, 0, 1))));
        assertEquals(TreeNode.toList(TreeNode.of(1, null, 1, null, 1)), TreeNode.toList(solution.pruneTree(TreeNode.of(1, 0, 1, 0, 0, 0, 1))));
        assertEquals(TreeNode.toList(TreeNode.of(1, 1, 0, 1, 1, null, 1)), TreeNode.toList(solution.pruneTree(TreeNode.of(1, 1, 0, 1, 1, 0, 1, 0))));
        assertNull(solution.pruneTree(TreeNode.of(0, 0, 0)));
    }
}
