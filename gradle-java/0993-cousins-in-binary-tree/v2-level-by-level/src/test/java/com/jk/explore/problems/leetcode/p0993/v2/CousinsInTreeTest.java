package com.jk.explore.problems.leetcode.p0993.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CousinsInTreeTest {

    private final CousinsInTree solution = new CousinsInTree();

    @Test
    void examples() {
        assertFalse(solution.isCousins(TreeNode.of(1, 2, 3, 4), 4, 3));
        assertTrue(solution.isCousins(TreeNode.of(1, 2, 3, null, 4, null, 5), 5, 4));
        assertFalse(solution.isCousins(TreeNode.of(1, 2, 3, null, 4), 2, 3));
        assertFalse(solution.isCousins(TreeNode.of(1, 2), 1, 2));
    }
}
