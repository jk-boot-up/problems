package com.jk.explore.problems.leetcode.p0894.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FullBinaryTreesTest {

    private final FullBinaryTrees solution = new FullBinaryTrees();

    @Test
    void examples() {
        assertEquals(5, solution.allPossibleFBT(7).size());
        assertEquals(1, solution.allPossibleFBT(3).size());
        assertEquals(TreeNode.toList(TreeNode.of(0, 0, 0)), TreeNode.toList(solution.allPossibleFBT(3).get(0)));
        assertEquals(0, solution.allPossibleFBT(4).size());
        assertEquals(1, solution.allPossibleFBT(1).size());
        assertEquals(429, solution.allPossibleFBT(15).size());
    }
}
