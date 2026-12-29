package com.jk.explore.problems.leetcode.p0965.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class UnivaluedTreeTest {

    private final UnivaluedTree solution = new UnivaluedTree();

    @Test
    void examples() {
        assertTrue(solution.isUnivalTree(TreeNode.of(1, 1, 1, 1, 1, null, 1)));
        assertFalse(solution.isUnivalTree(TreeNode.of(2, 2, 2, 5, 2)));
        assertTrue(solution.isUnivalTree(TreeNode.of(3)));
    }
}
