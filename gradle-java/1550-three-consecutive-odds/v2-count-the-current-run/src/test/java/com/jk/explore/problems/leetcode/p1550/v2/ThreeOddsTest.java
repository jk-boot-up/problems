package com.jk.explore.problems.leetcode.p1550.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ThreeOddsTest {

    private final ThreeOdds solution = new ThreeOdds();

    @Test
    void examples() {
        assertFalse(solution.threeConsecutiveOdds(new int[]{2, 6, 4, 1}));
        assertTrue(solution.threeConsecutiveOdds(new int[]{1, 2, 34, 3, 4, 5, 7, 23, 12}));
        assertFalse(solution.threeConsecutiveOdds(new int[]{1, 1}));
    }
}
