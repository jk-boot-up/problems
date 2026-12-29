package com.jk.explore.problems.leetcode.p2096.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class TreeDirectionsTest {

    private final TreeDirections solution = new TreeDirections();

    @Test
    void examples() {
        assertEquals("UURL", solution.getDirections(TreeNode.of(5, 1, 2, 3, null, 6, 4), 3, 6));
        assertEquals("L", solution.getDirections(TreeNode.of(2, 1), 2, 1));
        assertEquals("U", solution.getDirections(TreeNode.of(2, 1), 1, 2));
        assertEquals("UR", solution.getDirections(TreeNode.of(1, 2, 3), 2, 3));
    }
}
