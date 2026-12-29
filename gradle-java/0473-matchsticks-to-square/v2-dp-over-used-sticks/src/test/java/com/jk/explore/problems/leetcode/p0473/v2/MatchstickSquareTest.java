package com.jk.explore.problems.leetcode.p0473.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MatchstickSquareTest {

    private final MatchstickSquare solution = new MatchstickSquare();

    @Test
    void examples() {
        assertTrue(solution.makesquare(new int[]{1, 1, 2, 2, 2}));
        assertFalse(solution.makesquare(new int[]{3, 3, 3, 3, 4}));
        assertFalse(solution.makesquare(new int[]{1, 2, 3}));
        assertTrue(solution.makesquare(new int[]{5, 5, 5, 5, 4, 4, 4, 4, 3, 3, 3, 3}));
    }
}
