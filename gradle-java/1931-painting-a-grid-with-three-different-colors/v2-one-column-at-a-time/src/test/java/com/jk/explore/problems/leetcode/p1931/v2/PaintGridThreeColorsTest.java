package com.jk.explore.problems.leetcode.p1931.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PaintGridThreeColorsTest {

    private final PaintGridThreeColors solution = new PaintGridThreeColors();

    @Test
    void examples() {
        assertEquals(3, solution.colorTheGrid(1, 1));
        assertEquals(6, solution.colorTheGrid(1, 2));
        assertEquals(580986, solution.colorTheGrid(5, 5));
        assertEquals(18, solution.colorTheGrid(2, 2));
        assertEquals(246, solution.colorTheGrid(3, 3));
    }
}
