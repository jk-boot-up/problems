package com.jk.explore.problems.leetcode.p0877.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class StoneGameTest {

    private final StoneGame solution = new StoneGame();

    @Test
    void examples() {
        assertTrue(solution.stoneGame(new int[]{5, 3, 4, 5}));
        assertTrue(solution.stoneGame(new int[]{3, 7, 2, 3}));
        assertTrue(solution.stoneGame(new int[]{1, 2}));
    }
}
