package com.jk.explore.problems.leetcode.p0679.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class TwentyFourGameTest {

    private final TwentyFourGame solution = new TwentyFourGame();

    @Test
    void examples() {
        assertTrue(solution.judgePoint24(new int[]{4, 1, 8, 7}));
        assertFalse(solution.judgePoint24(new int[]{1, 2, 1, 2}));
        assertTrue(solution.judgePoint24(new int[]{3, 3, 8, 8}));
        assertTrue(solution.judgePoint24(new int[]{1, 3, 4, 6}));
        assertFalse(solution.judgePoint24(new int[]{1, 1, 1, 1}));
    }
}
