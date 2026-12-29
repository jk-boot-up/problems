package com.jk.explore.problems.leetcode.p1010.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PairsDivisibleBy60Test {

    private final PairsDivisibleBy60 solution = new PairsDivisibleBy60();

    @Test
    void examples() {
        assertEquals(3, solution.numPairsDivisibleBy60(new int[]{30, 20, 150, 100, 40}));
        assertEquals(3, solution.numPairsDivisibleBy60(new int[]{60, 60, 60}));
        assertEquals(0, solution.numPairsDivisibleBy60(new int[]{1}));
        assertEquals(1, solution.numPairsDivisibleBy60(new int[]{418, 204, 77, 278, 239, 457, 284, 263, 372, 279, 476, 416, 360, 18}));
    }
}
