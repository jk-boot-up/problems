package com.jk.explore.problems.leetcode.p1823.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CircularGameWinnerTest {

    private final CircularGameWinner solution = new CircularGameWinner();

    @Test
    void examples() {
        assertEquals(3, solution.findTheWinner(5, 2));
        assertEquals(1, solution.findTheWinner(6, 5));
        assertEquals(1, solution.findTheWinner(1, 1));
        assertEquals(7, solution.findTheWinner(7, 1));
    }
}
