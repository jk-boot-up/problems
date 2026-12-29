package com.jk.explore.problems.leetcode.p0546.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RemoveBoxesTest {

    private final RemoveBoxes solution = new RemoveBoxes();

    @Test
    void examples() {
        assertEquals(23, solution.removeBoxes(new int[]{1, 3, 2, 2, 2, 3, 4, 3, 1}));
        assertEquals(9, solution.removeBoxes(new int[]{1, 1, 1}));
        assertEquals(1, solution.removeBoxes(new int[]{1}));
        assertEquals(5, solution.removeBoxes(new int[]{1, 2, 1}));
        assertEquals(11, solution.removeBoxes(new int[]{1, 2, 1, 3, 1}));
    }
}
