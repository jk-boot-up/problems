package com.jk.explore.problems.leetcode.p0958.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CompleteTreeTest {

    private final CompleteTree solution = new CompleteTree();

    @Test
    void examples() {
        assertTrue(solution.isCompleteTree(TreeNode.of(1, 2, 3, 4, 5, 6)));
        assertFalse(solution.isCompleteTree(TreeNode.of(1, 2, 3, 4, 5, null, 7)));
        assertTrue(solution.isCompleteTree(TreeNode.of(1)));
        assertFalse(solution.isCompleteTree(TreeNode.of(1, null, 2)));
        assertFalse(solution.isCompleteTree(TreeNode.of(1, 2, 3, null, null, 4, 5)));
    }
}
