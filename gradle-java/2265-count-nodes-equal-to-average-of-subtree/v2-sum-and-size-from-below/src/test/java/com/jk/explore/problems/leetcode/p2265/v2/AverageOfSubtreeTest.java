package com.jk.explore.problems.leetcode.p2265.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AverageOfSubtreeTest {

    private final AverageOfSubtree solution = new AverageOfSubtree();

    @Test
    void examples() {
        assertEquals(5, solution.averageOfSubtree(TreeNode.of(4, 8, 5, 0, 1, null, 6)));
        assertEquals(1, solution.averageOfSubtree(TreeNode.of(1)));
        assertEquals(1, solution.averageOfSubtree(TreeNode.of(1, null, 3, null, 9)));
    }
}
