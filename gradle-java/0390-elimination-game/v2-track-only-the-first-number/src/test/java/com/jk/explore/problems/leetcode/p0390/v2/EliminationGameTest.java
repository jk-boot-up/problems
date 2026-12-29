package com.jk.explore.problems.leetcode.p0390.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class EliminationGameTest {

    private final EliminationGame solution = new EliminationGame();

    @Test
    void examples() {
        assertEquals(6, solution.lastRemaining(9));
        assertEquals(1, solution.lastRemaining(1));
        assertEquals(8, solution.lastRemaining(10));
        assertEquals(54, solution.lastRemaining(100));
    }
}
