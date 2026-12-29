package com.jk.explore.problems.leetcode.p2385.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class TreeInfectionTimeTest {

    private final TreeInfectionTime solution = new TreeInfectionTime();

    @Test
    void examples() {
        assertEquals(4, solution.amountOfTime(TreeNode.of(1, 5, 3, null, 4, 10, 6, 9, 2), 3));
        assertEquals(0, solution.amountOfTime(TreeNode.of(1), 1));
        assertEquals(3, solution.amountOfTime(TreeNode.of(1, 2, null, 3, null, 4), 4));
        assertEquals(2, solution.amountOfTime(TreeNode.of(1, 2, 3), 2));
    }
}
