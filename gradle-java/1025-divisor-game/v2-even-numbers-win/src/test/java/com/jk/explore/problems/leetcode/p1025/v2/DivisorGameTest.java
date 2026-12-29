package com.jk.explore.problems.leetcode.p1025.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DivisorGameTest {

    private final DivisorGame solution = new DivisorGame();

    @Test
    void examples() {
        assertTrue(solution.divisorGame(2));
        assertFalse(solution.divisorGame(3));
        assertFalse(solution.divisorGame(1));
        assertTrue(solution.divisorGame(1000));
        assertFalse(solution.divisorGame(999));
    }
}
