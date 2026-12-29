package com.jk.explore.problems.leetcode.p1008.v3;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BstFromPreorderTest {

    private final BstFromPreorder solution = new BstFromPreorder();

    @Test
    void examples() {
        assertEquals(TreeNode.toList(TreeNode.of(8, 5, 10, 1, 7, null, 12)), TreeNode.toList(solution.bstFromPreorder(new int[]{8, 5, 1, 7, 10, 12})));
        assertEquals(TreeNode.toList(TreeNode.of(1, null, 3)), TreeNode.toList(solution.bstFromPreorder(new int[]{1, 3})));
        assertEquals(TreeNode.toList(TreeNode.of(3, 2, null, 1)), TreeNode.toList(solution.bstFromPreorder(new int[]{3, 2, 1})));
    }
}
