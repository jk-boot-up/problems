package com.jk.explore.problems.leetcode.p2196.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class TreeFromDescriptionsTest {

    private final TreeFromDescriptions solution = new TreeFromDescriptions();

    @Test
    void examples() {
        assertEquals(TreeNode.toList(TreeNode.of(50, 20, 80, 15, 17, 19)), TreeNode.toList(solution.createBinaryTree(new int[][]{{20, 15, 1}, {20, 17, 0}, {50, 20, 1}, {50, 80, 0}, {80, 19, 1}})));
        assertEquals(TreeNode.toList(TreeNode.of(1, 2, null, null, 3, 4)), TreeNode.toList(solution.createBinaryTree(new int[][]{{1, 2, 1}, {2, 3, 0}, {3, 4, 1}})));
    }
}
