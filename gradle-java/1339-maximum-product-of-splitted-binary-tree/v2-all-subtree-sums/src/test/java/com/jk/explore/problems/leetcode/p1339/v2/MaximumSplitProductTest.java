package com.jk.explore.problems.leetcode.p1339.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumSplitProductTest {

    private final MaximumSplitProduct solution = new MaximumSplitProduct();

    @Test
    void examples() {
        assertEquals(110, solution.maxProduct(TreeNode.of(1, 2, 3, 4, 5, 6)));
        assertEquals(90, solution.maxProduct(TreeNode.of(1, null, 2, 3, 4, null, null, 5, 6)));
        assertEquals(1, solution.maxProduct(TreeNode.of(1, 1)));
    }
}
