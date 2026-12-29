package com.jk.explore.problems.leetcode.p0486.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PredictTheWinnerTest {

    private final PredictTheWinner solution = new PredictTheWinner();

    @Test
    void examples() {
        assertFalse(solution.predictTheWinner(new int[]{1, 5, 2}));
        assertTrue(solution.predictTheWinner(new int[]{1, 5, 233, 7}));
        assertTrue(solution.predictTheWinner(new int[]{0}));
        assertTrue(solution.predictTheWinner(new int[]{2, 2}));
    }
}
