package com.jk.explore.problems.leetcode.p0987.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class VerticalTraversalTest {

    private final VerticalTraversal solution = new VerticalTraversal();

    @Test
    void examples() {
        assertEquals("[[9], [3, 15], [20], [7]]", solution.verticalTraversal(TreeNode.of(3, 9, 20, null, null, 15, 7)).toString());
        assertEquals("[[4], [2], [1, 5, 6], [3], [7]]", solution.verticalTraversal(TreeNode.of(1, 2, 3, 4, 5, 6, 7)).toString());
        assertEquals("[[4], [2], [1, 5, 6], [3], [7]]", solution.verticalTraversal(TreeNode.of(1, 2, 3, 4, 6, 5, 7)).toString());
    }
}
