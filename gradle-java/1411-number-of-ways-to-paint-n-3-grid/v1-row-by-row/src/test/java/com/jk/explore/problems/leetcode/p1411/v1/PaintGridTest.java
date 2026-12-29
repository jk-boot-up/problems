package com.jk.explore.problems.leetcode.p1411.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PaintGridTest {

    private final PaintGrid solution = new PaintGrid();

    @Test
    void examples() {
        assertEquals(12, solution.numOfWays(1));
        assertEquals(54, solution.numOfWays(2));
        assertEquals(246, solution.numOfWays(3));
        assertEquals(30228214, solution.numOfWays(5000));
    }
}
