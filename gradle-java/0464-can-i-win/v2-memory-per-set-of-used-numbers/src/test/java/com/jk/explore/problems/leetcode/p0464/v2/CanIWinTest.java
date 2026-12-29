package com.jk.explore.problems.leetcode.p0464.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CanIWinTest {

    private final CanIWin solution = new CanIWin();

    @Test
    void examples() {
        assertFalse(solution.canIWin(10, 11));
        assertTrue(solution.canIWin(10, 0));
        assertTrue(solution.canIWin(10, 1));
        assertFalse(solution.canIWin(4, 11));
        assertTrue(solution.canIWin(4, 6));
        assertFalse(solution.canIWin(5, 16));
    }
}
