package com.jk.explore.problems.leetcode.p2381.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ShiftingLettersTest {

    private final ShiftingLetters solution = new ShiftingLetters();

    @Test
    void examples() {
        assertEquals("ace", solution.shiftingLetters("abc", new int[][]{{0, 1, 0}, {1, 2, 1}, {0, 2, 1}}));
        assertEquals("catz", solution.shiftingLetters("dztz", new int[][]{{0, 0, 0}, {1, 1, 1}}));
        assertEquals("za", solution.shiftingLetters("az", new int[][]{{0, 0, 0}, {1, 1, 1}}));
    }
}
