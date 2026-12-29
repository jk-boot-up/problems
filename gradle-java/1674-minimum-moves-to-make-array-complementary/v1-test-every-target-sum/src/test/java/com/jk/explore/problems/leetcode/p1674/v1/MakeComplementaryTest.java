package com.jk.explore.problems.leetcode.p1674.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MakeComplementaryTest {

    private final MakeComplementary solution = new MakeComplementary();

    @Test
    void examples() {
        assertEquals(1, solution.minMoves(new int[]{1, 2, 4, 3}, 4));
        assertEquals(2, solution.minMoves(new int[]{1, 2, 2, 1}, 2));
        assertEquals(0, solution.minMoves(new int[]{1, 2, 1, 2}, 2));
    }
}
