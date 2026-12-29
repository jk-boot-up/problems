package com.jk.explore.problems.leetcode.p2029.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class StoneGameNineTest {

    private final StoneGameNine solution = new StoneGameNine();

    @Test
    void examples() {
        assertTrue(solution.stoneGameIX(new int[]{2, 1}));
        assertFalse(solution.stoneGameIX(new int[]{2}));
        assertFalse(solution.stoneGameIX(new int[]{5, 1, 2, 4, 3}));
        assertTrue(solution.stoneGameIX(new int[]{1, 1, 1, 3}));
        assertFalse(solution.stoneGameIX(new int[]{1, 1, 3}));
    }
}
